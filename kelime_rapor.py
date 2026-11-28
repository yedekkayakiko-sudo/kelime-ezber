import csv

adet = 0
toplam = 0

with open("kelimeler.csv", encoding="utf-8") as dosya:
    for satir in csv.DictReader(dosya):
        adet = adet + 1
        toplam = toplam + int(satir["zorluk"])

print("Kelime sayısı:", adet)
print("Ortalama zorluk:", toplam / adet)