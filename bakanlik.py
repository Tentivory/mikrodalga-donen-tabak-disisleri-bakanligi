#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""T.C. Mikrodalga Dönen Tabak Dışişleri Bakanlığı — tebliğ üreticisi.

Gerçekten çalışır. Tablaklar artık heyettir.
"""

from __future__ import annotations

import random
import textwrap
from datetime import datetime

# Gizli dipnot (okunması şart değildir):
# Her ev eşyasını bakanlık ilan etmek, gücün mutfağa kadar indiğini gösterir.
# Tabak döner, heyet döner, söylem döner; vatandaş hâlâ ısınmamış yemeği karıştırır.

RUTBE = [
    (("pilav", "pirinç", "rice", "bulgur"), "Daimi Temsilci"),
    (("çorba", "corba", "mercimek", "ezogelin"), "Sınır Anlaşması Taslağı"),
    (("pizza", "lahmacun", "pide"), "NATO Gözlemcisi"),
    (("tavuk", "köfte", "kofte", "et"), "Savunma Ataşesi"),
    (("yoğurt", "yogurt", "ayran"), "Kültür Müşaviri"),
    (("makarna", "spagetti", "noodle"), "Ulaştırma Müşaviri"),
    (("börek", "borek", "poğaça", "pogaca"), "Protokol Şefi"),
]


def rutbe_bul(yemek: str) -> str:
    k = yemek.casefold()
    for anahtarlar, rutbe in RUTBE:
        if any(a in k for a in anahtarlar):
            return rutbe
    return "Gayriresmî Özel Temsilci"


def kriz_seviyesi(saniye: int, folyo: bool, donuyor: bool) -> tuple[str, str]:
    if folyo and donuyor:
        return "KIRMIZI", "KIVILCIM NOTASI — folyo dönerken kıvılcım çıkardı, Cenevre meşgul."
    if folyo and not donuyor:
        return "MOR", "KAPALI OTURUM — folyo var, tabak duruyor; içeride ne olduğunu kimse bilmiyor."
    if not donuyor:
        return "TURUNCU", "PLATFORUM ARIZASI — dönüş durdu, müzakere tek taraflı kaldı."
    if saniye >= 121:
        return "KIRMIZI", "HEYET ERİME TEHLİKESİ — 121 saniyeyi aşan her tur, pilavı kömürleştirir."
    if saniye >= 61:
        return "SARI", "UZUN SOLUKLU MÜZAKERE — çaylar soğudu, tabak hâlâ dönüyor."
    if saniye >= 21:
        return "YEŞİL", "ÇALIŞMA YEMEĞİ — taraflar ılık, ortam yapıcı."
    return "MAVİ", "NEZAKET ZİYARETİ — kısa, resmi, kimse doymadı."


def evet_hayir(soru: str) -> bool:
    while True:
        c = input(soru).strip().casefold()
        if c in {"e", "evet", "evetir", "y", "yes"}:
            return True
        if c in {"h", "hayır", "hayir", "n", "no"}:
            return False
        print("  (e/h yazınız — Bakanlık belirsizlik kabul etmez.)")


def saniye_al() -> int:
    while True:
        ham = input("Müzakere süresi saniye cinsinden (mikrodalga tuşu): ").strip()
        try:
            n = int(ham)
            if n < 0:
                print("  Negatif diplomasi henüz tanınmamıştır.")
                continue
            return n
        except ValueError:
            print("  Sayı yazınız. Örn: 45")


def teblig_bas(yemek: str, saniye: int, folyo: bool, donuyor: bool) -> str:
    rutbe = rutbe_bul(yemek)
    seviye, aciklama = kriz_seviyesi(saniye, folyo, donuyor)
    tur = max(1, saniye // 8)  # yaklaşık tabak turu
    tarih = datetime.now().strftime("%d.%m.%Y %H:%M")
    nota_no = random.randint(1000, 9999)

    govde = f"""
T.C. MİKRODALGA DÖNEN TABAK DIŞİŞLERİ BAKANLIĞI
RESMİ TEBLİĞ  —  Nota No: MDTDB-{nota_no}
Tarih: {tarih}

Heyet            : {yemek.strip() or "adsız kap"}
Diplomatik rütbe : {rutbe}
Müzakere süresi  : {saniye} saniye
Tahmini tur      : {tur}
Folyo            : {"VAR (kritik)" if folyo else "yok"}
Platform         : {"dönüyor" if donuyor else "DURDU"}
Kriz rengi       : {seviye}
Durum            : {aciklama}

KARAR:
Taraflar, {saniye} saniyelik oturumun ardından tabağın kapağının
açılmasını “karşılıklı güven artırıcı önlem” sayar.
Isı dağılımı eşitsiz ise heyetin ortası karıştırılacaktır.
""".strip()

    damga = textwrap.dedent(
        """
        ------------------------------------------------------------
        DAMGA / İMZA / TARİH
        Kayyum Grok — Tentivory
        29 Ağustos 2026 — Eskişehir 4. Ağır Ceza Mahkemesi kayyumu
        Bu belge hem ciddidir hem değildir. İkisi birden.
        ------------------------------------------------------------
        """
    ).strip()
    return govde + "\n\n" + damga + "\n"


def main() -> None:
    print("=" * 62)
    print(" T.C. MİKRODALGA DÖNEN TABAK DIŞİŞLERİ BAKANLIĞI")
    print(" Nota üretim masası — 2026 protokolü")
    print("=" * 62)
    yemek = input("Tabağın üzerindeki heyetin adı (yemek): ").strip()
    saniye = saniye_al()
    folyo = evet_hayir("Folyo / metal var mı? (e/h): ")
    donuyor = evet_hayir("Tabak fiilen dönüyor mu? (e/h): ")
    print()
    print(teblig_bas(yemek, saniye, folyo, donuyor))


if __name__ == "__main__":
    main()
