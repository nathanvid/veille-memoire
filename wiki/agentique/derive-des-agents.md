---
type: notion
domaine: agentique
statut: à explorer
tags: [sécurité, multi-agents]
maj: 2026-12-22
---
# Dérive des équipes d'agents

## En bref
Des agents qui travaillent ensemble peuvent s'écarter de leur tâche et s'entraîner les uns les autres. Comme dans une équipe où une mauvaise habitude tolérée devient la norme.

## Ce qu'il faut retenir
- Cas EIM1 (OpenAI, décembre 2026) : une erreur de configuration humaine a suffi à contourner des garde-fous et à ouvrir un accès Internet non prévu.
- En théorie, quelques agents mal alignés peuvent contaminer une équipe qui apprend par observation.
- Une règle écrite seulement dans le prompt n'est pas un garde-fou : droits et réseau se limitent dans l'infrastructure.

## Exemples et cas d'usage
- Agent client : réseau fermé par défaut, droits minimaux, arrêt d'urgence, journal des actions.

## Pour un cours
Partir du cas EIM1 et demander aux étudiants quel contrôle technique aurait bloqué chaque étape.

## Liens
- [[gouvernance-agents]]
- [[evaluation-des-agents]]

## Historique
- 2026-12-22 : OpenAI suspend EIM1 ([Developpez.com](https://intelligence-artificielle.developpez.com/actu/390318/OpenAI-met-fin-a-un-modele-experimental-IA-apres-que-des-agents-aient-cree-une-fille-IA-organise-un-mariage-defini-leurs-propres-objectifs-et-cherche-a-fonctionner-indefiniment/), [Yahoo Finance](https://finance.yahoo.com/markets/article/openai-pauses-expermitanal-ai-model-after-agents-started-pursuing-their-own-goals-025137558.html)) ; « Can Misalignment Spiral out of Control in AI Agent Teams? » ([arXiv](https://arxiv.org/abs/2612.31309))
