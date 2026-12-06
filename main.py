#!/usr/bin/env python3
"""Entry for make.fun 'Cerita Pendek Terbaik untuk Animasi AI'.

Writes one short Indonesian story to entry.txt (gate: UTF-8, 1-1000 chars).
"""
import os

ENTRY = (
    "Sena adalah kunang-kunang terakhir di Kota Kaca, tempat semua lampu "
    "menyala selamanya dan tidak pernah ada malam. Anak-anak kota itu "
    "tidak tahu bintang itu apa; langit bagi mereka hanya putih yang "
    "sakit di mata. Suatu malam, pemadaman besar menelan seluruh kota. "
    "Untuk pertama kalinya gelap datang, dan anak-anak menangis "
    "ketakutan. Sena terbang ke menara tertinggi, mengumpulkan seluruh "
    "cahaya di perut kecilnya, lalu meledakkannya menjadi hujan bintang "
    "di atas kota. Semua orang terdiam, lalu bersorak. Malam itu Kota "
    "Kaca belajar: gelap bukan musuh, ia adalah panggung bagi cahaya. "
    "Sejak itu, setiap pukul delapan malam, kota memadamkan lampunya "
    "satu menit penuh, agar Sena bisa bercerita tentang langit."
)


def validate(text: str) -> None:
    """Gate check: non-blank UTF-8 text of at most 1000 characters."""
    assert text.strip() and len(text) <= 1000, f"gate: {len(text)} chars"


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
