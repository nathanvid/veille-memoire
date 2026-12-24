---
type: notion
domaine: agentique
statut: à explorer
tags: [coûts, tokens]
maj: 2026-12-24
---
# Coût des agents

## En bref
Un agent consomme bien plus de tokens qu'une requête humaine : le bon indicateur est le coût par tâche, pas le prix par token.

## Ce qu'il faut retenir
- Nov. 2026 : 79 % des tokens OpenRouter viennent d'usages agentiques ; une requête d'agent pèse ~24 fois une requête humaine.
- Comparer les modèles en coût par tâche, sur un axe linéaire, en regroupant par fournisseur.

## Exemples et cas d'usage
- Chiffrer un agent client : tokens par tâche × prix, pas prix catalogue.
- Réduire le contexte relu : [[context-mode]].

## Pour un cours
Montrer deux modèles au même prix par token mais au coût par tâche très différent.

## Liens
- [[kimi]]
- [[mode-persistant]]
- [[claude]]
- [[context-mode]]
- [[evaluation-des-agents]]

## Historique
- 2026-12-24 : Kimi K3.2 Flash, 0,33 $ de sortie par tâche moyenne (calcul : 277 000 tokens × 1,20 $/M) malgré un prix au token très bas ([The Decoder](https://the-decoder.com/moonshots-kimi-k3-2-flash-matches-pro-in-benchmarks-but-burns-through-far-more-tokens/))
- 2026-12-22 : Opus 5.6 « low » fait mieux qu'Opus 5.5 « max » pour 1,42 $ contre 12,22 $ par tâche ([Latent Space](https://latent.space/p/ainews-claude-opus-sonnet-5-6/))
- 2026-12-20 : comparer en coût par tâche ([lukasschwab.me](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html))
- 2026-12-17 : rapport OpenRouter, 79 % des tokens sont agentiques ([Developpez.com](https://intelligence-artificielle.developpez.com/actu/390209/Etat-de-l-IA-en-2026-ce-que-revelent-3-100-000-milliards-de-jetons-sur-l-utilisation-de-l-IA-dans-le-monde-cette-annee-un-rapport-d-openrouter-ai/)) 👍
