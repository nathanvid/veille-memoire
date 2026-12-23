---
type: notion
domaine: automatisation
statut: à explorer
tags: [production, gouvernance]
maj: 2026-12-23
---
# Gouvernance des agents

## En bref
Qui répond d'un agent IA en production : un responsable, un registre, des approbations datées.

## Ce qu'il faut retenir
- Trois réponses possibles à un appel d'API : refuser, demander une approbation, journaliser. Une règle donnée comme simple skill reste une consigne ; seul un contrôle externe l'impose.
- Un responsable métier distinct du constructeur, qui peut arrêter l'agent sans être pénalisé.
- Une fiche par agent : droits et actions réelles.
- Approbation datée ; tout nouvel accès en écriture l'annule.

## Exemples et cas d'usage
- agent-policies (Apache-2.0, très récent) : règles pour GitHub, Notion, Stripe, HubSpot… à reprendre comme liste d'étapes d'approbation dans n8n.
- Page de gouvernance livrée avec chaque agent client.

## Pour un cours
Faire remplir la fiche pour un agent fictif.

## Liens
- [[make]]

## Historique
- 2026-12-23 : agent-policies, règles par défaut pour 9 API ([GitHub](https://github.com/swytchcodehq/agent-policies))
- 2026-12-21 : la grille de Make ([Make Blog](https://www.make.com/blog/ai-agent-accountability))
