---
type: outil
domaine: dev
statut: à explorer
tags: [recherche, rag, self-hosting]
site: https://luxir.org
maj: 2026-12-21
---
# Luxir

## En bref
Moteur de recherche open source (Apache 2.0) qui combine plein texte, vectoriel, facettes et analytique, par l'auteur original d'Apache Solr.

## Pourquoi ça m'intéresse
Recherche hybride = cœur d'un retriever RAG ; à comparer à pgvector, self-hostable.

## Points clés
- BM25, flou, vectoriel filtré, fusion des rangs lexical + vectoriel, facettes exactes, géo.
- API HTTP/JSON (port 9400) et gRPC, import NDJSON.

## Comment l'essayer
Télécharger le binaire, `./luxir`, puis indexer un NDJSON.

## Limites
Pré-1.0, mono-nœud, ni authentification ni TLS.

## Liens
- [[hindsight]]

## Historique
- 2026-12-21 : présenté sur Hacker News ([luxir.org](https://luxir.org/))
