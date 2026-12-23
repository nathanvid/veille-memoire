---
type: notion
domaine: agentique
statut: à explorer
tags: [évaluation, observabilité]
maj: 2026-12-23
---
# Évaluation des agents

## En bref
Un score de benchmark ne vaut que si on a lu les traces : les benchmarks ont des bugs, et les agents échouent de façon visible dans leurs traces.

## Ce qu'il faut retenir
- Un modèle qui note le travail d'une copie de lui-même est un juge fragile : croiser avec d'autres modèles et un échantillon relu par un humain.
- Audit de Terminal-Bench 4 : 41 tâches sur 65 évaluaient des règles absentes de l'énoncé.
- Les traces (Sentry, etc.) révèlent les boucles de recherche vides et le contexte qui gonfle.

## Exemples et cas d'usage
- Diagnostic d'un agent qui atteint sa limite d'étapes sans répondre.

## Pour un cours
Faire lire des traces d'agent aux étudiants avant de leur montrer un score.

## Liens
- [[automationbench]]
- [[cout-des-agents]]

## Historique
- 2026-12-23 : Ethan Mollick, 5 327 tâches de bureau : 52 % prêtes à l'emploi, 33 % corrigeables en 30 min ou moins, jugées surtout par Claude lui-même ([One Useful Thing](https://www.oneusefulthing.org/p/machines-i-built-in-my-sleep))
- 2026-12-22 : AutomationBench 1.5 exige 5 essais réussis sur 5 ([Zapier](https://zapier.com/blog/introducing-automationbench-1-5/))
- 2026-12-19 : « Lies, Damned Lies, and AI Benchmarks » ([hamel.dev](https://hamel.dev/blog/posts/benchmarks/)) 👍
- 2026-12-17 : un agent qui cherche sans répondre, diagnostiqué avec Sentry ([dev.to](https://dev.to/gmassello/my-ai-agent-kept-searching-and-never-answered-sentry-showed-me-why-53hp))
