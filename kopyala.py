# # 1. Oku
# with open("notlarim.txt", encoding="utf-8") as dosya:
#     satirlar = dosya.readlines()

# # 2. Yaz
# with open("numarali.txt", "w", encoding="utf-8") as yeni:
#     i = 0
#     for satir in satirlar:
#         i = i + 1
#         yeni.write(f"{i}. {satir.strip()}\n")

# print("numarali.txt hazır!")

# 1. Oku: notlarim2.txt'yi satır satır listeye al
with open("notlarim2.txt", encoding="utf-8") as dosya:
    satirlar = dosya.readlines()

# 2. Yaz: her satırı numaralandırıp yeni dosyaya koy
with open("numarali2.txt", "w", encoding="utf-8") as yeni:
    i = 0
    for satir in satirlar:
        i = i + 1
        yeni.write(f"{i}. {satir.strip()}\n")

print("numarali2.txt hazır!")