---
type: notion
domaine: securite
statut: à explorer
tags: [ci, github, redis]
maj: 2026-12-28
---
# Attaques de la chaîne CI / supply chain

## En bref
L'attaquant passe par un poste ou un jeton de développeur, puis par la CI, pour pousser du code ou voler des secrets.

## Ce qu'il faut retenir
- Une pull request de fork peut exécuter du code sans être fusionnée : pas de secret dans ces jobs (`workflow_run` compris), approbation des builds de forks, commande de build fixée dans les réglages Vercel ou Netlify.
- Un jeton GitHub volé et un pipeline de publication sans revue suffisent.
- Des workflows CI malveillants servent à extraire les secrets.

## Exemples et cas d'usage
- Faux `nix-update` (oct. 2026) : binaire dans le dossier personnel, lancé par un minuteur systemd utilisateur. Vérifier : `systemctl --user list-timers` et `systemctl list-timers`.
- anacron 2.3-46 à 2.3-53 (déc. 2026) : code caché dans un commit présenté comme une correction, exécute en root un fichier précis de `/tmp`. Touchés : Debian testing, Ubuntu 26.10, Kali. Non touchés : Debian 13 et Ubuntu 26.04 LTS, et antérieures. Vérifier : `dpkg-query -W anacron`. Corrigé en 2.3-53.1 (Debian).
- PyMilvus 3.0.6 (déc. 2026) : code lancé au simple import, publié via un compte d'automatisation et la publication automatique PyPI ; vise aussi les configurations d'agents de code. Un bug a bloqué l'envoi, aucun vol confirmé.
- Redis (déc. 2026) : workflows malveillants dans des dépôts publics, clé de signature APT exposée.
- 1Password (nov. 2026) : faux test d'embauche, rebond SSH, jeton GitHub volé, code en production 24 min.

## Pour un cours
Cas d'école à dérouler étape par étape, puis vérifier ses propres dépôts.

## Liens
- [[isolation-conteneurs]]
- [[contabo]]

## Historique
- 2026-12-28 : faux service `nix-update` sur un portable NixOS, origine inconnue ([NixOS Discourse](https://discourse.nixos.org/t/found-a-backdoor-on-my-nixos-laptop-disguised-as-a-nix-update-service/80793))
- 2026-12-25 : porte dérobée dans le paquet Debian `anacron`, CVE-2026-159651 ([oss-security](https://www.openwall.com/lists/oss-security/2026/12/24/12), [The Hacker News](https://thehackernews.com/2026/12/google-uncovers-linux-backdoor-hidden.html), [SecurityOnline](https://securityonline.info/anacron-backdoor-debian-ubuntu/), [PBX Science](https://pbxscience.com/backdoor-found-in-debians-anacron-package-some-ubuntu-releases-affected/))
- 2026-12-24 : PyMilvus 3.0.6 piégé sur PyPI le 22/12, retiré ; revenir à la 3.0.5 ([Cyber Security News](https://cybersecuritynews.com/pymilvus-3-0-6-supply-chain-attack/))
- 2026-12-23 : des pull requests de forks exécutent du code dans la CI de neuf projets, dont Gemini CLI et Supabase, sans impact client pour ce dernier ([CSO Online](https://www.csoonline.com/article/4264380/malicious-github-pull-requests-expose-secrets-without-a-single-code-merge.html), [StepSecurity](https://www.stepsecurity.io/blog/massimotest2028-pull-request-ci-attack), [Supabase](https://supabase.com/changelog/design-system-fork-pr-vercel-preview))
- 2026-12-20 : post-mortem 1Password ([The Register](https://www.theregister.com/security/2026/12/18/1password-to-ditch-corporate-linux-devices-after-bogus-job-interview-led-to-breach/5317662))
- 2026-12-19 : Redis, clé de signature APT exposée ([KnoxCall](https://knoxcall.com/blog/article/redis-github-breach-package-signing-key)) 👍
- 2026-12-17 : Redis confirme une intrusion ([Redis](https://redis.io/blog/security-incident-redis-development-systems-122026/)) 👍
