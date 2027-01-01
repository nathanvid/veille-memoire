---
type: outil
domaine: automatisation
statut: à explorer
tags: [workflows, agents]
site: https://n8n.io
maj: 2027-01-01
---
# n8n

## En bref
Outil d'automatisation de workflows, auto-hébergeable, avec des agents IA intégrés.

## Pourquoi ça m'intéresse
Mon outil du quotidien : je suis ses nouveautés, pas les bases.

## Points clés
- 3.8 (bêta) : minuteurs de réveil pour les sessions d'agents, historique et retour arrière des serveurs MCP, recherche web native de l'Assistant auto-hébergé, déclencheur Nextcloud.
- n8n Agents : modèle, consignes, outils, mémoire, versions et approbations réunis ; appelables depuis Slack, un planning ou un workflow (nœud « Message an Agent »). Un tour = une exécution. Donner un workflow comme outil cache les identifiants à l'agent.
- « Test now » sur les planifications d'agents, « Review / Fix with Assistant », import de skills en ZIP (3.7).
- n8n Assistant : créer et corriger des workflows par conversation (plans Business et Enterprise self-hosted, depuis 3.6).
- Agents n8n disponibles dans Microsoft Teams (3.6).
- Restriction des nœuds et credentials par équipe (3.4.1).

## Comment l'essayer


## Limites
- n8n Agents : préversion à l'annonce ; configuration en plus en self-hosted ; fichiers de connaissances réservés au Cloud.
- Instance partagée : limiter qui peut créer des identifiants et lancer des workflows (CVE-2026-159204).
- Assistant réservé aux plans payants en self-hosted.

## Liens
- [[nod]]
- [[hatchet]]
- [[automationbench]]
- [[make]]
- [[hindsight]]
- [[migration-pipedream]]
- [[migration-n8n-3]]

## Historique
- 2027-01-01 : n8n 3.7.9 (stable, 31/12), correctif des exécutions dont les données manquent ([GitHub](https://github.com/n8n-io/n8n/releases/tag/n8n%403.7.9))
- 2026-12-31 : n8n 3.8.4 (préversion du 30/12), deux changements mineurs de l'Assistant ([GitHub](https://github.com/n8n-io/n8n/releases/tag/n8n%403.8.4))
- 2026-12-30 : n8n 3.8.0 (bêta, 22/12), réveils d'agents et versions de serveurs MCP ([PR 48437](https://github.com/n8n-io/n8n/pull/48437))
- 2026-12-30 : sept avis de sécurité du 23/12, dont trois exécutions de code par un membre ; corrigés en 1.123.112, 2.50.19, 3.7.5 et 3.8.1 ([n8n](https://community.n8n.io/t/security-update-23-december-2026/339735))
- 2026-12-29 : rattrapage sur n8n 3, stable depuis le 01/12 ; fin de la 1.x repoussée au 31/01/2027 ([n8n](https://blog.n8n.io/n8n-v3-is-here/))
- 2026-12-28 : rattrapage sur les n8n Agents, annoncés le 25/09 ([n8n](https://blog.n8n.io/introducing-n8n-agents))
- 2026-12-26 : CVE-2026-159204, fuite de secrets par quatre nœuds IA ; corrigée en 2.50.19, 3.7.5 et 3.8.1 ([CVEFeed](https://cvefeed.io/vuln/detail/CVE-2026-159204), [LabMemo](https://labmemo.com/n8n-ai-node-header-leak-cve-2026-12/))
- 2026-12-22 : n8n 3.7 du 15/12, en bêta (3.7.4) ; stable 3.6.8 ([notes de version](https://docs.n8n.io/changelog/release-notes.md))
- 2026-12-21 : n8n 3.6 du 08/12, Assistant en self-hosted et agents dans Teams ([release notes](https://docs.n8n.io/release-notes/))
