# Transcriptions YouTube depuis le Mac

YouTube bloque les transcriptions demandées depuis le cloud. Ce petit job tourne donc sur ton Mac :
toutes les heures quand il est allumé, il lit le flux des chaînes de `chaines.txt`, récupère la
transcription des nouvelles vidéos (7 derniers jours) et la pousse dans `memoire/videos/`.
Le run du matin les lit comme une source de plus. Mac éteint plusieurs jours : il rattrape au réveil, dans la limite de 7 jours.

## Installation (une fois, dans le Terminal)
```sh
cd ~/veille-memoire/outils/youtube
python3 -m venv .venv && ./.venv/bin/pip install youtube-transcript-api yt-dlp
sed "s#CHEMIN_DU_DEPOT#$HOME/veille-memoire#" fr.veille.youtube.plist > ~/Library/LaunchAgents/fr.veille.youtube.plist
launchctl load ~/Library/LaunchAgents/fr.veille.youtube.plist
```
Vérifier : `tail /tmp/veille-youtube.log`. Arrêter : `launchctl unload ~/Library/LaunchAgents/fr.veille.youtube.plist`.

## Ingérer une chaîne, une playlist ou une vidéo (à la demande)
```sh
cd ~/veille-memoire/outils/youtube
./.venv/bin/python ingerer.py "https://www.youtube.com/@NomDeLaChaine" --max 30
```
Le lot part dans `memoire/ingestion/<nom>/`. Chaque matin, Claude distille 3 vidéos en **propositions**
(pages du wiki à créer ou enrichir) dans une page Notion « Ingestion ». Rien n'est écrit dans le wiki
avant que tu coches ✅ Appliquer. Pour tout traiter d'un coup, demande-le dans le projet Claude.
