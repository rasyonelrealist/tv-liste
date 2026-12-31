import json

HABER_KELIMELERI = ("HABER", "NTV", "TV 100", "CNN", "24 TV", "TGRT")
BELGESEL_KELIMELERI = ("BELGESEL", "DMAX", "TLC")


def grup_bul(isim: str) -> str:
    u = isim.upper()
    if "YEDEK" in u:
        return "Yedek"
    if any(k in u for k in BELGESEL_KELIMELERI):
        return "Belgesel"
    if any(k in u for k in HABER_KELIMELERI):
        return "Haber"
    return "Ulusal"


def main():
    with open("kanallar.json", "r", encoding="utf-8") as f:
        kanallar = json.load(f)

    satirlar = ["#EXTM3U"]
    yazilan = 0

    for k in kanallar:
        isim = (k.get("isim") or k.get("name") or "").strip()
        url = (k.get("url") or "").strip()
        logo = (k.get("logo") or "").strip()

        # Tamamen boş satırı atla; url doluysa kontrol etmeden yaz
        if not isim and not url:
            continue
        if not url:
            continue

        etiket = isim or "İsimsiz Kanal"
        grup = k.get("group") or grup_bul(etiket)
        satirlar.append(
            f'#EXTINF:-1 tvg-name="{etiket}" tvg-logo="{logo}" group-title="{grup}",{etiket}'
        )
        satirlar.append(url)
        yazilan += 1

    with open("liste.m3u", "w", encoding="utf-8") as f:
        f.write("\n".join(satirlar) + "\n")

    print(f"Filtreleme yapılmadan {yazilan} kanal liste.m3u dosyasına yazıldı.")


if __name__ == "__main__":
    main()
