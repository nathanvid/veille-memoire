"""Ingestion à la demande : récupère les transcriptions de toute une chaîne, d'une playlist ou d'une vidéo.

Usage (sur le Mac) :  ./.venv/bin/python ingerer.py <lien> [--max 30] [--nom mon-lot]

Écrit un lot dans memoire/ingestion/<nom>/ : une fiche par vidéo (transcription avec repères de temps)
et un sommaire.md qui suit l'état de chaque vidéo (à distiller → proposé → appliqué / ignoré).
Le run du matin distille 3 vidéos par jour en propositions que Nathan valide dans Notion avant toute écriture dans le wiki.
"""
import argparse
import datetime as dt
import re

from yt_dlp import YoutubeDL
from youtube_transcript_api import IpBlocked, RequestBlocked, YouTubeTranscriptApi, YouTubeTranscriptApiException

from recuperer_transcriptions import DEPOT, git

MAX_MOTS = 12000
REPERE_S = 60  # un repère [mm:ss] par minute environ, pour citer le passage


def lister(url, maximum):
    if re.search(r"youtube\.com/(@[^/]+|channel/[^/]+|c/[^/]+)/?$", url):
        url = url.rstrip("/") + "/videos"  # sinon yt-dlp renvoie les onglets de la chaîne
    with YoutubeDL({"extract_flat": "in_playlist", "playlistend": maximum, "quiet": True}) as ydl:
        info = ydl.extract_info(url, download=False)
    entrees = info.get("entries") or [info]
    return info.get("title") or "lot", [(e["id"], e.get("title") or e["id"]) for e in entrees if e.get("id")]


def transcription(api, vid):
    morceaux, prochain = [], 0
    for s in api.fetch(vid, languages=["fr", "en"]):
        if s.start >= prochain:
            morceaux.append(f"\n[{int(s.start) // 60:02d}:{int(s.start) % 60:02d}]")
            prochain = s.start + REPERE_S
        morceaux.append(s.text)
    mots = " ".join(morceaux).split(" ")
    texte = " ".join(mots[:MAX_MOTS])
    return texte + ("\n[…] (transcription coupée)" if len(mots) > MAX_MOTS else "")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("lien")
    p.add_argument("--max", type=int, default=30)
    p.add_argument("--nom")
    a = p.parse_args()

    git("pull", "--rebase", "--quiet")
    titre_lot, videos = lister(a.lien, a.max)
    nom = a.nom or re.sub(r"[^a-z0-9]+", "-", titre_lot.lower()).strip("-")[:40]
    dossier = DEPOT / "memoire/ingestion" / nom
    dossier.mkdir(parents=True, exist_ok=True)
    sommaire = dossier / "sommaire.md"
    if not sommaire.exists():
        sommaire.write_text(f"# Lot {nom}\nSource : {a.lien}\nCréé le {dt.date.today()}\n\n| Vidéo | Titre | État |\n|---|---|---|\n", encoding="utf-8")
    deja = sommaire.read_text(encoding="utf-8")

    api, ajoutees = YouTubeTranscriptApi(), 0
    for vid, titre in videos:
        if vid in deja:
            continue
        try:
            texte = transcription(api, vid)
        except (RequestBlocked, IpBlocked):
            print("YouTube bloque les requêtes : relance plus tard, les vidéos déjà faites sont gardées.")
            break
        except YouTubeTranscriptApiException:
            continue  # pas de transcription : on n'ajoute pas la vidéo au lot
        (dossier / f"{vid}.md").write_text(
            f"---\ntitre: \"{titre}\"\nurl: https://www.youtube.com/watch?v={vid}\nlot: {nom}\n---\n{texte}\n", encoding="utf-8")
        with sommaire.open("a", encoding="utf-8") as f:
            f.write(f"| {vid} | {titre.replace('|', '-')} | à distiller |\n")
        ajoutees += 1
        print(f"✓ {titre}")

    if ajoutees:
        git("add", str(dossier))
        git("commit", "--quiet", "-m", f"ingestion {nom} : {ajoutees} vidéo(s)")
        git("push", "--quiet")
    print(f"Lot « {nom} » : {ajoutees} vidéo(s) ajoutée(s), distillées à raison de 3 par jour.")


if __name__ == "__main__":
    main()
