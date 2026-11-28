import hashlib
import json
import os
import sys
from urllib.parse import quote

ICI = os.path.dirname(os.path.abspath(__file__))


def sha1(chemin):
    h = hashlib.sha1()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(65536), b""):
            h.update(bloc)
    return h.hexdigest()


def main():
    with open(os.path.join(ICI, "infos.json"), encoding="utf-8") as f:
        infos = json.load(f)
    fichiers = []
    for dossier in infos.get("dossiers", ["mods"]):
        racine = os.path.join(ICI, dossier)
        if not os.path.isdir(racine):
            continue
        for base, _, noms in os.walk(racine):
            for nom in sorted(n for n in noms if not n.startswith(".")):
                complet = os.path.join(base, nom)
                rel = os.path.relpath(complet, ICI).replace(os.sep, "/")
                fichiers.append({"path": rel, "url": quote(rel), "sha1": sha1(complet), "size": os.path.getsize(complet)})
    manifest = {
        "minecraft": infos.get("minecraft", "1.21.1"),
        "neoforge": infos.get("neoforge", ""),
        "server": infos.get("server", ""),
        "news": infos.get("news", ""),
        "clean": infos.get("clean", ["mods"]),
        "files": fichiers,
    }
    with open(os.path.join(ICI, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    print(f"manifest.json : {len(fichiers)} fichier(s)")


if __name__ == "__main__":
    sys.exit(main())
