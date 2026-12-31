---
domaine: dev
maj: 2026-12-27
---
# Dev & self-hosting

## État du domaine
_Réécrit chaque dimanche par la tâche de veille._

- L'outillage se construit autour des agents : orchestration en parallèle ([[orca]]) et isolement ([[bac-a-sable-agents]]).
- Isoler un agent : Firecracker si le serveur a KVM, gVisor sinon. Les deux ont eu des évasions en 2026.
- [[supabase]] range ses extensions hors du schéma public : un changement cassant à vérifier dans ses migrations.
- Les outils de base gagnent en vitesse : [[git]] 2.98 sur les gros dépôts, [[bun]] 1.5 avec les exécutables natifs.
- [[typescript]] 7.1 ouvre le compilateur à d'autres formats de fichiers.
- À suivre pour la recherche et le RAG : [[luxir]], qui réunit plein texte et vectoriel.
- Applications locales sur SQLite : [[fadacore]].

**Pages clés** : [[bac-a-sable-agents]], [[orca]], [[supabase]], [[git]]

## Tendances de la semaine (21 au 27/12)
- Git 2.98 et Bun 1.5.
- Déplacement de l'extension `http` de Supabase.
- Comparatif Firecracker et gVisor pour les agents.

## Pages
- [[bac-a-sable-agents]]
- [[bun]]
- [[fadacore]]
- [[git]]
- [[luxir]]
- [[orca]]
- [[supabase]]
- [[typescript]]
- [[mineru]]
- [[traefik]]
- [[openssh]]
- [[osv-scanner]]
- [[sauvegarde-sqlite]]
