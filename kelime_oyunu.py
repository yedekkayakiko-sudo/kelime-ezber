import csv

dogru = 0
yanlislar = []

with open("kelimeler.csv", encoding="utf-8") as dosya:
    okuyucu = csv.DictReader(dosya)
    for satir in okuyucu:
        cevap = input(satir["kelime"] + " ne demek? ")
        if cevap.strip().lower() == satir["anlam"]:
            print("✅ Doğru!")
            dogru = dogru + 1
        else:
            yanlislar.append(satir)                    # 🔸 kelimeyi değil, satırın TAMAMINI ekle
            print("❌ Yanlış, doğrusu:", satir["anlam"])

print("Toplam doğru:", dogru)

# 🔸 Tekrar turu
print("--- Tekrar turu ---")
for satir in yanlislar:
    cevap = input(satir["kelime"] + " ne demek? ")
    if cevap.strip().lower() == satir["anlam"]:
        print("✅ Bu sefer doğru!")
    else:
        print("❌ Doğrusu:", satir["anlam"])
