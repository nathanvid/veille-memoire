# Transcriptions YouTube depuis le Mac

YouTube bloque les transcriptions demandées depuis le cloud. Ce petit job tourne donc sur ton Mac :
toutes les heures quand il est allumé, il lit le flux des chaînes de `chaines.txt`, récupère la
transcription des nouvelles vidéos (7 derniers jours) et la pousse dans `memoire/videos/`.
Le run du matin les lit comme une source de plus. Mac éteint plusieurs jours : il rattrape au réveil, dans la limite de 7 jours.

## Installation (une fois, dans le Terminal)
```sh
cd ~/veille-memoire/outils/youtube
python3 -m venv .venv && ./.venv/bin/pip install youtube-transcript-api
sed "s#CHEMIN_DU_DEPOT#$HOME/veille-memoire#" fr.veille.youtube.plist > ~/Library/LaunchAgents/fr.veille.youtube.plist
launchctl load ~/Library/LaunchAgents/fr.veille.youtube.plist
```
Vérifier : `tail /tmp/veille-youtube.log`. Arrêter : `launchctl unload ~/Library/LaunchAgents/fr.veille.youtube.plist`.
