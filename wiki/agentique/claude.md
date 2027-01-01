---
type: outil
domaine: agentique
statut: à explorer
tags: [modèles, API]
site: https://platform.claude.com/docs
maj: 2027-01-01
---
# Claude (modèles et API)

## En bref
Les modèles d'Anthropic, utilisés via l'API, OpenRouter ou Claude Code. Cette page suit ce qui change pour mes agents.

## Pourquoi ça m'intéresse
Mon modèle principal : un changement d'API ou de coût par tâche touche directement mes workflows.

## Points clés
- Refus de sécurité : statut 200, `stop_reason: "refusal"`, détail dans `stop_details`. Tester ce champ avant de lire la réponse et compter les refus à part. Repli vers un autre modèle : à activer (bêta) ou à coder. Un refus en cours de réponse est facturé.
- Consignes d'Opus 5.6 : trier régulièrement les règles, lui demander s'il suit trop strictement une contrainte citée en passant. Interdits stricts dans des hooks ou du code, pas dans CLAUDE.md. `/doctor prompt-audit` repère les vieilles consignes.
- Tests : ceux des fichiers modifiés une fois, puis la suite complète une seule fois. Une cible de temps accélère les longues tâches, mais le modèle peut en abandonner certaines.
- Effort `medium` : 57,6 pour 1,64 $ par tâche, contre 59,8 pour 10,92 $ en `max` (Coding Agent Index).
- Opus 5.6 : 4 $ / 20 $ par million de tokens ; Sonnet 5.6 : 2 $ / 10 $ (prix inchangés).
- Le réglage qui compte est l'effort : Opus 5.6 « low » obtient 59 sur l'indice Artificial Analysis pour 1,42 $ par tâche.
- Migration vers Opus 5.6 : thinking toujours actif (le désactiver renvoie une erreur 400), effort par défaut `medium`, tokens de réflexion comptés dans `max_tokens`.
- Sorties structurées d'Opus 5.6 : schéma JSON non garanti ; gérer `schema_enforcement_failed` (statut 200) avec des relances limitées, et lire le dernier bloc `text`.

- Messagerie entre projets : un projet confie une question ou un travail à un autre, après accord. Active par défaut (Project settings > General) ; absente du terminal et des IDE.

## Comment l'essayer


## Limites
- Opus et Sonnet 5.6 refusent une partie des demandes légitimes de maths et de cryptographie.
- Claude Desktop : test caché contre les fermes de comptes (15 au 27/12), moins de 10 % des comptes Free, Pro, Max et Ultra, Windows et macOS. Identifiants d'appareil hachés, matériel, réseau et région collectés, suppression annoncée. Arrêté ; mettre à jour en 20.3155.2 ou plus (canal stable).
- Opus 5.6 : rétention des données de 30 jours, sauf organisation éligible au zero data retention.
- Sonnet 5.6 coûte environ 10 % de plus dans Claude Code aux réglages par défaut.
- Opus 5.6 redirige la recherche sur le pré-entraînement des LLM vers Opus 5.5.

- Claude Desktop et Sift (prestataire antifraude) : un utilisateur montre une requête du 11/09 (macOS) avec des titres de conversations et l'identifiant du compte, sans le contenu des messages. Une seule source, version actuelle non vérifiée. Éviter les données sensibles dans les titres.

## Liens
- [[cout-des-agents]]
- [[agents-de-code]]
- [[automationbench]]

## Historique
- 2027-01-01 : titres de conversations dans une requête vers Sift, selon un utilisateur ([dépôt](https://github.com/DavidBellamy/claude-sift-beacon-evidence), [explainx.ai](https://explainx.ai/blog/claude-desktop-sift-glistening-summit-fingerprinting-after-umber-finch-claimed-vs-verified-december-2026), [FindGoodAI](https://www.findgoodai.com/claude-desktop-sift-glistening-summit/))
- 2026-12-29 : Anthropic détaille le test de Claude Desktop, du 15 au 27/12, et corrige l'application ([Anthropic](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude), [Umber-Finch-check](https://github.com/LayoutXML/Umber-Finch-check))
- 2026-12-28 : refus en HTTP 200 et repli à activer ([doc Claude](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback), [Computerworld](https://computerworld.com/article/4264391/anthropics-claude-5-6-models-may-quietly-switch-to-older-versions.html), [Magica](https://magica.com/news/anthropic-claude-safeguards-block-mathematics-research)) ; contrôle caché de l'appareil dans Claude Desktop pour Windows, confirmé puis désactivé ([Chip Dispatch](https://chipdispatch.com/articles/153-native-system-queries-anthropic-pulls-hidden-claude-desktop-device-check), [MLQ.ai](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/))
- 2026-12-27 : Sholto Douglas (Anthropic) juge la 5.6 trop attachée aux règles ([Simon Willison](https://simonwillison.net/2026/Dec/26/sholto-douglas/)) ; guide de prompt d'Anthropic ([The Decoder](https://the-decoder.com/how-to-prompt-claude-opus-5-6-according-to-anthropics-new-guide/)) ; réglages testés ([Vanja Petreski](https://vanja.io/opus-5-6-tuning/))
- 2026-12-25 : messagerie entre projets en bêta depuis le 22/12, Pro, Max et Ultra ([Unite.AI](https://www.unite.ai/anthropic-adds-cross-project-messaging-to-claude-apps-in-beta/))
- 2026-12-22 : sortie d'Opus 5.6 et Sonnet 5.6 ([Anthropic](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), [guide de migration](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide.md), [Latent Space](https://latent.space/p/ainews-claude-opus-sonnet-5-6/))
