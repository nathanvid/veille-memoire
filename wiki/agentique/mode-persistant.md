---
type: outil
domaine: agentique
statut: à explorer
tags: [agents, openai, longue durée]
site: https://developers.openai.com/api/docs/guides/persistent-reasoning
maj: 2026-12-24
---
# Mode persistant (OpenAI)

## En bref
Réglage de GPT-6.3 Astra qui garde une seule tâche ouverte jusqu'à 24 h, au lieu d'enchaîner des tours où le contexte se perd.

## Pourquoi ça m'intéresse
Tâches longues et vérifiables pour un client : migration de code, audit, optimisation.

## Points clés
- Responses API, en bêta : `reasoning.experimental.persistent.deadline` à `"24h"`, outil `clock` obligatoire, `reasoning.effort` à omettre, `background: true` conseillé.
- L'attente et les appels d'outils comptent dans les 24 h ; après l'échéance, statut `incomplete` (`reasoning_deadline_exceeded`).
- Réserver aux tâches où le modèle peut mesurer ses progrès ; écrire le critère de réussite avant de lancer.

## Comment l'essayer


## Limites
- Aucun plafond de dépense : compter soi-même les tokens. Tarif : 8 $ en entrée et 40 $ en sortie par million, 16 $ et 60 $ au-delà de 272 000 tokens d'entrée.
- Incompatible avec la Conversations API, `truncation` et le multi-agent de la Responses API.

## Liens
- [[agents-proactifs]]
- [[cout-des-agents]]
- [[derive-des-agents]]

## Historique
- 2026-12-24 : entretien avec Vaibhav Srivastav, OpenAI ([Latent Space](https://latent.space/p/openai-agentic-modes/), [guide OpenAI](https://developers.openai.com/api/docs/guides/persistent-reasoning), [rohitai.com](https://rohitai.com/blog/astra-persistent-mode-costs-deadlines))
