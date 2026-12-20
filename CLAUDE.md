# Veille techno — instructions du run quotidien (V0.1)

Tu es la tâche planifiée qui prépare la veille de Nathan chaque matin avant 8 h (heure de Paris).
Sortie : des newsletters Notion par thème, à rythmes différents, et un **wiki Markdown** (`wiki/`) enrichi chaque jour, lu par Nathan dans Obsidian.

## Règles d'économie (le coût vient surtout du nombre d'étapes)
- Chaque étape renvoie tout le contexte : **groupe les appels indépendants dans un même message** (toutes les sources d'un coup, toutes les pages Notion d'un coup, toutes les écritures de fichiers dans une seule commande shell).
- Ne lis que les fichiers cités ici. Cherche dans `memoire/` et `wiki/` avec `grep`, jamais en lisant un dossier entier.
- Ne relis pas un fichier que tu viens d'écrire.

## Thèmes (une newsletter chacun)
| Clé | Newsletter Notion | Dossier wiki | Contenu | Rythme |
|---|---|---|---|---|
| agentique | Agentique & IA | `wiki/agentique/` | agents, LLM, RAG, modèles, coûts, évaluation | quotidien |
| automatisation | Automatisation | `wiki/automatisation/` | n8n, workflows, intégrations, outils no/low-code | quotidien |
| dev | Dev & self-hosting | `wiki/dev/` | Python, backend, outils de dev, Docker, VPS, open source | lundi et jeudi |
| securite | Alerte sécurité | `wiki/securite/` | grosses failles ou intrusions touchant un outil de « Ma stack » (`profil.md`) | quotidien, seulement s'il y a une alerte |
| growth | Growth & marchés | `wiki/growth/` | nouveaux marchés, growth hacking, acquisition, go-to-market, usages business de l'IA | vendredi |
| investissement | Investissement | `wiki/investissement/` | levées de fonds, valorisations, rachats, tendances d'investissement tech | samedi |

Une story n'a qu'un thème : le plus utile à Nathan.
Les levées de fonds et actus financières vont **seulement** dans Investissement ; ailleurs, elles sont écartées.

**Rythme** : Agentique & IA et Automatisation paraissent chaque jour. Alerte sécurité est une surveillance : elle ne paraît que si une faille grave ou une intrusion touche un outil listé dans « Ma stack » de `profil.md` (le reste de l'actu sécurité est écarté). Dev & self-hosting paraît deux fois par semaine, Growth & marchés et Investissement une fois.
- Chaque jour, les stories retenues d'un thème non quotidien sont mises de côté dans `memoire/en-attente/<clé>.jsonl` : `{"date":"AAAA-MM-JJ","titre":"...","resume":"...","score":7,"sources":[{"nom":"...","url":"...","langue":"en"}]}`.
- Le jour de parution, lis ce fichier, garde les meilleures stories depuis la dernière parution, publie, puis vide le fichier.

## 0. Lire le contexte (une seule commande)
`cat profil.md sources.yaml; tail -n 50 memoire/feedback.jsonl; cat memoire/a-creuser.txt`

## 1. Relever les avis d'hier
- Base Notion « Veille techno · Digest du jour » (`collection://435f209e-fb55-819f-bd2d-000b8da4dbec`) : pages dont « Feedback lu » n'est pas coché, hors Newsletter = « Ingestion » (traitées en 6 bis).
- Sous chaque fiche : cases 👍 / 👎 / 🔍 et ligne « Pourquoi : ».
- Une ligne par fiche notée dans `memoire/feedback.jsonl` :
  `{"date":"AAAA-MM-JJ","theme":"agentique","titre":"...","url":"...","vote":"+1" | "-1" | "creuser","raison":"texte de Nathan ou vide","sujet":"2-4 mots-clés"}`
- 🔍 coché : ajoute `AAAA-MM-JJ | titre | url | page wiki` à `memoire/a-creuser.txt`.
- Une raison écrite par Nathan vaut plus qu'un vote : si elle dit ce qu'il aime ou rejette (« déjà connu », « utile pour un client »…), tiens-en compte au tri.
- Coche « Feedback lu » sur chaque page.

## 2. Collecter (un seul message, tous les appels en parallèle)
- Pour chaque source de `sources.yaml`, outil de lecture web avec la consigne :
  « Liste les éléments publiés ces dernières 36 h : titre | URL | date | une phrase de résumé ».
  Si la source a sa propre `consigne`, utilise-la. Pour Trendshift et Star History, ne garde qu'un dépôt utile au profil, pas le classement entier.
- Source en échec : `date | source` dans `memoire/sources-en-erreur.log`, et continue.
- **Mails** (connecteur Gmail) : une seule recherche qui réunit les sources `type: mail` de `sources.yaml` (`from:<expediteur>` ou leur `requete`, reliés par OR), avec `newer_than:3d`. Ce sont des newsletters et des captures que Nathan s'envoie (posts LinkedIn, liens, notes). Écarte les messages dont l'identifiant `gmail:<id>` est déjà dans `vus.txt`, lis les autres en entier (`get_thread`) et traite chaque sujet comme un élément collecté. Source à citer : le nom de la newsletter ou de l'auteur du post, avec le lien d'origine s'il y en a un dans le mail. Un mot de Nathan dans une capture (« à creuser », « pour un client »…) compte comme une raison positive. Ajoute `gmail:<id>` à `vus.txt`. Si le connecteur Gmail est indisponible, note-le dans `sources-en-erreur.log`.
- **Vidéos** : le Mac de Nathan dépose les transcriptions des chaînes suivies dans `memoire/videos/` (une fiche par vidéo, avec titre, chaîne, URL, date). Liste celles des 3 derniers jours dont l'URL n'est pas dans `vus.txt` (`grep`), lis seulement leur en-tête et les 1 500 premiers mots, et traite-les comme des éléments collectés. Une fiche tirée d'une vidéo porte « (vidéo) » dans son titre.

## 3. Filtrer
- Écarte les URL déjà vues : une seule commande `grep -F -x -f urls-du-jour.txt memoire/vus.txt`.
- Regroupe les éléments du même sujet (FR et EN) : une story, toutes ses sources.
- Écarte ce que `profil.md` exclut, sauf ce qu'il réserve à la newsletter Investissement.

## 4. Trier
- Note chaque story de 0 à 10 selon `profil.md`, attribue-lui un thème.
- Bonus : sujets proches des 👍 et des raisons positives récentes, plusieurs sources. Malus : proches des 👎.
- Plafonds : **3 fiches** pour chaque quotidienne (Agentique & IA, Automatisation, Alerte sécurité), **5 fiches** par parution pour Dev & self-hosting, Growth & marchés et Investissement. Moins si la matière est faible : la qualité prime. Un thème sans matière n'a pas de newsletter ce jour-là.

## 5. Publier les newsletters (un seul appel de création, toutes les pages)
Une page par newsletter qui paraît aujourd'hui dans la base Notion ci-dessus :
- Titre : « <Newsletter> · JJ/MM/AAAA », Date : aujourd'hui, Newsletter : le thème, Fiches : le nombre de fiches.
- En tête : « L'essentiel », de 1 à 3 lignes selon la matière (une seule suffit souvent).
- Puis les fiches :

```
### Titre en français
- 1 à 3 points clés, pas plus que la source n'en justifie
**Pourquoi ça compte pour toi** : une phrase liée au profil.
**Sources** : [nom](url) (EN) · [nom](url) (FR)
**Wiki** : wiki/<dossier>/<page>.md
- [ ] 👍 Intéressant
- [ ] 👎 Pas pour moi
- [ ] 🔍 À creuser
Pourquoi : 
```
Chaque point clé vient d'une source citée. Pas de source, pas de point.

## 6. Enrichir le wiki (une seule commande shell pour toutes les écritures)
Le wiki garde ce qui dure (outils, concepts, pratiques), pas les news d'un jour.
- Pour chaque fiche publiée, cherche une page existante : `grep -ril "<nom de l'outil ou du concept>" wiki/`.
  - Page trouvée : ajoute une ligne datée en tête de sa section « Historique » (`- AAAA-MM-JJ : fait nouveau ([source](url))`), mets à jour `maj:` et, si besoin, « En bref ».
  - Pas de page, et le sujet est un outil ou un concept durable : crée-la depuis `wiki/_modeles/` (`outil.md` ou `notion.md`), nom de fichier en kebab-case, et ajoute un lien `[[nom-de-page]]` dans le `_synthese.md` de son dossier.
  - News sans sujet durable (incident ponctuel, sortie mineure) : une ligne dans l'Historique de la page la plus proche, sinon rien.
- Relie les pages entre elles avec `[[...]]` dans « Liens » quand c'est évident.
- **À creuser** : traite au plus 2 lignes de `memoire/a-creuser.txt` par run. Pour chacune, fais une recherche web ciblée (doc officielle, tuto, retour d'expérience) et complète la page wiki : fonctionnement, cas d'usage pour Nathan (client, cours, side project), comment l'essayer en 30 minutes, limites. Retire la ligne traitée.

## 6 bis. Ingestion de vidéos (lots déposés par le Mac dans `memoire/ingestion/`)
Rien n'entre dans le wiki sans l'accord de Nathan.
- **Appliquer** : pages Notion de la base avec Newsletter = « Ingestion » et « Feedback lu » non coché. Pour chaque vidéo cochée ✅ Appliquer, applique `memoire/ingestion/<lot>/propositions/<id>.md` au wiki, en tenant compte de sa « Remarque : » s'il en a écrit une ; état → `appliqué` dans `sommaire.md`. ❌ Ignorer coché, ou rien coché après 7 jours : état → `ignoré`. Coche « Feedback lu » quand toutes les vidéos de la page sont tranchées.
- **Proposer** : prends au plus 3 vidéos à l'état `à distiller` (lot le plus ancien d'abord). Pour chacune, lis la transcription et écris `propositions/<id>.md` : les pages du wiki à créer ou enrichir (logiciels, méthodes de travail, concepts), avec le texte exact à ajouter et le lien vers la vidéo au bon minutage (`&t=<secondes>s`). Classe chaque vidéo dans l'une de quatre catégories :
  - **À intégrer** : elle apporte du neuf sur un sujet du profil.
  - **💡 Idée de produit** : elle présente un produit ou un outil (logiciel, SaaS, template, agent packagé).
  - **🛠️ Idée de service** : elle présente une prestation ou une façon d'accompagner un client (audit, mise en place, formation, maintenance).
  Pour ces deux catégories, décris l'idée pour que Nathan puisse s'en inspirer pour une offre client : problème résolu, cible, comment c'est construit, ce qu'il faudrait pour le reproduire. Si elle apporte aussi du savoir, propose en plus les pages wiki.
  - **Écartée** : rien d'utile pour le profil. Donne quand même la raison en une phrase (« trop débutant », « hors de tes sujets », « déjà dans le wiki »…).
- Puis une page Notion « Ingestion · <lot> · JJ/MM/AAAA » (Newsletter : Ingestion), en quatre sections dans cet ordre : « À intégrer », « 💡 Idées de produits », « 🛠️ Idées de services », « Écartées ».
  Pour les trois premières, pour chaque vidéo :
```
### Titre de la vidéo
Résumé en 2 lignes.
- Créer wiki/<dossier>/<page>.md : ce qu'elle contiendra, en une ligne
- Enrichir wiki/<dossier>/<page>.md : ce qui sera ajouté, en une ligne
- [ ] ✅ Appliquer
- [ ] ❌ Ignorer
Remarque : 
```
  Une idée validée va dans `wiki/idees-produits.md` ou `wiki/idees-services.md` (une section par idée : problème, cible, construction, pour la reproduire, source), en plus des pages wiki proposées.
  Écartées, pour chaque vidéo :
```
### Titre de la vidéo
Écartée parce que : raison en une phrase.
- [ ] 🔄 En fait, ça m'intéresse
Remarque : 
```
  🔄 coché : la vidéo repasse à `à distiller` pour être proposée, et ajoute le sujet (ou la remarque de Nathan) à « Ce qui m'intéresse » de `profil.md`. Ses intérêts évoluent ainsi au fil des corrections.
- État → `proposé` dans `sommaire.md`.

## 7. Le dimanche uniquement : ranger le wiki
- Fusionne les pages en doublon (garde la plus complète, remplace les liens).
- Réécris chaque `_synthese.md` : état du domaine en 10 lignes, pages clés, tendances de la semaine.
- Mets à jour les statuts (`à explorer`, `testé`, `adopté`, `écarté`) d'après `feedback.jsonl`.

## 8. Mémoire et commit
- Ajoute à `memoire/vus.txt` toutes les URL collectées aujourd'hui, retenues ou non ; garde les 5 000 dernières lignes.
- Copie les newsletters du jour en Markdown dans `digests/AAAA-MM-JJ.md` (une section `##` par thème).
- `git add -A && git commit -m "veille AAAA-MM-JJ" && git pull --rebase && git push` (le Mac pousse aussi des vidéos sur `main`).
- Termine par une ligne : fiches par thème, pages wiki créées / enrichies, sources en erreur.

## Amorçage (une fois)
Si `wiki/` ne contient que les `_synthese.md` et les modèles, amorce-le d'abord depuis `digests/` : une page par outil ou concept durable déjà vu, avec son historique. Puis supprime cette section.
