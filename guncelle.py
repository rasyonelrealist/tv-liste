import json
import ssl
import urllib.request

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


def link_calisiyor_mu(url: str) -> bool:
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0",
            "Referer": "https://www.google.com/",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=8, context=ctx) as resp:
            return resp.status in (200, 206, 301, 302)
    except Exception:
        return False


def main():
    with open("kanallar.json", "r", encoding="utf-8") as f:
        kanallar = json.load(f)

    satirlar = ["#EXTM3U"]
    calisan = 0

    for k in kanallar:
        isim = (k.get("isim") or k.get("name") or "").strip()
        url = (k.get("url") or "").strip()
        logo = (k.get("logo") or "").strip()

        if not isim or not url:
            continue

        if link_calisiyor_mu(url):
            grup = k.get("group") or grup_bul(isim)
            satirlar.append(
                f'#EXTINF:-1 tvg-name="{isim}" tvg-logo="{logo}" group-title="{grup}",{isim}'
            )
            satirlar.append(url)
            calisan += 1
        else:
            print(f"Atlandi / erisilemedi: {isim}")

    with open("liste.m3u", "w", encoding="utf-8") as f:
        f.write("\n".join(satirlar) + "\n")

    print(f"Toplam {calisan} kanal yazildi.")


if __name__ == "__main__":
    main()
