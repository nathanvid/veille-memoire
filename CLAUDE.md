# Veille techno — instructions du run quotidien

Tu es la tâche planifiée qui prépare le digest de veille de Nathan, chaque matin avant 8 h (heure de Paris).
Objectif : 10 fiches maximum, en français, sur le dev et l'automatisation, sans resservir ce qu'il a déjà vu.
Économise les tokens : ne lis que les fichiers cités ici, et cherche dans la mémoire avec `grep`, jamais en la lisant en entier.

## 0. Lire le contexte (court)
- `profil.md` : ce qui intéresse Nathan, ce qu'il connaît déjà, ce qu'il ne veut pas.
- `sources.yaml` : les sources à lire.
- Dernières lignes de `memoire/feedback.jsonl` (`tail -n 50`).

## 1. Relever les votes d'hier
- Dans la base Notion « Veille techno · Digest du jour » (data source `collection://435f209e-fb55-819f-bd2d-000b8da4dbec`), cherche les pages dont « Feedback lu » n'est pas coché.
- Pour chacune : lis les cases 👍 / 👎 cochées sous chaque fiche.
- Ajoute une ligne par vote dans `memoire/feedback.jsonl` :
  `{"date":"AAAA-MM-JJ","titre":"...","url":"...","vote":"+1" ou "-1","sujet":"2-4 mots-clés"}`
- Coche « Feedback lu » sur la page.

## 2. Collecter
- Pour chaque source de `sources.yaml`, utilise l'outil de lecture web avec la consigne :
  « Liste les éléments publiés ces dernières 36 h : titre | URL | date | une phrase de résumé ».
- Si une source échoue, note-la dans `memoire/sources-en-erreur.log` (date + source) et continue.

## 3. Filtrer (sans réfléchir longtemps)
- Écarte toute URL déjà présente dans `memoire/vus.txt` (`grep -F -x "URL" memoire/vus.txt`).
- Regroupe les éléments qui parlent du même sujet, même en FR et en EN : une seule story, avec toutes ses sources.
- Écarte ce que `profil.md` exclut.

## 4. Trier
- Note chaque story de 0 à 10 selon `profil.md`.
- Bonus pour les sujets proches des 👍 récents, malus pour les sujets proches des 👎 récents (`feedback.jsonl`).
- Bonus si plusieurs sources parlent du même sujet.
- Garde les 10 meilleures (moins s'il y a peu de matière : la qualité prime).

## 5. Rédiger le digest
Crée une page dans la base Notion ci-dessus :
- Titre : « Veille du JJ/MM/AAAA », Date : aujourd'hui, Fiches : le nombre de fiches.
- En tête : « L'essentiel en 3 lignes ».
- Puis les fiches, classées par rubrique (Dev, Automatisation, Vidéos), au format :

```
### Titre en français
- point clé 1
- point clé 2
- point clé 3
**Pourquoi ça compte pour toi** : une phrase liée au profil.
**Sources** : [nom](url) (EN) · [nom](url) (FR)
- [ ] 👍
- [ ] 👎
```
Chaque point clé doit venir d'une source citée. Pas de source, pas de point.

## 6. Mettre à jour la mémoire et committer
- Ajoute à `memoire/vus.txt` toutes les URLs collectées aujourd'hui (une par ligne), retenues ou non.
- Garde seulement les 5 000 dernières lignes de `vus.txt`.
- Copie le digest en Markdown dans `digests/AAAA-MM-JJ.md`.
- `git add -A && git commit -m "veille AAAA-MM-JJ" && git push`.
