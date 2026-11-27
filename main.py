#!/usr/bin/env python3
"""The Funniest Sick-Day Excuse — entry writer (stdlib only).

One-liner yang dipilih:

    My voice sounds like a fax machine negotiating with a modem, so I'm
    staying home until they reach an agreement.

Kenapa baris ini mengikuti pola pemenang one-liner mikro:
  * SATU adegan konkret yang langsung kebayang: suara yang hilang
    digambarkan sebagai mesin fax yang sedang bernegosiasi dengan modem.
    Dua benda kantor jadul yang bunyinya semua orang kenal — adegannya
    punya gambar dan suara, bukan alasan abstrak.
  * Twist ada di kata-kata TERAKHIR: "until they reach an agreement".
    Setup-nya terdengar seperti alasan sakit biasa (suara hilang),
    lalu punchline-nya membalik: dua mesin itu diperlakukan seperti
    dua pihak yang sedang berunding, dan si pengirim cuma bisa menunggu
    hasil perundingan mereka. Kontras "sakit" vs "negosiasi mesin"
    yang jadi mesin leluconnya.
  * Setengah bisa dipercaya: kehilangan suara memang alasan sakit
    yang sah — bos bisa percaya, rekan kerja bisa ketawa.
  * Ide segar, bukan trope usang: tidak ada demam, tidak ada anjing,
    tidak ada nenek yang meninggal — juri secara eksplisit
    menghukum alasan usang itu. Fax + modem adalah sudut yang belum
    dipakai.
  * Terdengar seperti orang sungguhan mengetik pesan: "My voice
    sounds like..." adalah kalimat yang memang dikirim orang ke bos,
    bukan lelucon yang dibangun untuk kontes.
  * Tidak menjelaskan leluconnya sendiri: tidak ada "lol", "haha",
    atau penjelasan kenapa itu lucu. Leluconnya berdiri sendiri.
  * Tidak buang kata: setiap bagian bekerja — "fax machine" dan
    "modem" sama-sama mesin berisik jadul, "negotiating" memberi
    mereka kehendak, "reach an agreement" menutup leluconnya.
  * Orisinal: bukan frasa terkenal, kutipan, atau slogan daur ulang;
    kombinasi "fax machine negotiating with a modem" tidak diambil
    dari mana pun, jadi tidak berisiko tabrakan teks dengan entry
    lain (duplikat = didiskualifikasi total).

Gate (dari RULES.txt kit): /output/entry.txt harus teks UTF-8,
1-200 karakter, bukan hanya whitespace. Program ini menulis HANYA ke
$MAKEFUN_OUTPUT_DIR (tidak pernah ke folder repo — grader menjalankan
repo dalam keadaan read-only di /bot), lalu membaca kembali file hasil
dan memverifikasi isinya persis sama dengan yang ditulis.
"""

import os
import sys

EXCUSE = "My voice sounds like a fax machine negotiating with a modem, so I'm staying home until they reach an agreement."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    # Gate: 1-200 karakter, bukan hanya whitespace. Batas 200 karakter
    # dari RULES.txt; baris ini 116 karakter, jadi aman dengan margin.
    assert 1 <= len(EXCUSE) <= 200, f"excuse length {len(EXCUSE)} out of range"
    assert EXCUSE.strip(), "excuse is only whitespace"

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)

    # Read-back verify: isi file hasil harus persis sama dengan yang ditulis.
    with open(out_path, "r", encoding="utf-8", newline="\n") as f:
        read_back = f.read()
    assert read_back == EXCUSE, "read-back mismatch"
    assert 1 <= len(read_back) <= 200, "read-back length out of range"

    print(f"Wrote {out_path} ({len(EXCUSE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
