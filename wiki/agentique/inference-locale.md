---
type: notion
domaine: agentique
statut: à explorer
tags: [local, llm, open-weights]
maj: 2027-01-01
---
# Inférence locale

## En bref
Faire tourner des modèles ouverts sur sa propre machine (GPU grand public, Mac, NPU) pour des agents locaux, sans API.

## Ce qu'il faut retenir
- Modèles ouverts de moins de 40 Md de paramètres : 11,2 mois de retard en moyenne (IC 90 % : 9,8 à 12,2), 5 à 7 mois en code agentique, environ 28 mois en rappel de faits. D'où l'intérêt de les associer à un RAG.
- MoE ouverts : seuls les experts actifs coûtent en calcul (Mistral 5 Nano : 95 B, 7 B actifs).
- Les forks de llama.cpp mettent en cache les experts les plus utilisés.

## Exemples et cas d'usage
- MacBook Pro M5 Pro 48 Go : 38 tok/s pour Muse Glimmer 1.5, 157 tok/s pour Qwen4 35B-A3B (une seule tâche mesurée).
- Mistral 5 Nano à 108 tok/s sur une RTX 3090 (chonk.cpp).
- Muse Glimmer 1.5 (30 B, Meta) sur un GPU grand public ou un Mac.
- Gemma 4 accéléré par LiteRT (RTX, Apple Neural Engine, NPU Intel).

## Pour un cours
Démo : même prompt sur un modèle local et une API, comparer latence et coût.

## Liens
- [[cout-des-agents]]

## Historique
- 2027-01-01 : River-1-Base, poids ouverts, 2 660 Md de paramètres dont 52,8 Md actifs, environ 5,3 To : hors de portée en local ; attendre une version ajustée par API ([Simon Willison](https://simonwillison.net/2026/Dec/31/grok-5-river-1/), [River](https://river.ai/river-1-base))
- 2026-12-27 : Epoch AI mesure le retard des petits modèles ouverts sur la pointe ([Epoch AI](https://epoch.ai/data-insights/laptop-open-models-eci-gap))
- 2026-12-19 : chonk.cpp ([GitHub](https://github.com/V3sr/chonk.cpp)) 👍, Gemma 4 + LiteRT ([Google](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/)) 👍, Muse Glimmer 1.5 ([Meta](https://dev.meta.ai/models/muse-glimmer)) 👍
- 2026-12-18 : Mistral 5 Nano et Flash, MoE ouverts ([Mistral AI](https://mistral.ai/news/mistral-5/))
