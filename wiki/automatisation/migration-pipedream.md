---
type: notion
domaine: automatisation
statut: à explorer
tags: [migration, n8n, offre-client]
maj: 2026-12-26
---
# Migrer de Pipedream vers n8n

## En bref
Pipedream Workflows ferme le 31 mars 2027 ; les données sont supprimées au plus tard le 30 avril. Les utilisateurs doivent reconstruire leurs workflows ailleurs.

## Ce qu'il faut retenir
- Trigger HTTP → Webhook ; trigger planifié → Schedule Trigger ; `$.respond()` → Respond to Webhook ; comptes connectés → credentials.
- `{{steps.x.$return_value}}` → `$('x').item.json`.
- L'export (un JSON par workflow) exclut jetons, secrets, variables d'environnement, Data Stores, fichiers et historique.
- Pipedream Connect (API, serveurs MCP) n'est pas concerné.

## Exemples et cas d'usage
- Mission courte : inventaire, export, reconstruction, double fonctionnement, bascule.
- Pièges : URL de webhook à changer partout, fuseau horaire à fixer, événements perdus à la bascule, actions à rendre idempotentes, code avec paquets à redécouper sur n8n Cloud.

## Pour un cours
Bon exercice de migration : partir d'un JSON exporté et lister ce qui manque pour le refaire tourner.

## Liens
- [[n8n]]
- [[make]]

## Historique
- 2026-12-26 : correspondances tirées de 103 workflows publics ([Forum n8n](https://community.n8n.io/t/moving-off-pipedream-workflows-before-31-march-2027-what-maps-to-what-in-n8n/320920?tl=fr)) ; dates ([Truto](https://truto.one/blog/pipedream-workflows-shutdown-dates/), [Make](https://www.make.com/blog/pipedream-alternative-migrate-to-make))
