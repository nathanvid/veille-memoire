---
domaine: securite
maj: 2026-12-27
---
# Alerte sécurité

## État du domaine
_Réécrit chaque dimanche par la tâche de veille._

- La chaîne de publication est la cible du moment : jetons volés, CI de forks, paquets piégés ([[supply-chain-ci]]).
- Une pull request de fork peut exécuter du code sans être fusionnée : aucun secret dans ces jobs.
- Un paquet Python piégé peut agir au simple import : figer les versions.
- Les conteneurs partagent le noyau de l'hôte : mettre à jour l'hôte, puis redémarrer ([[isolation-conteneurs]]).
- Les hébergeurs ne sont pas à l'abri ([[contabo]]).
- Les outils d'automatisation contiennent beaucoup de secrets : limiter les comptes sur une instance partagée ([[n8n]]).

**Pages clés** : [[supply-chain-ci]], [[isolation-conteneurs]]

## Tendances de la semaine (21 au 27/12)
- Dirty Wrap exploitée pour de vrai ; au 22/12, Ubuntu était encore sans correctif.
- Porte dérobée dans le paquet Debian `anacron` et PyMilvus 3.0.6 piégé sur PyPI.
- Fuite de secrets dans quatre nœuds IA de n8n, corrigée.

## Pages
- [[contabo]]
- [[isolation-conteneurs]]
- [[supply-chain-ci]]
