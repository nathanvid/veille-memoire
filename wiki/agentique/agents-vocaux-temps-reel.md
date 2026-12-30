---
type: notion
domaine: agentique
statut: à explorer
tags: [voix, modèles]
maj: 2026-12-30
---
# Agents vocaux temps réel

## En bref
Modèles qui écoutent, parlent (et voient) en même temps (full-duplex), pensés pour des agents vocaux en production.

## Ce qu'il faut retenir
- Cible de latence : premier token en moins de 1,5 s au 95e centile. Le plus précis n'est pas forcément utilisable.
- aiewf-eval (30 échanges, copie du 13/12/2026), réussite puis P95 : Muse Spark 1.3 100 % / 9,1 s ; Sonnet 5.5 99,9 % / 2,1 s ; Gemini 3.7 Flash 99,9 % / 1,7 s ; GPT-5.5 sans raisonnement 98,2 % / 1,2 s.
- Trois sorties en trois jours mi-décembre 2026 : Gemini Live 1 / Live Duplex 1, GPT-Live-1.2, Inkling Interaction.

## Exemples et cas d'usage
- Accueil téléphonique, assistance terrain avec la caméra.

## Pour un cours
Comparer un pipeline STT → LLM → TTS et un modèle full-duplex.

## Liens
- [[gemini]]

## Historique
- 2026-12-30 : benchmark vocal du créateur de Pipecat ; Pipecat devient une fondation indépendante ([Latent Space](https://latent.space/p/the_future_of_computing_is_a_conversation_kwindla_hultman_kramer_deepgram/), [aiewf-eval](https://github.com/kwindla/aiewf-eval))
- 2026-12-19 : GPT-Live-1.2, vidéo full-duplex ([OpenAI](https://openai.com/index/introducing-gpt-live-1-2/)) 👍
- 2026-12-17 : Gemini Live 1 et Live Duplex 1 ([Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/)) 👍
