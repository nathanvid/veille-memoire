---
type: outil
domaine: dev
statut: à explorer
tags: [sécurité, docker, dépendances]
site: https://github.com/google/osv-scanner
maj: 2026-12-31
---
# osv-scanner

## En bref
Scanner open source de Google (Apache 2.0) qui compare les dépendances d'un projet ou d'une image Docker à la base OSV.dev.

## Pourquoi ça m'intéresse
Voir vite quelles images d'un VPS ou d'un client sont à renouveler.

## Points clés
- Image : `osv-scanner scan image nom-image:tag` (Debian, Ubuntu, Alpine ; Python, Node, Go, Java).
- Projet : `osv-scanner scan source -r dossier`.
- Mode hors ligne : `--offline --download-offline-databases`.

## Comment l'essayer


## Limites
- Correction guidée expérimentale, npm et Maven seulement.
- Ne remplace pas la mise à jour du noyau de l'hôte.

## Liens
- [[isolation-conteneurs]]
- [[supply-chain-ci]]

## Historique
- 2026-12-31 : dans les tendances GitHub du jour ([GitHub](https://github.com/google/osv-scanner), [Trendshift](https://trendshift.io/))
