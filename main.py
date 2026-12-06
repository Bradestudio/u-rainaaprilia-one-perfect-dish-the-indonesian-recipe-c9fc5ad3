#!/usr/bin/env python3
"""Rawon Jawa Timur recipe writer.

Writes one concrete Indonesian recipe (Rawon, East Java) to
/output/entry.txt for make.fun's "One Perfect Dish: The Indonesian
Recipe Bounty". Stdlib only, no network, deterministic.
"""

import os

RECIPE = """RAWON JAWA TIMUR — Kuah Hitam Keluak (4 porsi)

Bahan: 500 g daging sapi, potong dadu 3 cm; 1,5 L air; 4 buah keluak, rendam 30 menit, ambil isi; 3 sdm minyak; 2 batang serai, memarkan; 3 lembar daun jeruk; 2 cm lengkuas; 1 sdt garam; 1 sdt gula merah; 1/2 sdt merica.

Bumbu halus: 6 bawang merah, 4 bawang putih, 3 kemiri sangrai, 2 cm kunyit, 1 sdt ketumbar.

Pelengkap: 100 g tauge, 2 telur asin, sambal terasi, nasi hangat, bawang goreng.

Langkah:
1. Rebus daging dalam 1,5 L air mendidih 10 menit, buang busanya.
2. Tumis bumbu halus di api sedang 5 menit sampai harum, masukkan serai, daun jeruk, lengkuas.
3. Masukkan tumisan dan isi keluak ke rebusan, aduk sampai kuah hitam pekat.
4. Api kecil, tutup, masak 60-75 menit sampai daging empuk. Bumbui garam, gula, merica; cicipi: gurih, pekat, harum keluak.
5. Sajikan panas dengan nasi, tauge, telur asin, sambal. Kuah hitam legam, aroma dalam, daging luruh di mulut."""

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
    # not only white space. Refuse to write an entry that would fail it.
    text = RECIPE.strip()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"recipe is {len(text)} characters, must be 1-1000")
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH} ({len(text)} characters)")


if __name__ == "__main__":
    main()
