---
type: outil
domaine: agentique
statut: à explorer
tags: [mémoire, rag, pgvector]
site: https://github.com/hindsightai/hindsight
maj: 2026-12-21
---
# Hindsight

## En bref
Système de mémoire open source pour agents IA (MIT) : il stocke des souvenirs, les consolide en « croyances » et les retrouve par recherche hybride.

## Pourquoi ça m'intéresse
Du RAG appliqué à la mémoire d'agent, sur PostgreSQL + pgvector : compatible avec ma stack Supabase et utile pour monter en compétence RAG.

## Points clés
- Banques isolées (par utilisateur, agent, projet) ; opérations retain, recall, reflect.
- Recall : vectoriel + BM25 + graphe + temporel en parallèle, puis fusion et reranking.
- Plus de 60 intégrations annoncées (Claude Code, LangGraph, n8n, Zapier…), point d'accès MCP par banque.

## Comment l'essayer
Docker `images.hindsight.ai/hindsight:latest` avec une clé API LLM (API :8888, interface :9999), ou `pip install hindsight-api`.

## Limites
Scores LongMemEval en partie auto-déclarés.

## Liens
- [[context-mode]]
- [[cout-des-agents]]
- [[luxir]]

## Historique
- 2026-12-21 : +4 092 étoiles GitHub sur la semaine du 12 au 18/12 ([GitHub](https://github.com/hindsightai/hindsight), [Star History](https://www.star-history.com/))
