# with open("notlarim.txt", encoding="utf-8") as dosya:
#     icerik = dosya.read()
# print(icerik)


# with open("notlarim.txt", encoding="utf-8") as dosya:
#     satirlar = dosya.readlines()

# print(satirlar)
# print(len(satirlar), "satır var")

# print(satirlar[0].strip())
# print(satirlar[4].strip())



# with open("notlarim.txt", encoding="utf-8") as dosya:
#     satirlar = dosya.readlines()

# print(len(satirlar), "satır var")

# i = 0

# for satir in satirlar:
#     i = i + 1
#     print(i, satir.strip())
    
with open("notlarim.txt", encoding="utf-8") as dosya:
    satirlar = dosya.readlines()

print(len(satirlar), "satır var")

i = 0

for satir in satirlar:
    i = i + 1
    print(f"{i}. {satir.strip()}")