#!/usr/bin/env python3
"""Otimiza imagens do hotel: gera WebP (max 1920px, q82) ao lado dos originais.

Uso: uv run --with pillow utils/otimizar_imagens.py [pasta]
Padrao: hotel/public
"""

import sys
from pathlib import Path

from PIL import Image

MAX_LADO = 1920
QUALIDADE = 82


def otimizar(pasta: Path) -> None:
    total_antes = total_depois = 0
    for img_path in sorted(pasta.rglob("*")):
        if img_path.suffix.lower() not in {".jpg", ".jpeg", ".png"}:
            continue
        destino = img_path.with_suffix(".webp")
        with Image.open(img_path) as im:
            im = (
                im.convert("RGBA")
                if im.mode in ("RGBA", "LA", "P")
                else im.convert("RGB")
            )
            if max(im.size) > MAX_LADO:
                im.thumbnail((MAX_LADO, MAX_LADO), Image.LANCZOS)
            im.save(destino, "WEBP", quality=QUALIDADE, method=6)
        antes, depois = img_path.stat().st_size, destino.stat().st_size
        total_antes += antes
        total_depois += depois
        print(f"{img_path.relative_to(pasta)}: {antes//1024} KB -> {depois//1024} KB")
    print(f"\nTotal: {total_antes/1e6:.1f} MB -> {total_depois/1e6:.1f} MB")


if __name__ == "__main__":
    otimizar(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("hotel/public"))
