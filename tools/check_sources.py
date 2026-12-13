#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
源可用性检测 —— 从 index.html 的 DEFAULT_SOURCES 解析源表，并发实测，产出 status/status.json。

判定三态：
  ok     请求成功、JSON 正常、按关键词返回 >0 条
  empty  请求成功、JSON 正常、但 0 条（源活着，只是没有该关键词的内容）
  fail   连接失败 / 超时 / HTTP 错误 / 非 JSON

零第三方依赖，GitHub Actions 与本地均可直接跑。
用法： python3 tools/check_sources.py [--out status/status.json] [--kw 庆余年]
"""
import argparse, json, os, re, socket, ssl, sys, time
import urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36')
TIMEOUT = int(os.environ.get('CHECK_TIMEOUT', '15'))
RETRY = 1
HISTORY_KEEP = 336          # 7 天 × 48 次/天
LAX = ssl.create_default_context()
LAX.check_hostname = False
LAX.verify_mode = ssl.CERT_NONE


def parse_sources(path):
    """解析 DEFAULT_SOURCES 段：逐条取 {...}，抓 key/cat/name/api/type/enabled/search 等字段。"""
    text = open(path, encoding='utf-8').read()
    try:
        i = text.index('const DEFAULT_SOURCES=[')
    except ValueError:
        sys.exit('未找到 DEFAULT_SOURCES')
    body = text[i:text.index('];', i)]
    out = []
    for m in re.finditer(r'\{([^{}]*)\}', body):
        seg = m.group(1)
        if 'key:' not in seg or 'api:' not in seg:
            continue
        item = {}
        for k, q, bare in re.findall(r'(\w+)\s*:\s*(?:"([^"]*)"|([\w.\-]+))', seg):
            item[k] = q or bare
        for f in ('enabled', 'search', 'cors', 'jsonp', 'homeOnly'):
            item[f] = item.get(f) == 'true'
        out.append(item)
    return out


def _open(url, headers, ctx, timeout):
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout, context=ctx) as r:
        return r.read(), r.status


def http_get(url, extra=None, timeout=TIMEOUT):
    """返回 (body, status, ssl_warn)。证书校验失败时降级重试一次，不因过期证书埋掉活源。"""
    h = {'User-Agent': UA, 'Accept': 'application/json,text/plain,*/*'}
    if extra:
        h.update(extra)
    try:
        raw, st = _open(url, h, None, timeout)
        return raw, st, False
    except Exception as e:
        if 'CERTIFICATE' in str(e).upper() or 'SSL' in type(e).__name__.upper():
            raw, st = _open(url, h, LAX, timeout)
            return raw, st, True
        raise


def classify(e):
    if isinstance(e, urllib.error.HTTPError):
        return 'HTTP %s' % e.code
    if isinstance(e, (socket.timeout, TimeoutError)):
        return 'timeout'
    if isinstance(e, urllib.error.URLError):
        r = e.reason
        if isinstance(r, (socket.timeout, TimeoutError)):
            return 'timeout'
        s = str(r)
        if 'CERTIFICATE' in s.upper() or 'SSL' in s.upper():
            return 'ssl'
        return 'conn: %s' % s[:60]
    return '%s: %s' % (type(e).__name__, str(e)[:60])


def _read_json(raw):
    txt = raw.decode('utf-8', 'replace').strip()
    try:
        return json.loads(txt), None
    except Exception:
        return None, 'badjson: %s' % (txt[:36].replace('\n', ' ') or 'empty body')


def probe_search(src, kw, timeout=TIMEOUT):
    url = src['api'].rstrip('/') + '/?' + urllib.parse.urlencode({'ac': 'videolist', 'wd': kw, 'pg': 1})
    t0 = time.perf_counter()
    raw, _, sslw = http_get(url, timeout=timeout)
    ms = int((time.perf_counter() - t0) * 1000)
    data, bad = _read_json(raw)
    if bad:
        return {'state': 'fail', 'ok': False, 'count': 0, 'ms': ms, 'err': bad, 'ssl_warn': sslw}
    lst = data.get('list')
    if not isinstance(lst, list):
        return {'state': 'fail', 'ok': False, 'count': 0, 'ms': ms,
                'err': 'no list (code=%s)' % data.get('code'), 'ssl_warn': sslw}
    n = len(lst)
    return {'state': 'ok' if n else 'empty', 'ok': n > 0, 'count': n, 'ms': ms,
            'err': '' if n else '0 条结果', 'ssl_warn': sslw}


def probe_douban(src, timeout=TIMEOUT):
    url = src['api'] + '?' + urllib.parse.urlencode({'start': 0, 'count': 5, 'ck': '', 'for_mobile': 1})
    t0 = time.perf_counter()
    raw, _, sslw = http_get(url, {'Referer': 'https://m.douban.com/'}, timeout=timeout)
    ms = int((time.perf_counter() - t0) * 1000)
    data, bad = _read_json(raw)
    if bad:
        return {'state': 'fail', 'ok': False, 'count': 0, 'ms': ms, 'err': bad, 'ssl_warn': sslw}
    items = data.get('items') or data.get('subject_collection_items') or []
    n = len(items) if isinstance(items, list) else 0
    return {'state': 'ok' if n else 'empty', 'ok': n > 0, 'count': n, 'ms': ms,
            'err': '' if n else '0 条结果', 'ssl_warn': sslw}


def check(src, kw, timeout=TIMEOUT):
    fn = (lambda s, t: probe_douban(s, t)) if (src.get('jsonp') or src.get('homeOnly')) else (lambda s, t: probe_search(s, kw, t))
    res = None
    for attempt in range(RETRY + 1):
        try:
            res = fn(src, timeout)
            if res['state'] != 'fail':
                break
            if res['err'] == 'timeout' and attempt < RETRY:
                time.sleep(0.6)
                continue
            break
        except Exception as e:
            err = classify(e)
            res = {'state': 'fail', 'ok': False, 'count': 0, 'ms': 0, 'err': err, 'ssl_warn': False}
            if err == 'timeout' and attempt < RETRY:
                time.sleep(0.6)
                continue
            break
    res = res or {'state': 'fail', 'ok': False, 'count': 0, 'ms': 0, 'err': 'no response', 'ssl_warn': False}
    return {'key': src['key'], 'name': src.get('name', src['key']), 'cat': src.get('cat', ''),
            'api': src['api'], 'enabled': bool(src.get('enabled')), 'search': bool(src.get('search')), **res}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default=os.path.join(ROOT, 'status', 'status.json'))
    ap.add_argument('--kw', default=os.environ.get('CHECK_KEYWORD', '庆余年'))
    ap.add_argument('--src', default=os.path.join(ROOT, 'index.html'))
    a = ap.parse_args()

    sources = parse_sources(a.src)
    if not sources:
        sys.exit('源表为空')

    t0 = time.perf_counter()
    with ThreadPoolExecutor(max_workers=12) as ex:
        checks = list(ex.map(lambda s: check(s, a.kw), sources))
    # 二次补测：并发抢连接常把慢源误判 timeout，用小并发 + 更长超时复查一遍
    bad = [c for c in checks if c['state'] == 'fail']
    if bad:
        srcmap = {s['key']: s for s in sources}
        with ThreadPoolExecutor(max_workers=3) as ex:
            for r in ex.map(lambda c: check(srcmap[c['key']], a.kw, TIMEOUT + 15), bad):
                r['retried'] = True
                checks[next(i for i, x in enumerate(checks) if x['key'] == r['key'])] = r
    elapsed = round(time.perf_counter() - t0, 1)

    order = {'ok': 0, 'empty': 1, 'fail': 2}
    checks.sort(key=lambda c: (order[c['state']], not c['enabled'], c['key']))
    cnt = {k: sum(1 for c in checks if c['state'] == k) for k in order}
    now = time.time()

    payload = {
        'updated': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now)),
        'updated_bj': time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(now + 8 * 3600)),
        'keyword': a.kw,
        'elapsed': elapsed,
        'runner': os.environ.get('RUNNER_NAME') or 'local',
        'run_id': os.environ.get('GITHUB_RUN_ID', ''),
        'repo': os.environ.get('GITHUB_REPOSITORY', 'silverbullet-liang/tvbox-web'),
        'summary': {'total': len(checks), 'ok': cnt['ok'], 'empty': cnt['empty'], 'fail': cnt['fail']},
        'checks': checks,
    }
    os.makedirs(os.path.dirname(a.out) or '.', exist_ok=True)
    with open(a.out, 'w', encoding='utf-8') as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)

    # 历史：每次追加一条摘要，保留最近 HISTORY_KEEP 次，供页面画时间线与稳定性
    hpath = os.path.join(os.path.dirname(a.out), 'history.json')
    entries = []
    if os.path.exists(hpath):
        try:
            entries = json.load(open(hpath, encoding='utf-8')).get('entries') or []
        except Exception:
            entries = []
    entries.append({
        't': payload['updated'], 'bj': payload['updated_bj'],
        'total': len(checks), 'ok': cnt['ok'], 'empty': cnt['empty'], 'fail': cnt['fail'],
        'ms': elapsed,
        'f': {c['key']: c['err'] for c in checks if c['state'] == 'fail'},
        'e': [c['key'] for c in checks if c['state'] == 'empty'],
    })
    entries = entries[-HISTORY_KEEP:]
    with open(hpath, 'w', encoding='utf-8') as f:
        json.dump({'updated': payload['updated'], 'entries': entries}, f, ensure_ascii=False, separators=(',', ':'))

    for c in checks:
        print('%-5s %-14s %6sms %3s条 %s' % (c['state'].upper(), c['name'], c['ms'], c['count'], c['err']))
    print('\n合计 %d：正常 %d / 无结果 %d / 失败 %d，耗时 %ss，关键词「%s」'
          % (len(checks), cnt['ok'], cnt['empty'], cnt['fail'], elapsed, a.kw))
    print('written ->', a.out, '| 历史 %d 条' % len(entries))
    sys.exit(0 if cnt['ok'] > 0 else 1)  # 全灭才算失败，避免单源抖动让 Actions 变红


if __name__ == '__main__':
    main()
