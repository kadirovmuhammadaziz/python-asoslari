# ============================================================
# DARS 0: PYTHON NIMA?
# ------------------------------------------------------------
# Bu darsda kod yozmaymiz, avval tushunchalarni bilib olamiz.
# Fayl ishga tushirilsa, pastdagi 3 ta kichik misol chiqadi.
# ============================================================


# ------------------------------------------------------------
# 1) DASTURLASH NIMA?
# ------------------------------------------------------------
# Kompyuter o'zi o'ylamaydi, u faqat aniq buyruqlarni bajaradi.
# Dasturlash - kompyuterga buyruqlarni u tushunadigan tilda yozib berish.
# Buyruqlar yozilgan fayl DASTUR (kod) deyiladi.


# ------------------------------------------------------------
# 2) PYTHON NIMA?
# ------------------------------------------------------------
# Python - dasturlash tili. Uni Gvido van Rossum yaratgan,
# birinchi versiyasi 1991-yilda chiqqan.
# Nomi ilon haqida emas, "Monty Python" komediya guruhidan olingan.
#
# Pythonning kuchli tomonlari:
#   - o'qish oson: kod deyarli ingliz tiliga o'xshaydi
#   - yangi boshlovchi uchun qulay
#   - ko'p sohada ishlatiladi:
#       * veb-saytlar (Django, Flask)
#       * Telegram botlar
#       * ma'lumotlar tahlili va sun'iy intellekt
#       * avtomatlashtirish (kichik skriptlar)


# ------------------------------------------------------------
# 3) PYTHON KODNI QANDAY ISHLATADI?
# ------------------------------------------------------------
# Python INTERPRETATOR deb ataladi. U kodni YUQORIDAN PASTGA,
# QATORMA-QATOR o'qiydi va har qatorni darhol bajaradi.
# Xato topilsa, o'sha qatorda to'xtab, xato xabarini ko'rsatadi.
#
# Shuning uchun:
#   - kod tartibi muhim (o'zgaruvchi ishlatishdan OLDIN yaratiladi)
#   - xato xabaridagi qator raqamiga qarash foydali


# ------------------------------------------------------------
# 4) KODNING TURLI QISMLARI (atamalar)
# ------------------------------------------------------------
# Quyidagi misolda hammasi bor. Har bir qatorni tushuntiramiz.

# Bu IZOH. "#" dan keyingi qism Python uchun emas, odam uchun.

name = "Ali"            # O'ZGARUVCHI: qiymatni saqlaydigan nomli quti
age = 18                # QIYMAT: bu yerda 18 (butun son, int)

print("Salom")          # FUNKSIYA CHAQIRISH: print() tayyor buyruq
print(name, age)        # print ichidagi narsalar ARGUMENT deyiladi

total = age * 2         # IFODA: hisoblanadigan yozuv, natijasi total'ga tushadi
print("Ikki baravar:", total)


# ------------------------------------------------------------
# 5) ASOSIY MA'LUMOT TURLARI
# ------------------------------------------------------------
#   int    butun son          18, -5, 0
#   float  kasr son           3.14, 0.5
#   str    matn               "Salom", "Ali"
# Tur qiymatning o'zidan aniqlanadi, alohida yozish shart emas.
print(type(18), type(3.14), type("Salom"))


# ------------------------------------------------------------
# 6) XATO NIMA? XAVFLIMI?
# ------------------------------------------------------------
# Xato dasturlashning oddiy qismi, hamma xato qiladi.
# Xato xabari "nima noto'g'ri" deb aytib turadi. Uni o'qing!
#
# Eng ko'p uchraydigan turlari:
#   SyntaxError    yozuv xatosi (qavs, qo'shtirnoq yopilmagan)
#   NameError      mavjud bo'lmagan o'zgaruvchi ishlatildi
#   TypeError      mos kelmaydigan turlar (masalan matn * son)
#   ValueError     qiymat noto'g'ri (int("abc"))
#   ZeroDivisionError   nolga bo'lish


# ------------------------------------------------------------
# 7) O'RGANISH USULI
# ------------------------------------------------------------
#   1. Kodni o'qing va tushuning
#   2. O'zingiz yozing (ko'chirmang!)
#   3. Qiymatlarni o'zgartirib, natijaga qarang
#   4. Xato chiqsa, xabarni o'qing
#   5. Mashqlarni bajaring
# Kod yozish suzishga o'xshaydi: o'qib emas, qilib o'rganiladi.
