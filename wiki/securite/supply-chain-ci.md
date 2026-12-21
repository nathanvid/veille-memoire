---
type: notion
domaine: securite
statut: à explorer
tags: [ci, github, redis]
maj: 2026-12-20
---
# Attaques de la chaîne CI / supply chain

## En bref
L'attaquant passe par un poste ou un jeton de développeur, puis par la CI, pour pousser du code ou voler des secrets.

## Ce qu'il faut retenir
- Un jeton GitHub volé et un pipeline de publication sans revue suffisent.
- Des workflows CI malveillants servent à extraire les secrets.

## Exemples et cas d'usage
- Redis (déc. 2026) : workflows malveillants dans des dépôts publics, clé de signature APT exposée.
- 1Password (nov. 2026) : faux test d'embauche, rebond SSH, jeton GitHub volé, code en production 24 min.

## Pour un cours
Cas d'école à dérouler étape par étape, puis vérifier ses propres dépôts.

## Liens
- [[contabo]]

## Historique
- 2026-12-20 : post-mortem 1Password ([The Register](https://www.theregister.com/security/2026/12/18/1password-to-ditch-corporate-linux-devices-after-bogus-job-interview-led-to-breach/5317662))
- 2026-12-19 : Redis, clé de signature APT exposée ([KnoxCall](https://knoxcall.com/blog/article/redis-github-breach-package-signing-key)) 👍
- 2026-12-17 : Redis confirme une intrusion ([Redis](https://redis.io/blog/security-incident-redis-development-systems-122026/)) 👍
