import csv

with open("kelimeler.csv", encoding="utf-8") as dosya:
    okuyucu = csv.DictReader(dosya)
    for satir in okuyucu:
        print(satir) 

