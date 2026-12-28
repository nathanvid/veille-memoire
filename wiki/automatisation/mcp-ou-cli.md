---
type: notion
domaine: automatisation
statut: à explorer
tags: [mcp, cli, agents]
maj: 2026-12-28
---
# MCP ou CLI

## En bref
Deux façons de donner un outil à un agent : un serveur MCP qui expose des actions, ou une ligne de commande que l'agent tape. Comme un menu affiché en entier contre une commande passée directement.

## Ce qu'il faut retenir
- Troisième option, l'appel d'API direct : le plus léger pour une seule application. MCP se justifie dès qu'une deuxième application ou un autre fournisseur réutilise l'outil.
- MCP charge la description des outils dans le contexte avant tout travail ; la CLI presque rien.
- MCP : agent sans terminal, connexion partagée, authentification gérée par le serveur.
- CLI : tâches répétitives ou planifiées, commande exacte visible, installation locale.
- Les deux peuvent cohabiter dans une session.

## Exemples et cas d'usage
- Agent quotidien : essayer la CLI d'abord. Avec MCP, limiter la liste des outils exposés.

## Pour un cours
Faire la même tâche des deux façons et comparer les tokens consommés.

## Liens
- [[securite-mcp]]
- [[zapier]]
- [[cout-des-agents]]

## Historique
- 2026-12-28 : MCP ou appel d'API direct, exemple en Python ([Real Python](https://realpython.com/mcp-vs-api/))
- 2026-12-25 : comparaison sans chiffres, en partie promotionnelle ([Zapier Blog](https://zapier.com/blog/mcp-vs-cli))
