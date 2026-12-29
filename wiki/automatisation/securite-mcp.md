---
type: notion
domaine: automatisation
statut: à explorer
tags: [mcp, sécurité, audit]
maj: 2026-12-29
---
# Sécurité MCP

## En bref
MCP relie un agent à des applications. Chaque serveur branché ajoute des droits et du texte que le modèle peut prendre pour des ordres.

## Ce qu'il faut retenir
- Injection de prompt : séparer l'agent qui lit l'externe de celui qui voit les données privées ; validation humaine des écritures.
- Outil piégé ou modifié après coup : lire les descriptions complètes, réapprouver à chaque changement.
- Droits trop larges : commencer en lecture seule.
- Clés en clair : préférer OAuth, sinon un gestionnaire de secrets.
- Serveur non vérifié : prendre celui de l'éditeur, isoler les serveurs locaux.
- Skills livrées par un serveur MCP : du texte qui oriente le modèle, mis à jour à distance. Actives par défaut en Pro, Max et Ultra ; en Team et Enterprise le 21/01/2027. Ne brancher que des serveurs de confiance.
- Pas de journal : un compte par personne, journaux centralisés et relus.

## Exemples et cas d'usage
- Audit client : une question par risque, avant de connecter un agent.

## Pour un cours
Donner un ticket de support contenant une consigne cachée et demander quel contrôle l'arrête.

## Liens
- [[gouvernance-agents]]
- [[zapier]]
- [[bac-a-sable-agents]]

## Historique
- 2026-12-29 : skills fournies par les serveurs MCP, en disponibilité générale depuis le 18/12 ([Claude](https://claude.com/changelog/skills-from-mcp-servers-are-generally-available), [The New Stack](https://thenewstack.io/mcp-skills-tasks-claude/))
- 2026-12-24 : les six risques selon Zapier, article en partie promotionnel ([Zapier Blog](https://zapier.com/blog/mcp-security))
