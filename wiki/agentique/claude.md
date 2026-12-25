---
type: outil
domaine: agentique
statut: à explorer
tags: [modèles, API]
site: https://platform.claude.com/docs
maj: 2026-12-25
---
# Claude (modèles et API)

## En bref
Les modèles d'Anthropic, utilisés via l'API, OpenRouter ou Claude Code. Cette page suit ce qui change pour mes agents.

## Pourquoi ça m'intéresse
Mon modèle principal : un changement d'API ou de coût par tâche touche directement mes workflows.

## Points clés
- Opus 5.6 : 4 $ / 20 $ par million de tokens ; Sonnet 5.6 : 2 $ / 10 $ (prix inchangés).
- Le réglage qui compte est l'effort : Opus 5.6 « low » obtient 59 sur l'indice Artificial Analysis pour 1,42 $ par tâche.
- Migration vers Opus 5.6 : thinking toujours actif (le désactiver renvoie une erreur 400), effort par défaut `medium`, tokens de réflexion comptés dans `max_tokens`.
- Sorties structurées d'Opus 5.6 : schéma JSON non garanti ; gérer `schema_enforcement_failed` (statut 200) avec des relances limitées, et lire le dernier bloc `text`.

- Messagerie entre projets : un projet confie une question ou un travail à un autre, après accord. Active par défaut (Project settings > General) ; absente du terminal et des IDE.

## Comment l'essayer


## Limites
- Opus 5.6 : rétention des données de 30 jours, sauf organisation éligible au zero data retention.
- Sonnet 5.6 coûte environ 10 % de plus dans Claude Code aux réglages par défaut.
- Opus 5.6 redirige la recherche sur le pré-entraînement des LLM vers Opus 5.5.

## Liens
- [[cout-des-agents]]
- [[agents-de-code]]
- [[automationbench]]

## Historique
- 2026-12-25 : messagerie entre projets en bêta depuis le 22/12, Pro, Max et Ultra ([Unite.AI](https://www.unite.ai/anthropic-adds-cross-project-messaging-to-claude-apps-in-beta/))
- 2026-12-22 : sortie d'Opus 5.6 et Sonnet 5.6 ([Anthropic](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), [guide de migration](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide.md), [Latent Space](https://latent.space/p/ainews-claude-opus-sonnet-5-6/))
