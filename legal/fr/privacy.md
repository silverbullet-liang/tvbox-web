<!-- v:2026-12-13b -->

# Politique de confidentialité

Cet outil est une page purement front-end. Il n'y a ni compte, ni inscription, et aucune collecte de numéro de téléphone, d'adresse e-mail, de pièce d'identité ou de donnée personnelle. Toutes les fonctions s'exécutent dans votre navigateur. Le site n'a ni serveur ni base de données d'utilisateurs.

Cette page décrit les données conservées sur votre appareil, les requêtes qui en sortent, la façon de les effacer, ainsi que le traitement de la langue et des sauvegardes.

## 1. Données conservées sur votre appareil

| Catégorie | Emplacement | Usage | Suppression |
|---|---|---|---|
| Préférences | localStorage, clés commençant par `tvbox_` | Thème, langue, réglages par défaut du lecteur, sources activées et résultats de disponibilité, détection des publicités et seuil, modèle de reconnaissance vocale, style des sous-titres, mode proxy CORS, sections de modèles repliées, préchargement | Effacer chaque élément dans les réglages, ou effacer les données du site |
| Acceptation des conditions | localStorage, clé `tvbox_legal_agree` | Enregistre la version et la date acceptées pour éviter une demande à chaque visite ; aucune donnée d'identité | Effacer les données du site |
| Favoris et historique | Base locale du navigateur (IndexedDB) | Page d'accueil, reprise de lecture, favoris, position de lecture | Effacer dans les réglages, ou effacer les données du site |
| Avatar et pseudo | Base locale du navigateur (IndexedDB) | Nom et avatar dans Regarder ensemble, générés automatiquement par défaut | Modifier dans les réglages, ou effacer les données du site |
| Messages de Regarder ensemble | Base locale du navigateur (IndexedDB) | Conserve les messages visibles sur cet appareil | Effacer les données du site |
| Sous-titres et style | localStorage | Contenu des sous-titres importés et style d'affichage | Effacer dans le lecteur ou les réglages |
| Fichiers de modèles | Cache du navigateur (Cache Storage, cache `tvbox-adm` et caches de reconnaissance vocale) | Modèles de détection des publicités et de reconnaissance vocale, téléchargés une fois puis réutilisés hors ligne | Supprimer le cache du modèle dans les réglages, ou effacer les données du site |
| Fichier de sauvegarde | Fichier que vous exportez | Migration vers un autre appareil | À conserver ou supprimer par vous-même |

Aucune de ces données n'a de copie côté serveur. Effacer les données du site ou désinstaller l'application web supprime les données locales ; aucune copie cloud ne permet de les restaurer. Les sauvegardes exportées ne sont pas conservées par cet outil.

## 2. Contenu d'une sauvegarde

Une sauvegarde exportée contient par défaut tous les réglages et données migrables : préférences, langue, liste des sources et interrupteurs, résultats de disponibilité, favoris, historique de visionnage, historique de recherche, détection des publicités et seuil, modèle vocal, style et sous-titres importés, réglages du lecteur, positions de lecture, profil et options de Regarder ensemble, version des conditions acceptée.

Seuls sont exclus : le cache de recommandations de l'accueil, les segments de téléchargement temporaires et les fichiers de poids des modèles. Le premier est régénérable, les deux autres sont volumineux et récupérables.

Les sauvegardes sont chiffrées en AES-GCM ; la clé est dérivée du mot de passe d'export par PBKDF2. Le fichier n'est créé que lorsque vous cliquez sur exporter et est enregistré où vous choisissez. L'import accepte aussi les sauvegardes d'anciennes versions (backupVersion 1) ; les champs manquants prennent des valeurs par défaut, donc une différence de version ne fait pas échouer l'import.

## 3. Requêtes qui quittent votre appareil

Ces requêtes sont la base de la lecture agrégée et de l'inférence locale ; elles ne peuvent pas être réalisées dans l'outil.

| Usage | Destinataire | Contenu envoyé | Visible par le destinataire |
|---|---|---|---|
| Recherche et récupération | Sources activées, API ajoutées par vous | Mots-clés de titre, pagination | Votre IP, identifiant du navigateur, requête |
| Relais CORS | Proxys CORS publics (doubaoapps par défaut, canal de secours disponible, désactivable) | URL cible et paramètres | Votre IP, URL cible, requête |
| Découverte de titres Douban | Douban (point d'accès rexxar en salle), proxy CORS Douban | Paramètres de pagination seulement ; le proxy ajoute le Référent du site cible | Votre IP et l'adresse demandée visibles par Douban et le proxy ; aucune donnée d'identité |
| Ressources du lecteur et de l'interface | jsDelivr, gcore.jsdelivr, unpkg, cdnjs, Iconify, mdui | Requêtes de ressources statiques | Votre IP, identifiant du navigateur, chemin |
| Modèles et documents juridiques | GitHub (silverbullet-liang/tvbox-web), jsDelivr, gcore.jsdelivr, ghproxy | Poids des modèles, index, documents juridiques | Votre IP, identifiant du navigateur, chemin |
| Regarder ensemble | Brokers MQTT publics (EMQX, HiveMQ) | Identifiant de salle et messages | Votre IP, identifiant de salle, contenu |
| Modèles de reconnaissance vocale | CDN hébergeant les fichiers | Requêtes de fichiers de modèles | Votre IP, identifiant du navigateur |
| État des sources, DNS et certificats | Les exécutions GitHub Actions de ce dépôt, Tencent DoH (doh.pub), Alibaba DoH (dns.alidns.com), Cloudflare DoH, Google DoH, les sources elles-mêmes | Noms de domaine, requêtes d'enregistrements A, poignées de main TLS | Les domaines interrogés et l'IP du runner GitHub, pas la vôtre |
| Signalement des risques | Ce site (GitHub Pages) | Requête JSON statique | Votre IP, identifiant du navigateur |
| Recherche de sous-titres en ligne | OpenSubtitles (rest.opensubtitles.org, dl.opensubtitles.org) | Mots-clés du titre, requêtes de téléchargement de sous-titres | Votre IP, identifiant du navigateur, le titre recherché |
| Recherche de sous-titres en ligne (Zimuku) | Zimuku (zimuku.org), proxy CORS Doubao, OCR.Space (API anonyme) | Mots-clés du titre, requêtes de téléchargement de sous-titres ; l'image CAPTCHA est envoyée à OCR.Space pour reconnaissance (en cas d'échec, traitement local sur l'appareil, rien n'est téléversé) | Votre IP, identifiant du navigateur, le titre recherché ; Zimuku et le proxy voient l'adresse de la requête, OCR.Space voit l'image CAPTCHA |

Les contrôles de disponibilité, de DNS et de certificats de la page d'état s'exécutent selon un calendrier sur les runners GitHub Actions, et non dans votre navigateur : votre IP n'est donc jamais transmise à ces résolveurs ni aux sources. Le lecteur ne demande que des fichiers statiques de ce site pour lire les résultats.

Les sources dont le certificat a expiré ou est invalide, qui ne permettent pas d'établir HTTPS ou qui ne prennent pas en charge HTTPS sont signalées comme à haut risque et désactivées par défaut. La raison est simple : les requêtes vers ces sources circulent en clair ou sans vérification d'identité, si bien que les Wi-Fi publics, les liens opérateur et les points d'accès malveillants peuvent lire voire modifier vos termes de recherche et vos requêtes. C'est aussi une mesure concrète de confidentialité : tant qu'une source est à haut risque, aucune requête n'est faite en votre nom. Dès que les résultats redeviennent normaux, elle est réactivée automatiquement ; vous pouvez toujours l'activer manuellement dans les réglages, à vos risques.

L'identifiant de salle de Regarder ensemble figure dans le lien de partage ; toute personne ayant le lien peut entrer, et les messages sont techniquement visibles par l'exploitant du broker. Ne partagez pas publiquement le lien si vous ne voulez pas être lu par des inconnus.

## 4. Ce qui n'est jamais envoyé

Les images et sons en cours de lecture, vos fichiers multimédias locaux et vos sauvegardes ne quittent jamais l'appareil.

La détection des publicités et la reconnaissance vocale s'exécutent localement : extraction d'images et de caractéristiques audio, inférence du modèle dans le navigateur, aucune image ni extrait audio n'est transmis. Les résultats sont écrits dans le stockage local.

Aucun outil d'analyse tiers, aucun SDK publicitaire, aucun suivi inter-sites, aucun cookie d'identification.

## 5. Autorisations

| Capacité | Moment de la demande | Usage | Effet si refusée |
|---|---|---|---|
| Notifications | Lorsque vous activez les rappels | Rappels de mise à jour et de messages | Pas de rappels, la lecture n'est pas affectée |
| Presse-papiers | Lorsque vous cliquez sur coller | Lire un lien de partage ou un mot de passe de sauvegarde | Saisie manuelle |
| Micro, caméra | Lorsque vous utilisez la fonction | Uniquement pour la reconnaissance choisie | Fonction indisponible |
| Plein écran, image dans l'image, maintien d'écran | Lorsque vous touchez le lecteur | Capacités standard du navigateur | Mode d'affichage indisponible |
| Accès aux fichiers locaux | Lorsque vous choisissez un fichier | Lire la sauvegarde, les sous-titres ou le média choisis | Import impossible |

Les autorisations ne sont jamais demandées en arrière-plan et le presse-papiers, le micro ou les fichiers ne sont jamais lus sans votre action.

## 6. Durée de conservation

Les données locales restent jusqu'à leur suppression ou l'effacement des données du site. Les caches de modèles restent jusqu'à leur suppression dans les réglages ou l'effacement par le navigateur.

Les données reçues par des tiers suivent leurs propres politiques ; cet outil ne les contrôle pas et n'en conserve aucune copie. Les messages de Regarder ensemble transitent par un broker public dont dépend la conservation : n'envoyez pas de contenu que vous ne voulez pas voir enregistré.

## 7. Vos droits

Vous pouvez consulter, modifier ou supprimer les données locales à tout moment : préférences et conditions via les données du site, favoris, historique, avatar, pseudo, sous-titres et caches de modèles dans les réglages. Vous pouvez aussi exporter une sauvegarde et l'importer sur un autre appareil.

Si vous refusez cette politique, cessez d'utiliser l'outil et effacez les données du site. Lors d'un changement de version des conditions, une nouvelle confirmation est demandée ; en cas de refus, l'outil n'est plus utilisé.

## 8. Mineurs

Cet outil n'est pas conçu pour les enfants de moins de 14 ans et ne collecte pas leurs informations. Les tuteurs doivent surveiller ce que les mineurs envoient dans les salles publiques de Regarder ensemble.

## 9. Langue de l'interface

L'interface est disponible en huit langues : 简体中文, 繁體中文, English, 日本語, 한국어, Français, Deutsch, Español. La langue est choisie automatiquement selon le navigateur à la première visite et peut être changée à tout moment dans les réglages. Le choix est stocké uniquement sur l'appareil (clé `tvbox_lang`) et n'est jamais transmis.

Les documents juridiques existent dans les huit langues avec un texte complet ; la documentation des modèles est actuellement en chinois simplifié et en anglais, les autres langues se rabattant sur l'anglais. Changer de langue ne modifie ni vos réglages ni vos données.

## 10. Modifications

Les mises à jour sont publiées sur cette page avec la date de version en tête. En cas de changement de version, l'ouverture de l'outil demande une nouvelle confirmation des trois documents ; sans accord, l'outil n'est pas utilisé.

## 11. Contact

Pour toute question, suggestion ou notification de droits, contactez l'auteur par un canal personnel. N'affichez pas de liens ou extraits précis portant atteinte au droit d'auteur dans les espaces publics.
