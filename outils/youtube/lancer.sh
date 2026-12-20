#!/bin/zsh
# Lancé par launchd. Utilise l'environnement Python dédié créé à l'installation.
cd "$(dirname "$0")" && ./.venv/bin/python recuperer_transcriptions.py >> /tmp/veille-youtube.log 2>&1
