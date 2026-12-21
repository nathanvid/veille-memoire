---
type: outil
domaine: agentique
statut: à explorer
tags: [contexte, claude-code, coûts]
site: https://github.com/mksglu/context-mode
maj: 2026-12-21
---
# context-mode

## En bref
Serveur MCP + hooks qui garde les données brutes hors du contexte des agents de code : seule la sortie des commandes y entre.

## Pourquoi ça m'intéresse
Le coût de mes agents vient surtout du contexte relu à chaque étape ; piste directe pour Claude Code.

## Points clés
- Sandbox par appel, mémoire de session dans SQLite (FTS5, BM25) qui survit à la compaction.
- Gain annoncé par l'auteur : 315 Ko ramenés à 5,4 Ko (-98 %).
- 17 outils pris en charge (Claude Code, Codex CLI, Cursor, Gemini CLI…).

## Comment l'essayer
Dans Claude Code : `/plugin marketplace add mksglu/context-mode` puis `/plugin install context-mode@context-mode`.

## Limites
Licence Elastic 2.0 (pas libre au sens strict) ; chiffres non vérifiés.

## Liens
- [[cout-des-agents]]
- [[agents-de-code]]
- [[hindsight]]

## Historique
- 2026-12-21 : +5 602 étoiles sur la semaine du 12 au 18/12 ([GitHub](https://github.com/mksglu/context-mode))
