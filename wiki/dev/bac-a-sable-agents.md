---
type: notion
domaine: dev
statut: à explorer
tags: [agents, isolation, sandbox]
maj: 2026-12-24
---
# Bac à sable pour agents

## En bref
Exécuter un agent dans un environnement qui limite ce qu'il peut lire, lancer et envoyer. Les consignes (CLAUDE.md) sont un règlement ; le bac à sable est la porte fermée à clé.

## Ce qu'il faut retenir
- Trois questions : que peut lire l'agent, que peut-il exécuter, où ses données peuvent-elles aller ?
- Firecracker : micro-VM avec son propre noyau, Docker sans modification, hôte KVM nécessaire.
- gVisor : noyau en espace utilisateur, sans KVM, GPU NVIDIA pris en charge, compatibilité partielle (295 appels système sur 385).
- Les deux ont eu des évasions en 2026 : suivre les mises à jour. gVisor : au moins `release-20261130.0`, correctif jugé incomplet.

## Exemples et cas d'usage
- VPS sans KVM : gVisor. Agent qui doit lancer Docker : Firecracker.
- PocketOS (avril 2026) : un agent a trouvé un jeton Railway et supprimé un volume de production.

## Pour un cours
Comparer conteneur, gVisor et micro-VM : où se trouve le noyau, et qui le partage ?

## Liens
- [[isolation-conteneurs]]
- [[derive-des-agents]]
- [[agents-de-code]]

## Historique
- 2026-12-24 : comparatif Firecracker et gVisor, écrit par un vendeur de Firecracker ([E2B](https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes)) ; limites plutôt que consignes ([GitGuardian](https://blog.gitguardian.com/coding-agent-security-developers/))
