---
type: notion
domaine: agentique
statut: à explorer
tags: [mcp, découverte, données ouvertes]
maj: 2027-01-01
---
# Découverte de ressources par les agents (ARD, Banyan)

## En bref
ARD 1.0 est un protocole qui laisse un agent chercher un serveur MCP, une skill ou un jeu de données au moment où il en a besoin. Comme un annuaire, au lieu d'un carnet d'adresses appris par cœur.

## Ce qu'il faut retenir
- Chaque ressource a une fiche dans un `ai-catalog.json` ; un registre répond à `POST /search` et peut interroger d'autres registres.
- Banyan indexe plus de 125 000 variables publiques (Eurostat, Banque mondiale, SEC, US Census). Il donne la fiche, l'agent interroge la source.
- Gains annoncés par les auteurs : 65 % de temps, 56 % de tokens, 50 % de coût en moins, sur 18 questions seulement.
- Données surtout américaines et économiques.

## Exemples et cas d'usage
- Serveur MCP sans clé : `https://huggingface-banyan-search.hf.space/mcp` ; en ligne de commande : `hf discover`.
- Catalogue privé : générer des fiches pour ses propres données, avec gestion des droits à prévoir.

## Pour un cours
Même question chiffrée, avec et sans Banyan : comparer les appels, les tokens et la source citée.

## Liens
- [[mcp-ou-cli]]
- [[securite-mcp]]
- [[cout-des-agents]]

## Historique
- 2027-01-01 : ARD 1.0 et Banyan sur Hugging Face, billet du 30/12 ([Hugging Face](https://huggingface.co/blog/agentic-resource-discovery))
