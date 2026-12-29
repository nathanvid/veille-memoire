---
type: outil
domaine: agentique
statut: à explorer
tags: [agents proactifs, open source, planification]
site: https://docs.openclaw.ai
maj: 2026-12-29
---
# OpenClaw

## En bref
Agent personnel open source, qui tourne chez soi et exécute des tâches planifiées.

## Pourquoi ça m'intéresse
Référence des agents proactifs : ses idées se reprennent dans n8n ou chez un client.

## Points clés
- Revue des tâches récurrentes : après au moins cinq exécutions depuis la dernière revue, il propose de meilleures consignes ou un passage en script. Rien ne change sans accord ; propositions dans Inbox > System.
- La revue travaille avec des outils en lecture seule (plus `exec` si la tâche y a droit) et ne peut pas modifier la tâche.

## Comment l'essayer


## Limites
- Chaque revue est un appel de modèle en plus, une par jour et par agent au maximum. Pas de réglage de désactivation trouvé dans la page lue.
- Versions très fréquentes : cinq entre le 18 et le 28/12.

## Liens
- [[agents-proactifs]]
- [[nod]]
- [[cout-des-agents]]

## Historique
- 2026-12-29 : revue automatique des tâches (2026.12.18) et exécutions sautées corrigées (2026.12.22) ([notes](https://docs.openclaw.ai/releases/2026.12.18), [documentation](https://docs.openclaw.ai/automation/cron-jobs/managing-jobs), [Releasebot](https://releasebot.io/updates/openclaw))
