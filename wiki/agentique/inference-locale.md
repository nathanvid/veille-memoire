---
type: notion
domaine: agentique
statut: à explorer
tags: [local, llm, open-weights]
maj: 2026-12-19
---
# Inférence locale

## En bref
Faire tourner des modèles ouverts sur sa propre machine (GPU grand public, Mac, NPU) pour des agents locaux, sans API.

## Ce qu'il faut retenir
- MoE ouverts : seuls les experts actifs coûtent en calcul (Mistral 5 Nano : 95 B, 7 B actifs).
- Les forks de llama.cpp mettent en cache les experts les plus utilisés.

## Exemples et cas d'usage
- Mistral 5 Nano à 108 tok/s sur une RTX 3090 (chonk.cpp).
- Muse Glimmer 1.5 (30 B, Meta) sur un GPU grand public ou un Mac.
- Gemma 4 accéléré par LiteRT (RTX, Apple Neural Engine, NPU Intel).

## Pour un cours
Démo : même prompt sur un modèle local et une API, comparer latence et coût.

## Liens
- [[cout-des-agents]]

## Historique
- 2026-12-19 : chonk.cpp ([GitHub](https://github.com/V3sr/chonk.cpp)) 👍, Gemma 4 + LiteRT ([Google](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/)) 👍, Muse Glimmer 1.5 ([Meta](https://dev.meta.ai/models/muse-glimmer)) 👍
- 2026-12-18 : Mistral 5 Nano et Flash, MoE ouverts ([Mistral AI](https://mistral.ai/news/mistral-5/))
