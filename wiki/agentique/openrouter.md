---
type: outil
domaine: agentique
statut: adopté
tags: [api, modèles, confidentialité]
site: https://openrouter.ai
maj: 2026-12-23
---
# OpenRouter

## En bref
Une seule API pour appeler les modèles de nombreux fournisseurs.

## Pourquoi ça m'intéresse
Déjà dans ma stack ; le routage permet aussi de répondre aux exigences de confidentialité d'un client.

## Points clés
- Niveaux de rétention : Provisional, Safety Retention, Standard ZDR (déclaré par le fournisseur), Verified ZDR (vérifié).
- Verified ZDR : audit indépendant chaque trimestre, ou évaluation de sécurité de Stripe pour les grandes plateformes ; 127 modèles au lancement.
- Réglage « Verified ZDR only » dans les paramètres de confidentialité ; `"provider": {"zdr": true}` active le ZDR par requête, sans garantir le niveau Verified.

## Comment l'essayer


## Limites
- La politique ZDR ne couvre pas la recherche web ni les autres outils activés.
- Un audit est une photo à un instant donné.

## Liens
- [[cout-des-agents]]

## Historique
- 2026-12-23 : lancement de Verified ZDR ([OpenRouter](https://openrouter.ai/blog/announcements/verified-zdr/), [doc ZDR](https://openrouter.ai/docs/guides/features/zdr.md))
