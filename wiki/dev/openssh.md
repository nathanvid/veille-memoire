---
type: outil
domaine: dev
statut: à explorer
tags: [ssh, linux]
site: https://www.openssh.org
maj: 2026-12-31
---
# OpenSSH

## En bref
Le client et le serveur SSH de presque tous les VPS. Cette page suit les réglages par défaut qui changent.

## Pourquoi ça m'intéresse
Un changement de défaut peut casser un script de déploiement ou une CI.

## Points clés
- 10.7 : `ssh-keygen` crée des clés ECDSA P-384 par défaut ; `-t ed25519` pour garder l'ancien type.
- 10.7 : les sockets ControlPath (`%C`, `%j`) des anciennes versions ne correspondent plus.
- 10.7 : `*`, `?`, `[`, `]` refusés dans un nom d'hôte ou d'utilisateur en ligne de commande.
- 10.7 : un agent SSH transféré refuse par défaut l'ajout de clés FIDO et le retrait de fournisseurs PKCS#11.

## Comment l'essayer


## Limites
- Failles corrigées en 10.7 : multiplexage en mode `-O proxy`, Kerberos, LDNS (usages particuliers).

## Liens
- [[git]]

## Historique
- 2026-12-31 : OpenSSH 10.7, sortie le 28/12 ([notes de version](https://www.openssh.org/releasenotes.html))
