# ============================================================
# Quiz 1 - Yechimlar (izohlar bilan)
# Mavzular: print, o'zgaruvchi, ma'lumot turlari, amallar,
#           input(), int(), float(), f-string
# Ishga tushirish: python quiz1_yechimlar.py
# ============================================================

import math  # math moduli: pi (3.14159...) kabi tayyor qiymatlar uchun


# ------------------------------------------------------------
# 1-savol: ism va yoshni chiqarish
# ------------------------------------------------------------
def q1():
    name = "Muhammadaziz"   # matn (str) - qo'shtirnoq ichida
    age = 18                # butun son (int) - qo'shtirnoqsiz
    print(name, age)        # vergul bilan ajratsak, orasiga bo'sh joy qo'yiladi


# ------------------------------------------------------------
# 2-savol: 21 yosh = necha oy, hafta, kun (kabisa yilisiz)
# ------------------------------------------------------------
def q2():
    age = 21
    months = age * 12       # 1 yil = 12 oy
    weeks = age * 52        # 1 yil = 52 hafta
    days = age * 365        # 1 yil = 365 kun (kabisa yili hisobga olinmaydi)
    print("Oy:", months)
    print("Hafta:", weeks)
    print("Kun:", days)


# ------------------------------------------------------------
# 3-savol: radiusi 7 bo'lgan doira yuzasi
# ------------------------------------------------------------
def q3():
    r = 7
    area = math.pi * r ** 2  # formula: π * r²  (** bu daraja)
    print("Doira yuzasi:", area)   # ≈ 153.94


# ------------------------------------------------------------
# 4-savol: yoshni oy, kun, soat, daqiqada
# ------------------------------------------------------------
def q4():
    age = 18
    months = age * 12
    days = age * 365
    hours = days * 24        # 1 kun = 24 soat
    minutes = hours * 60     # 1 soat = 60 daqiqa
    print("Oy:", months)
    print("Kun:", days)
    print("Soat:", hours)
    print("Daqiqa:", minutes)


# ------------------------------------------------------------
# 5-savol: 4 ta butun sonning o'rtachasi (float ko'rinishida)
# ------------------------------------------------------------
def q5():
    a, b, c, d = 4, 7, 10, 3          # to'rtta qiymat bir qatorda
    average = (a + b + c + d) / 4     # QAVS shart! Aks holda faqat d bo'linadi
    print("O'rtacha:", average)       # "/" doim float qaytaradi (6.0)


# ------------------------------------------------------------
# 6-savol: ikki son ustida 4 ta amal
# ------------------------------------------------------------
def q6():
    a, b = 20, 4
    print("Yig'indi:", a + b)
    print("Ayirma:", a - b)
    print("Ko'paytma:", a * b)
    print("Bo'linma:", a / b)   # 5.0, bo'lishda natija doim float


# ------------------------------------------------------------
# 7-savol: sonning kvadrati va kubi
# ------------------------------------------------------------
def q7():
    n = 5
    print("Kvadrat:", n ** 2)   # n * n
    print("Kub:", n ** 3)       # n * n * n


# ------------------------------------------------------------
# 8-savol: to'g'ri to'rtburchak perimetri va yuzasi
# ------------------------------------------------------------
def q8():
    length = 12
    width = 8
    print("Perimetr:", 2 * (length + width))   # 2 * (uzunlik + en) = 40
    print("Yuza:", length * width)             # uzunlik * en = 96


# ------------------------------------------------------------
# 9-savol: ism va familiyani so'rab, "Hello, John Smith!" chiqarish
# ------------------------------------------------------------
def q9():
    first = input("Ismingiz: ")        # input() foydalanuvchidan matn oladi
    last = input("Familiyangiz: ")
    print(f"Hello, {first} {last}!")   # f-string: {} ichiga o'zgaruvchi qo'yiladi


# ------------------------------------------------------------
# 10-savol: tug'ilgan yildan yoshni hisoblash
# ------------------------------------------------------------
def q10():
    year = int(input("Tug'ilgan yilingiz: "))  # input() matn beradi -> int() son qiladi
    print("Taxminiy yosh:", 2026 - year)


# ------------------------------------------------------------
# 11-savol: haftalik ish haqi
# ------------------------------------------------------------
def q11():
    wage = float(input("Soatlik ish haqi: "))        # kasr bo'lishi mumkin -> float
    hours = float(input("Shu hafta ishlagan soat: "))
    print("Haftalik ish haqi:", wage * hours)


# ------------------------------------------------------------
# 12-savol: o'zgaruvchiga yangi qiymat berish
# ------------------------------------------------------------
def q12():
    number = 10
    print(number)    # 10
    number = 25      # yangi qiymat eskisining ustiga yoziladi
    print(number)    # 25
    # Javob: asl 10 qiymati yo'qoldi, endi number 25 ni saqlaydi.


# ------------------------------------------------------------
# 13-savol: xatolarni topish va tuzatish
# ------------------------------------------------------------
def q13():
    # Xatolar:
    # 1) input("Enter your age: )  -> yopuvchi qo'shtirnoq " yo'q edi
    # 2) print("Name: " name)      -> "Name: " va name orasida vergul yo'q edi
    # 3) print("Age:", age         -> yopuvchi qavs ) yo'q edi
    name = input("Enter your name: ")
    age = input("Enter your age: ")
    print("Name:", name)
    print("Age:", age)
    print("Welcome", name)


# ------------------------------------------------------------
# 14-savol: ikki sonning o'rtachasi
# ------------------------------------------------------------
def q14():
    a = float(input("Birinchi son: "))
    b = float(input("Ikkinchi son: "))
    print("O'rtacha:", (a + b) / 2)   # qavs shart: (a + b) birga bo'linadi


# ------------------------------------------------------------
# 15-savol: quti hajmi
# ------------------------------------------------------------
def q15():
    length = float(input("Uzunlik: "))
    width = float(input("En: "))
    height = float(input("Balandlik: "))
    print("Hajm:", length * width * height)   # hajm = uzunlik * en * balandlik


# ------------------------------------------------------------
# 16-savol: kunlarni soat va daqiqaga aylantirish
# ------------------------------------------------------------
def q16():
    days = float(input("Necha kun yashagansiz: "))
    hours = days * 24        # 1 kun = 24 soat
    minutes = hours * 60     # 1 soat = 60 daqiqa
    print("Soat:", hours)
    print("Daqiqa:", minutes)


# ------------------------------------------------------------
# 17-savol: "Familiya, Ism" formati
# ------------------------------------------------------------
def q17():
    first = input("Ismingiz: ")
    last = input("Familiyangiz: ")
    print(f"{last}, {first}")   # tartib almashtirilgan: avval familiya


# ------------------------------------------------------------
# 18-savol: chegirmadan keyingi narx
# ------------------------------------------------------------
def q18():
    price = float(input("Narx: "))
    discount = float(input("Chegirma (%): "))
    final = price - price * discount / 100   # avval chegirma summasi, keyin ayiramiz
    print("Yakuniy narx:", final)            # 200 va 15% -> 170.0


# ------------------------------------------------------------
# 19-savol: Selsiy -> Farengeyt
# ------------------------------------------------------------
def q19():
    celsius = float(input("Selsiy: "))
    fahrenheit = celsius * 9 / 5 + 32   # formula: F = C * 9/5 + 32
    print("Farengeyt:", fahrenheit)     # 25 -> 77.0


# ------------------------------------------------------------
# 20-savol: doira yuzasi va aylana uzunligi
# ------------------------------------------------------------
def q20():
    r = float(input("Radius: "))
    print("Yuza:", math.pi * r ** 2)           # π * r²
    print("Aylana uzunligi:", 2 * math.pi * r) # 2 * π * r


# ------------------------------------------------------------
# Hamma savollarni ketma-ket ishga tushirish
# ------------------------------------------------------------
if __name__ == "__main__":
    for i in range(1, 21):
        print(f"\n--- {i}-savol ---")
        globals()[f"q{i}"]()   # q1(), q2(), ... q20() ni nomi bo'yicha chaqiradi
