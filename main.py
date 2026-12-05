#!/usr/bin/env python3
"""Write the Indonesian short-story entry to /output/entry.txt.

One complete story, no trailing newline: the gate counts characters,
so the file holds exactly the story and nothing else.
"""
import os

ENTRY = (
    "Setiap pagi, Sari menaruh semangkuk nasi di ambang jendela untuk burung pipit "
    "yang kakinya patah. Burung itu tak pernah berterima kasih, hanya mematuk, lalu "
    "terbang tertatih ke atap. Suatu pagi, semangkuk nasi itu hilang, diganti sehelai "
    "bulu biru yang berkilau seperti kaca. Sari mengikutinya: bulu-bulu biru menuntunnya "
    "melewati pasar, menaiki tangga bambu, sampai ke atap rumahnya sendiri. Di sana, "
    "burung pipit itu berdiri di sarang dari bulu-bulu biru, dan di dalamnya tiga anak "
    "burung yang belum bisa terbang menatap Sari. Sejak hari itu Sari membawa dua mangkuk: "
    "satu untuk sang ibu, satu untuk anak-anaknya. Dan setiap kali ia membuka jendela, "
    "bulu biru jatuh seperti hujan kecil, mengingatkannya bahwa kebaikan yang tak dibalas "
    "kata-kata pun pulang dengan caranya sendiri."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
