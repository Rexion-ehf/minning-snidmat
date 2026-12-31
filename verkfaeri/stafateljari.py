#!/usr/bin/env python3
"""Telur slög (stafi með orðabilum) í texta.

Ætlað til að meta lengd minningargreinar. Morgunblaðið hefur miðað við
3.000 slög með orðabilum í prentaðri grein; staðfestu gildandi reglur
áður en texti er sendur inn.

Dæmi:
  python3 verkfaeri/stafateljari.py snidmot/minningargrein.md
  python3 verkfaeri/stafateljari.py --takmark 3000 skra.md
"""

from __future__ import annotations

import argparse
import sys
import unicodedata
from pathlib import Path


SJALFGEFID_TAKMARK = 3000


def normalisera(texti: str) -> str:
    return unicodedata.normalize("NFC", texti)


def undirbuningur(texti: str, sleppa_fyrirsogn: bool = True) -> str:
    """Tekur texta til talningar.

    Fjarlægir BOM, jafnar línulok og getur sleppt fyrstu Markdown-fyrirsögninni.
    Hornklafar og annar drögjatexti er talinn með, því hann verður að lokum að orðum.
    """
    texti = normalisera(texti.replace("\ufeff", ""))
    texti = texti.replace("\r\n", "\n").replace("\r", "\n")
    if sleppa_fyrirsogn:
        linur = texti.split("\n")
        if linur and linur[0].startswith("# "):
            linur = linur[1:]
            if linur and linur[0].strip() == "":
                linur = linur[1:]
            texti = "\n".join(linur)
    return texti


def telja(texti: str) -> int:
    return len(texti)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Telur slög með orðabilum í minningargrein eða öðrum texta."
    )
    parser.add_argument(
        "skra",
        nargs="?",
        help="Slóð á textaskrá. Ef engin skrá er gefin er lesið af staðalinntaki.",
    )
    parser.add_argument(
        "--takmark",
        type=int,
        default=SJALFGEFID_TAKMARK,
        help=f"Samanburðartakmark (sjálfgefið {SJALFGEFID_TAKMARK}). 0 til að sleppa samanburði.",
    )
    parser.add_argument(
        "--halda-fyrirsogn",
        action="store_true",
        help="Telja líka fyrstu Markdown-fyrirsögnina með.",
    )
    args = parser.parse_args()

    if args.skra:
        hratt = Path(args.skra).read_text(encoding="utf-8")
    else:
        hratt = sys.stdin.read()

    texti = undirbuningur(hratt, sleppa_fyrirsogn=not args.halda_fyrirsogn)
    fjoldi = telja(texti)

    print(f"Slög með orðabilum: {fjoldi}")
    if args.takmark > 0:
        eftir = args.takmark - fjoldi
        if eftir >= 0:
            print(f"Innan takmarks {args.takmark}. {eftir} slög eftir.")
        else:
            print(f"Yfir takmarkinu {args.takmark} um {abs(eftir)} slög.")
        print("Staðfestu gildandi lengdarmörk áður en texti er sendur inn.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
