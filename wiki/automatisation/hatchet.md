---
type: outil
domaine: automatisation
statut: à explorer
tags: [python, tâches durables, open source]
site: https://hatchet.run
maj: 2027-01-01
---
# Hatchet

## En bref
Moteur open source (MIT) pour tâches de fond, agents et workflows durables : une tâche longue reprend après une panne.

## Pourquoi ça m'intéresse
Option en Python quand un workflow n8n devient surtout du code.

## Points clés
- Relances, plannings, webhooks, pauses, attente d'événements, DAG, interface de suivi ; SDK Python, TypeScript, Go et Ruby.
- Historique dans Postgres, RabbitMQ optionnel. Hatchet Lite : une seule image Docker, pour tests ou petite production.
- Selon le projet : plus durable que Celery, remplaçant possible de Temporal.

## Comment l'essayer
`hatchet server start` (CLI) lance une instance locale.

## Limites
- Plus gourmand qu'une file Redis ou RabbitMQ.
- Autoscaling, multi-région et SSO réservés à l'offre cloud.
- Page GitHub lue en copie d'octobre 2026 : version actuelle à vérifier.

## Liens
- [[n8n]]
- [[agents-de-code]]

## Historique
- 2027-01-01 : en tendance sur GitHub, pas une nouveauté ([GitHub](https://github.com/hatchet-dev/hatchet), [doc](https://docs.hatchet.run/self-hosting))
