---
type: outil
domaine: dev
statut: à explorer
tags: [rag, pdf, extraction]
site: https://github.com/opendatalab/MinerU
maj: 2026-12-28
---
# MinerU

## En bref
Convertit PDF, images et documents Office en Markdown, en local. C'est l'étape d'extraction, avant le découpage et les embeddings d'un RAG.

## Pourquoi ça m'intéresse
La qualité d'un RAG client dépend d'abord du texte extrait, surtout avec des tableaux et des scans.

## Points clés
- Quatre niveaux : `flash`, `basic`, `standard`, `advanced`. `basic` avec ONNX : CPU et 2 Go de RAM (page lue en 4.1).
- Série 4.5 : redresse scans et photos, traite mieux les pages très hautes ou très larges.
- Python 3.11 à 3.14 : `uv pip install -U "mineru>=4.0,<5"`.

## Comment l'essayer
_Rempli quand la page est « à creuser »._

## Limites
- `mineru parse` : 10 premières pages d'un PDF par défaut (doc 4.1, à vérifier).
- Depuis la 4.x, `/v1/tasks` remplace les anciennes API.
- Licence Apache 2.0 avec conditions : licence à demander au-delà de 20 M$ de chiffre d'affaires mensuel ou 100 M d'utilisateurs ; citer MinerU dans un service en ligne.

## Liens
- [[luxir]]

## Historique
- 2026-12-28 : version 4.5.6 du 26/12 ([PyPI](https://pypi.org/project/mineru/), [licence](https://github.com/opendatalab/MinerU/blob/master/LICENSE.md))
