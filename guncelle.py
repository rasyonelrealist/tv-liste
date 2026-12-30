import json
import urllib.request
import ssl

def link_calisiyor_mu(url):
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    req = urllib.request.Request(
        url,
        headers={'User-Agent': 'Mozilla/5.0'}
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
        url = k.get("url", "").strip()
        if not url:
            continue
        if link_calisiyor_mu(url):
            name = k.get("name", "Kanal")
            group = k.get("group", "Genel")
            logo = k.get("logo", "")
            satirlar.append(f'#EXTINF:-1 tvg-name="{name}" tvg-logo="{logo}" group-title="{group}",{name}')
            satirlar.append(url)
            calisan += 1
        else:
            print(f"Ölü link atlandı: {k.get('name')}")

    with open("liste.m3u", "w", encoding="utf-8") as f:
        f.write("\n".join(satirlar) + "\n")

    print(f"Toplam {calisan} çalışan kanal yazıldı.")

if __name__ == "__main__":
    main()
