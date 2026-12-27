---
type: outil
domaine: automatisation
statut: à explorer
tags: [workflows, agents]
site: https://n8n.io
maj: 2026-12-26
---
# n8n

## En bref
Outil d'automatisation de workflows, auto-hébergeable, avec des agents IA intégrés.

## Pourquoi ça m'intéresse
Mon outil du quotidien : je suis ses nouveautés, pas les bases.

## Points clés
- « Test now » sur les planifications d'agents, « Review / Fix with Assistant », import de skills en ZIP (3.7).
- n8n Assistant : créer et corriger des workflows par conversation (plans Business et Enterprise self-hosted, depuis 3.6).
- Agents n8n disponibles dans Microsoft Teams (3.6).
- Restriction des nœuds et credentials par équipe (3.4.1).

## Comment l'essayer


## Limites
- Instance partagée : limiter qui peut créer des identifiants et lancer des workflows (CVE-2026-159204).
- Assistant réservé aux plans payants en self-hosted.

## Liens
- [[nod]]
- [[automationbench]]
- [[make]]
- [[hindsight]]
- [[migration-pipedream]]

## Historique
- 2026-12-26 : CVE-2026-159204, fuite de secrets par quatre nœuds IA ; corrigée en 2.50.19, 3.7.5 et 3.8.1 ([CVEFeed](https://cvefeed.io/vuln/detail/CVE-2026-159204), [LabMemo](https://labmemo.com/n8n-ai-node-header-leak-cve-2026-12/))
- 2026-12-22 : n8n 3.7 du 15/12, en bêta (3.7.4) ; stable 3.6.8 ([notes de version](https://docs.n8n.io/changelog/release-notes.md))
- 2026-12-21 : n8n 3.6 du 08/12, Assistant en self-hosted et agents dans Teams ([release notes](https://docs.n8n.io/release-notes/))
