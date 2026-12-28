---
type: outil
domaine: dev
statut: à explorer
tags: [docker, vps, https]
site: https://traefik.io
maj: 2026-12-28
---
# Traefik

## En bref
Reverse proxy qui découvre les conteneurs Docker par leurs labels et gère les certificats HTTPS tout seul.

## Pourquoi ça m'intéresse
Exposer proprement n8n et mes applications sur un VPS ; support de cours possible.

## Points clés
- `exposedByDefault: false`, puis `traefik.enable=true` sur chaque conteneur à exposer.
- Tester avec l'environnement staging de Let's Encrypt avant la production, à cause du quota.
- Socket Docker : `:ro` ne protège pas, il équivaut à root sur l'hôte.
- `acme.json` en permissions 600 ; images à version fixe ; jamais `api.insecure` sur un serveur.

## Comment l'essayer
_Rempli quand la page est « à creuser »._

## Limites
- Erreur 504 après 30 s : souvent le mauvais réseau Docker.
- Doubler les `$` d'un hash dans Compose. Un fichier dynamique cassé bloque la mise à jour des autres.

## Liens
- [[isolation-conteneurs]]
- [[n8n]]

## Historique
- 2026-12-28 : tutoriel complet en français, Traefik 3.8.3 ([RudeOps](https://www.rudeops.com/guides/traefik))
