---
type: outil
domaine: dev
statut: à explorer
tags: [postgres, backend]
site: https://supabase.com
maj: 2026-12-24
---
# Supabase

## En bref
Backend hébergé ou auto-hébergé autour de PostgreSQL : base, authentification, API, fonctions.

## Pourquoi ça m'intéresse
Dans ma stack : je suis les nouveautés et les changements cassants.

## Points clés
- Depuis le 22/12/2026, l'extension `http` s'installe dans `extensions` et non plus dans `public`, où `anon` pouvait lancer des requêtes HTTP.

## Comment l'essayer
Voir le schéma actuel : `select extname, extnamespace::regnamespace from pg_extension where extname = 'http';`

## Limites
Le sort des installations déjà présentes dans `public` n'est pas précisé.

## Liens
- [[supply-chain-ci]]

## Historique
- 2026-12-24 : extension `http` déplacée, changement cassant ([Supabase](https://supabase.com/changelog/http-extension-install-extensions-schema))
