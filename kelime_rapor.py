import csv
from hesap import ortalama


def zorluklari_oku(dosya_adi):
    zorluklar = []
    with open(dosya_adi, encoding="utf-8") as dosya:
        for satir in csv.DictReader(dosya):
            zorluklar.append(int(satir["zorluk"]))
    return zorluklar


try:
    zorluklar = zorluklari_oku("kelimeler.csv")
    print("Kelime sayısı:", len(zorluklar))
    print("Ortalama zorluk:", round(ortalama(zorluklar), 2))
except FileNotFoundError:
    print("❌ Dosya bulunamadı. Dosya adını ve klasörü kontrol et.")