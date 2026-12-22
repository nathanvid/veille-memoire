---
type: notion
domaine: agentique
statut: à explorer
tags: [évaluation, observabilité]
maj: 2026-12-22
---
# Évaluation des agents

## En bref
Un score de benchmark ne vaut que si on a lu les traces : les benchmarks ont des bugs, et les agents échouent de façon visible dans leurs traces.

## Ce qu'il faut retenir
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
- 2026-12-22 : AutomationBench 1.5 exige 5 essais réussis sur 5 ([Zapier](https://zapier.com/blog/introducing-automationbench-1-5/))
- 2026-12-19 : « Lies, Damned Lies, and AI Benchmarks » ([hamel.dev](https://hamel.dev/blog/posts/benchmarks/)) 👍
- 2026-12-17 : un agent qui cherche sans répondre, diagnostiqué avec Sentry ([dev.to](https://dev.to/gmassello/my-ai-agent-kept-searching-and-never-answered-sentry-showed-me-why-53hp))
