---
type: notion
domaine: dev
statut: à explorer
tags: [sqlite, sauvegarde]
maj: 2026-12-31
---
# Sauvegarder SQLite

## En bref
En mode WAL, les dernières écritures sont dans un fichier `-wal` à part. Copier le `.db` seul, c'est photocopier un cahier en oubliant les post-it.

## Ce qu'il faut retenir
- Méthodes sûres : `.backup` (shell `sqlite3`), `VACUUM INTO`, `Connection.backup()` en Python.
- Une copie incomplète passe quand même `PRAGMA integrity_check`.
- Tester : hash et nombre de lignes par table notés à la sauvegarde, restauration dans un dossier temporaire, comparaison.
- Avant une vraie restauration : arrêter l'application, écarter les anciens `-wal` et `-shm`.
- Garder plusieurs générations, dont une hors du serveur.

## Exemples et cas d'usage
- Outils auto-hébergés qui stockent leurs données dans SQLite.

## Pour un cours
TP Python : écrire en mode WAL, copier avec `cp`, compter les lignes manquantes, puis refaire avec `Connection.backup()`.

## Liens
- [[fadacore]]

## Historique
- 2026-12-31 : pourquoi `cp` ne suffit pas ([dev.to](https://dev.to/yerrylabs/why-cp-is-not-a-sqlite-backup-and-how-to-prove-your-backups-restore-1iao))
