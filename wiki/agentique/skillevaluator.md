---
type: outil
domaine: agentique
statut: à explorer
tags: [évaluation, skills]
site: https://github.com/NVIDIA/SkillEvaluator
maj: 2027-01-02
---
# SkillEvaluator

## En bref
Outil open source de NVIDIA (Apache 2.0) qui teste une skill d'agent : qualité, sécurité, puis effet réel. Comme un test A/B : même tâche, avec et sans la skill.

## Pourquoi ça m'intéresse
Vérifier mes propres skills de cours, et montrer une évaluation avec et sans à des étudiants.

## Points clés
- Niveau 1 : contrôles statiques, sans clé API. Niveau 2 : doublons entre skills. Niveau 3 : agent lancé avec et sans la skill, dans Docker.
- Chiffres de NVIDIA (août 2026, plus de 300 skills) : +41 points d'exactitude en moyenne ; tokens de −77 % à +120 % sur deux exemples.
- Depuis la 0.9 (nov. 2026) : plafond de tokens ou de coût, comparaison de deux versions d'une skill.

## Comment l'essayer
- `pip install skillevaluator` (Python 3.12 à 3.14), puis `skillevaluator quality-check ./ma-skill`.

## Limites
- Expérimental, sans support. 85 % des skills de NVIDIA testées une seule fois.
- Le niveau 3 consomme des tokens ; relire les cas de test générés.

## Liens
- [[evaluation-des-agents]]
- [[cout-des-agents]]

## Historique
- 2027-01-02 : première mention ([GitHub](https://github.com/NVIDIA/SkillEvaluator), [NVIDIA](https://developer.nvidia.com/blog/evaluating-ai-agent-skill-performance-with-nvidia-skillevaluator/), [version 0.9](https://ai-tldr.dev/releases/nvidia-skillevaluator-0-9-0/index.md))
