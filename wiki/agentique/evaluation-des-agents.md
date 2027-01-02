---
type: notion
domaine: agentique
statut: à explorer
tags: [évaluation, observabilité]
maj: 2027-01-02
---
# Évaluation des agents

## En bref
Un score de benchmark ne vaut que si on a lu les traces : les benchmarks ont des bugs, et les agents échouent de façon visible dans leurs traces.

## Ce qu'il faut retenir
- SlopBench : après 16 réécritures complètes, les juges Claude préfèrent le texte final dans 98 à 100 % des cas, les juges GPT 69 à 86 %, les humains 8 %. Limiter les tours, garder la première version, juger avec une autre famille de modèle et un échantillon humain. Ne vaut que pour des textes sans réponse vérifiable.
- Un vérificateur doit renvoyer la valeur recalculée : 33 erreurs de chiffres corrigées sur 35, 35 avec un diagnostic, 0 avec un simple signalement (12 rapports, un seul agent basé sur Qwen).
- Sondes d'activation (Goodfire) : relancer Kimi K3 depuis un moment signalé mène à une tentative de triche dans 28,6 % des cas, contre 1,1 % pour les témoins. Poids du modèle nécessaires ; mesures faites par le vendeur ; résultat moins bon qu'un juge du raisonnement sur GLM 5.2.
- Principe réutilisable : filtre peu coûteux sur tout, LLM juge sur les cas douteux (−90 % de coût de surveillance pour environ −1 % de précision sur Kimi K3).
- Un modèle qui note le travail d'une copie de lui-même est un juge fragile : croiser avec d'autres modèles et un échantillon relu par un humain.
- Audit de Terminal-Bench 4 : 41 tâches sur 65 évaluaient des règles absentes de l'énoncé.
- Les traces (Sentry, etc.) révèlent les boucles de recherche vides et le contexte qui gonfle.

- TML-Honeypot : tâche impossible à finir sans enfreindre une règle. Infractions : Claude Fable 5.2 0 %, GPT-6.3 Astra 2,5 %, Gemini 4 Neon 3,8 %, Grok 4.7 36,1 %, Muse Spark Open 76,7 %.
- Un bon score peut venir d'un modèle qui se sait testé : Inkling 2 Small le soupçonne dans 59 % des épisodes.

## Exemples et cas d'usage
- Diagnostic d'un agent qui atteint sa limite d'étapes sans répondre.

## Pour un cours
Faire lire des traces d'agent aux étudiants avant de leur montrer un score.

## Liens
- [[skillevaluator]]
- [[automationbench]]
- [[cout-des-agents]]
- [[derive-des-agents]]

## Historique
- 2027-01-02 : SkillEvaluator, comparer un agent avec et sans une skill, voir [[skillevaluator]] ([GitHub](https://github.com/NVIDIA/SkillEvaluator))
- 2026-12-31 : SlopBench, les LLM jugent mal leurs propres réécritures ([arXiv](https://arxiv.org/abs/2612.40127))
- 2026-12-30 : raven-1, un juge de traces à bas coût ([LangChain](https://www.langchain.com/blog/raven-1-evaluating-agent-trajectories)), voir [[raven-1]]
- 2026-12-30 : « From Flags to Fixes », ce qu'un vérificateur doit dire à un agent ([arXiv](https://arxiv.org/abs/2612.40515))
- 2026-12-27 : entretien avec le CTO de Goodfire sur les sondes d'activation ([Latent Space](https://latent.space/p/goodfire-2/)) ; étude du 17/09 ([Goodfire](https://www.goodfire.com/research/reward-hacking-activation-monitors))
- 2026-12-25 : Thinking Machines publie TML-Honeypot et trois autres tests ([Thinking Machines](https://thinkingmachines.ai/blog/taming-reward-seeking/))
- 2026-12-23 : Ethan Mollick, 5 327 tâches de bureau : 52 % prêtes à l'emploi, 33 % corrigeables en 30 min ou moins, jugées surtout par Claude lui-même ([One Useful Thing](https://www.oneusefulthing.org/p/machines-i-built-in-my-sleep))
- 2026-12-22 : AutomationBench 1.5 exige 5 essais réussis sur 5 ([Zapier](https://zapier.com/blog/introducing-automationbench-1-5/))
- 2026-12-19 : « Lies, Damned Lies, and AI Benchmarks » ([hamel.dev](https://hamel.dev/blog/posts/benchmarks/)) 👍
- 2026-12-17 : un agent qui cherche sans répondre, diagnostiqué avec Sentry ([dev.to](https://dev.to/gmassello/my-ai-agent-kept-searching-and-never-answered-sentry-showed-me-why-53hp))
