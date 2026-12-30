---
type: outil
domaine: agentique
statut: à explorer
tags: [évaluation, observabilité, langchain]
site: https://www.langchain.com/blog/raven-1-evaluating-agent-trajectories
maj: 2026-12-30
---
# raven-1

## En bref
Modèle de LangChain qui relit une session d'agent entière et répond à des questions fermées, en citant les passages qui justifient sa réponse.

## Pourquoi ça m'intéresse
Surveiller tous les passages d'un agent client à très bas coût, et garder un LLM plus cher pour les cas douteux.

## Points clés
- Accès : LangSmith, ou OpenRouter sous `langchain/raven-1` sans compte LangSmith.
- Prix : 0,00075 $ par requête et 0,0025 $ par million de tokens en entrée ; gratuit dans LangSmith jusqu'au 01/01/2027 00:00 UTC.
- Jusqu'à 5 millions de tokens par trajectoire.
- Annoncé à environ 90 % de la précision d'Opus 5.5 pour un coût 450 fois plus bas (test interne de LangChain).

## Comment l'essayer
_Rempli quand la page est « à creuser »._

## Limites
- Chiffres du vendeur, pas de mesure indépendante lue.
- Hébergé aux États-Unis ; rétention zéro annoncée.
- Dans LangSmith : bêta, forfait Plus ou Enterprise.

## Liens
- [[evaluation-des-agents]]
- [[openrouter]]
- [[cout-des-agents]]

## Historique
- 2026-12-30 : première mention ([LangChain](https://www.langchain.com/blog/raven-1-evaluating-agent-trajectories), [doc](https://docs.langchain.com/langsmith/online-evaluations-trajectory-model))
