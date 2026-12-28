---
type: outil
domaine: dev
statut: à explorer
tags: [versionnement]
site: https://git-scm.com
maj: 2026-12-28
---
# Git

## En bref
Gestionnaire de versions ; page consacrée aux nouveautés.

## Pourquoi ça m'intéresse
Outil quotidien et sujet de cours.

## Points clés
- « Dumb protocol » : un dépôt se clone en lecture seule depuis de simples fichiers HTTP (Caddy suffit), sans logiciel Git sur le serveur.
- 2.98 : `git history squash base..tip` (`--dry-run`), `transfer.connectivityCheck=auto` pour les gros dépôts, `git blame` lit `.git-blame-ignore-revs`.
- 3.0 à venir : SHA-256 et reftable par défaut pour les nouveaux dépôts, Rust requis pour compiler.

## Comment l'essayer


## Limites
Gain de vitesse surtout sur les très gros dépôts.

## Liens


## Historique
- 2026-12-28 : dépôts publics servis en fichiers statiques ([Alex Chan](https://alexwlchan.net/2026/static-git/), [Simon Willison](https://simonwillison.net/2026/Dec/27/git-repos-static/))
- 2026-12-24 : Git 2.98 ([Developpez.com](https://alm.developpez.com/actu/390428/Git-2-98-ameliore-les-operations-de-push-et-de-fetch-pour-les-depots-volumineux-grace-a-une-verification-incrementielle-de-la-connectivite-facultative-en-amont-de-Git-3-0/))
