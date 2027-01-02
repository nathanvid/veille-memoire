---
type: notion
domaine: agentique
statut: à explorer
tags: [code, agents]
maj: 2027-01-02
---
# Agents de code

## En bref
Agents qui lisent, modifient et livrent du code (Claude Code, Codex, OpenCode…), de plus en plus orchestrés en parallèle.

## Ce qu'il faut retenir
- Boucle d'agent Codex gérée par AWS (préversion) : modèle et sessions chez Bedrock, commandes dans un environnement à soi, accès par rôles IAM. Pas de frais propres pendant la préversion. Sessions jamais supprimées automatiquement ; certaines régions seulement.
- Appel d'outil interrompu : l'action a pu aboutir. Enregistrer l'appel avant de le lancer, le garder à la reprise et afficher « résultat inconnu, vérifie avant de relancer ». Actions répétées : 11 sur 314 au lieu de 203 sur 315. Pour un service distant, ajouter une clé d'idempotence et une requête de statut.
- Le frein devient le temps de vérification : tests rapides, build simple et scripts entretenus, pour que le projet reste modifiable sans agent.
- La tendance : plusieurs agents en parallèle, chacun isolé dans un worktree.
- Le pilotage passe aussi par le chat d'équipe (Slack).

## Exemples et cas d'usage
- [[orca]] pour orchestrer, [[context-mode]] pour économiser le contexte.
- JetBrains Kite : mentionné dans Slack, il ouvre une PR GitHub et traite la revue.
- OpenCode 2.6 : socle Rust (Rune) à la place d'Electron, espace d'automatisations.

- Agents préconstruits d'OpenAI (`openai-code-review-v1`, `openai-security-v1`, `openai-ci-v1`) : lecture seule sur GitHub, rapport Markdown, prix non indiqué dans les guides. Remplacer `tools` supprime les outils GitHub fournis.

## Pour un cours
Montrer un agent dans un worktree, puis la revue humaine de sa PR.

## Liens
- [[orca]]
- [[context-mode]]

## Historique
- 2027-01-02 : Bedrock Managed Agents for OpenAI en préversion depuis le 28/12 ([AWS](https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-managed-agents-for-openai-preview/))
- 2026-12-31 : étude HarnessCheck, 144 situations sur 226 mal rapportées par 15 outils ([arXiv](https://arxiv.org/abs/2612.46686), [Latent Space](https://latent.space/p/ainews-alibaba-ships-the-3-image-model-and-the-1-tts-model-qwen-image-3-5-and-qwen-audio-4-but-no-lo/))
- 2026-12-28 : Armin Ronacher : le goulot est la vérification, plus l'écriture ([billet](https://lucumr.pocoo.org/2026/12/27/endings-and-beginnings/))
- 2026-12-26 : micro1 rachète OpenHands ; plateforme ouverte maintenue, tokens gratuits contre partage de données, en option ([OpenHands](https://openhands.dev/blog/openhands-joins-micro1))
- 2026-12-25 : OpenAI publie trois agents préconstruits dans la bêta de l'Agents API ([diagnostic CI](https://developers.openai.com/api/docs/guides/agents-api/prebuilt-agents/ci-diagnosis), [revue de code](https://developers.openai.com/api/docs/guides/agents-api/prebuilt-agents/code-review), [AlphaSignal](https://alphasignal.ai/news/openai-releases-its-internal-code-and-security-review-agents-to-developers))
- 2026-12-21 : Orca en tête de Star History ([GitHub](https://github.com/stablyai/orca))
- 2026-12-18 : JetBrains Kite ([Developpez.com](https://jetbrains.developpez.com/actu/390215/JetBrains-lance-le-programme-d-acces-anticipe-a-Kite-un-agent-IA-sur-Slack-qui-s-adapte-au-fonctionnement-de-votre-equipe-de-developpement-logiciel/)) ; OpenCode 2.6 ([changelog](https://opencode.ai/changelog/v2.6.0))
