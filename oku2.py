# with open("notlarım2.txt",encoding="utf-8") as dosya:
#     oku = dosya.read()
#     print(oku)


with open("notlarım2.txt", encoding="utf-8") as dosya:
    oku = dosya.readlines()
    print(len(oku), "satır var")
    # print(oku)

i = 0
for satir in oku:
    i = i + 1
    print(i, satir.strip())