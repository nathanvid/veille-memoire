---
type: notion
domaine: automatisation
statut: à explorer
tags: [n8n, migration, self-hosting]
maj: 2026-12-29
---
# Migration vers n8n 3

## En bref
n8n 3 est stable depuis le 01/12/2026 (3.4.1). Passage à sens unique : revenir en arrière demande une sauvegarde complète.

## Ce qu'il faut retenir
- Support : 1.x jusqu'au 31/01/2027 (repoussé d'un mois) ; 2.x en maintenance jusqu'au 01/12/2027 au moins. Pas de chemin direct de la 1.x à la 3.x.
- Étapes : dernière 2.x, Settings > Migration Report, corrections, sauvegarde (base et clé de chiffrement), test sur copie, production.
- Tags Docker `latest` et `stable` = v3 : fixer une version 2.x tant que le rapport n'est pas propre.
- Installation npm / npx abandonnée : Docker obligatoire.
- Nœuds supprimés : AI Agent v1, Function, Cron, Interval, Read PDF, plusieurs nœuds LangChain (dont anciens vector stores Supabase et Pinecone). AI Transform ne s'exécute plus.
- Slack Trigger : clé de signature obligatoire.
- Nœuds Code : 60 s au lieu de 300 (`N8N_RUNNERS_TASK_TIMEOUT`).
- Paquets communautaires non vérifiés : plus chargés par défaut.
- `~/.n8n/binaryData` devient `~/.n8n/storage` : adapter les volumes.

## Exemples et cas d'usage
- Mission client : audit, sauvegarde, test sur copie, bascule. Dépublier les workflows de la copie (`n8n unpublish:workflow --all`), sinon les envois partent en double.

## Pour un cours
Faire écrire le plan de retour arrière avant la mise à jour.

## Liens
- [[n8n]]
- [[migration-pipedream]]

## Historique
- 2026-12-29 : première mention ([annonce n8n](https://blog.n8n.io/n8n-v3-is-here/), [changements incompatibles](https://docs.n8n.io/changelog/v30-breaking-changes), [forum](https://community.n8n.io/t/n8n-1-x-support-ends-december-31-what-i-check-before-upgrading-to-2-x-or-3-x/331577))
