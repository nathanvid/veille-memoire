"""Récupère les transcriptions des nouvelles vidéos des chaînes suivies et les pousse dans le dépôt.

Tourne sur le Mac de Nathan (IP résidentielle, que YouTube ne bloque pas), lancé par launchd.
Pour chaque chaîne de chaines.txt : lit le flux RSS public, garde les vidéos des 7 derniers jours,
saute celles déjà dans memoire/videos/, écrit une fiche Markdown avec la transcription, puis commit et push.
Le run cloud du matin lit ces fiches comme une source de plus.
"""
import datetime as dt
import pathlib
import subprocess
import sys
import urllib.request
import xml.etree.ElementTree as ET

from youtube_transcript_api import (
    IpBlocked,
    RequestBlocked,
    YouTubeTranscriptApi,
    YouTubeTranscriptApiException,
)

DEPOT = pathlib.Path(__file__).resolve().parents[2]
CHAINES = DEPOT / "outils/youtube/chaines.txt"
SORTIE = DEPOT / "memoire/videos"
JOURS = 7
MAX_MOTS = 6000  # au-delà, la transcription est coupée pour limiter les tokens du run
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}


def git(*args):
    return subprocess.run(["git", "-C", str(DEPOT), *args], check=True, capture_output=True, text=True)


def chaines():
    for ligne in CHAINES.read_text(encoding="utf-8").splitlines():
        ligne = ligne.strip()
        if ligne and not ligne.startswith("#"):
            cid, _, nom = (p.strip() for p in ligne.partition("|"))
            yield cid, nom or cid


def videos_recentes(cid):
    url = f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}"
    with urllib.request.urlopen(url, timeout=20) as r:
        racine = ET.fromstring(r.read())
    limite = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=JOURS)
    for e in racine.findall("a:entry", NS):
        publie = dt.datetime.fromisoformat(e.findtext("a:published", namespaces=NS))
        if publie >= limite:
            yield e.findtext("yt:videoId", namespaces=NS), e.findtext("a:title", namespaces=NS), publie


def transcription(api, vid):
    texte = " ".join(s.text for s in api.fetch(vid, languages=["fr", "en"]))
    mots = texte.split()
    if len(mots) > MAX_MOTS:
        return " ".join(mots[:MAX_MOTS]) + " […] (transcription coupée)"
    return texte


def main():
    git("pull", "--rebase", "--quiet")
    SORTIE.mkdir(parents=True, exist_ok=True)
    deja = {p.stem.split("_", 1)[-1] for p in SORTIE.glob("*.md")}
    api = YouTubeTranscriptApi()
    nouvelles = 0
    for cid, nom in chaines():
        try:
            liste = list(videos_recentes(cid))
        except Exception as err:  # flux indisponible : on passe à la chaîne suivante
            print(f"Flux illisible pour {nom} : {err}", file=sys.stderr)
            continue
        for vid, titre, publie in liste:
            if vid in deja:
                continue
            try:
                texte = transcription(api, vid)
            except (RequestBlocked, IpBlocked):
                print("YouTube bloque les requêtes : arrêt, nouvel essai au prochain lancement.", file=sys.stderr)
                break
            except YouTubeTranscriptApiException:
                texte = "(pas de transcription disponible)"
            fiche = SORTIE / f"{publie:%Y-%m-%d}_{vid}.md"
            fiche.write_text(
                f"---\ntitre: \"{titre}\"\nchaine: \"{nom}\"\nurl: https://www.youtube.com/watch?v={vid}\n"
                f"date: {publie:%Y-%m-%d}\n---\n\n{texte}\n",
                encoding="utf-8",
            )
            nouvelles += 1
    if nouvelles:
        git("add", "memoire/videos")
        git("commit", "--quiet", "-m", f"vidéos : {nouvelles} transcription(s)")
        git("push", "--quiet")
    print(f"{nouvelles} nouvelle(s) transcription(s).")


if __name__ == "__main__":
    main()
