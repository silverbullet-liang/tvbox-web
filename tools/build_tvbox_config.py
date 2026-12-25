#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 index.html 的 DEFAULT_SOURCES 生成 tvbox.txt（TVBox 通用配置，JSON 内容）。

TVBox / 影视仓 / OK影视 的「配置地址」填：
  https://silverbullet-liang.github.io/tvbox-web/tvbox.txt
或本仓库 raw 地址。每次增删改数据源后必须重新运行本脚本（发版脚本已自动调用）：
  python3 tools/build_tvbox_config.py
校验是否与 index.html 一致（不一致退出码 1）：
  python3 tools/build_tvbox_config.py --check
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'index.html')
OUT = os.path.join(ROOT, 'tvbox.txt')
SITE_URL = 'https://silverbullet-liang.github.io/tvbox-web/'

ENTRY = re.compile(
    r'\{\s*key:"([^"]+)",\s*cat:"[^"]*",\s*name:"([^"]+)",\s*api:"([^"]+)",\s*type:(\d+)')


def build():
    html = open(SRC, encoding='utf-8').read()
    m = re.search(r'const DEFAULT_SOURCES=\[(.*?)\];', html, re.S)
    if not m:
        sys.exit('index.html 中找不到 DEFAULT_SOURCES')
    sites = []
    for key, name, api, typ in ENTRY.findall(m.group(1)):
        sites.append({
            'key': key,
            'name': name,
            'type': int(typ),
            'api': api,
            'searchable': 1,
            'quickSearch': 1,
            'filterable': 1,
        })
    if not sites:
        sys.exit('DEFAULT_SOURCES 解析结果为空')
    conf = {
        'spider': '',
        'wallpaper': '',
        'logo': SITE_URL + 'favicon.png',
        'sites': sites,
        'lives': [],
        'parses': [],
    }
    return json.dumps(conf, ensure_ascii=False, indent=2) + '\n'


def main():
    text = build()
    check = '--check' in sys.argv
    old = open(OUT, encoding='utf-8').read() if os.path.exists(OUT) else ''
    if check:
        if old != text:
            print('tvbox.txt 与 index.html 的 DEFAULT_SOURCES 不一致，请运行 python3 tools/build_tvbox_config.py')
            sys.exit(1)
        print('tvbox.txt 已是最新（%d 个源）' % len(json.loads(text)['sites']))
        return
    if old != text:
        open(OUT, 'w', encoding='utf-8').write(text)
        print('已生成 tvbox.txt（%d 个源）' % len(json.loads(text)['sites']))
    else:
        print('tvbox.txt 无变化（%d 个源）' % len(json.loads(text)['sites']))


if __name__ == '__main__':
    main()
