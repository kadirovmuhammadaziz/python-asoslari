# ============================================================
# DARS 1: PYTHON HAQIDA TO'LIQ MA'LUMOT
# ------------------------------------------------------------
# Bu darsda kod yozmaymiz, avval Python nima ekanini bilib olamiz.
# Fayl ishga tushirilsa, pastdagi kichik misollar chiqadi.
# Bu ma'lumotning matn ko'rinishi: malumot/python_haqida.md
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
# Python - yuqori darajali, umumiy maqsadli dasturlash tili.
#   "Yuqori darajali"    -> kod kompyuter tiliga emas, inson tiliga yaqin
#   "Umumiy maqsadli"    -> bitta sohaga emas, ko'p sohaga mos
#
# Nomi ilon haqida emas, "Monty Python" komediya guruhidan olingan.


# ------------------------------------------------------------
# 3) TARIXI
# ------------------------------------------------------------
#   1980-yillar oxiri  Gvido van Rossum (Gollandiya) ish boshlaydi
#   1991               birinchi ommaviy versiya
#   2000               Python 2.0
#   2008               Python 3.0 (til katta yangilanadi)
#   2020               Python 2 rasman qo'llab-quvvatlanishdan chiqadi
#
# Til bepul va ochiq kodli. Uni Python Software Foundation (PSF) qo'llab-quvvatlaydi.
# MUHIM: Python 3 ni o'rganing. Eski 2-versiya endi ishlatilmaydi.


# ------------------------------------------------------------
# 4) PYTHON KODNI QANDAY ISHLATADI?
# ------------------------------------------------------------
# Python INTERPRETATOR orqali ishlaydi. U kodni YUQORIDAN PASTGA,
# QATORMA-QATOR o'qiydi va har qatorni darhol bajaradi.
# Xato topilsa, o'sha qatorda to'xtab, xato xabarini ko'rsatadi.
#
# Shuning uchun:
#   - kod tartibi muhim (o'zgaruvchi ishlatishdan OLDIN yaratiladi)
#   - xato xabaridagi qator raqamiga qarash foydali


# ------------------------------------------------------------
# 5) ASOSIY XUSUSIYATLARI
# ------------------------------------------------------------
#   Interpretatsiya      kod qatorma-qator bajariladi, alohida kompilyatsiya yo'q
#   Dinamik tipli        o'zgaruvchi turini yozmaymiz, Python o'zi aniqlaydi
#   Ko'p paradigmali     oddiy, funksiyali va obyektli (OOP) yozish mumkin
#   Chiqindi yig'ish     keraksiz xotirani Python o'zi tozalaydi
#   Chekinish muhim      kod bloklari qavs bilan emas, bo'shliq (indent) bilan ajratiladi
#   Katta kutubxona      ko'p narsa tayyor ("batteries included")
#   Ko'p platformali     Windows, macOS, Linux'da bir xil ishlaydi


# ------------------------------------------------------------
# 6) QAYERDA ISHLATILADI?
# ------------------------------------------------------------
#   Veb-dasturlash        Django, Flask, FastAPI
#   Telegram botlar       aiogram, python-telegram-bot
#   Ma'lumotlar tahlili   pandas, NumPy, Matplotlib
#   Sun'iy intellekt      PyTorch, TensorFlow, scikit-learn
#   Avtomatlashtirish     fayllar, Excel, veb-saytlardan ma'lumot yig'ish
#   Testlash              pytest, Selenium


# ------------------------------------------------------------
# 7) PIP VA KUTUBXONALAR
# ------------------------------------------------------------
# Python'ning kuchi tayyor kutubxonalarda. Ularni pip orqali o'rnatamiz:
#     pip install requests
# Kutubxonalar ombori - PyPI (pypi.org), unda yuz minglab paket bor.


# ------------------------------------------------------------
# 8) AFZALLIKLARI VA CHEKLOVLARI
# ------------------------------------------------------------
# Afzalliklari:
#   - o'rganish oson, kod qisqa va o'qiladigan
#   - jamoasi katta, savollarga javob topish oson
#   - ish bozorida talab yuqori (web, ma'lumotlar, AI)
#   - tez prototip yasash mumkin
# Cheklovlari:
#   - C, C++, Java kabi tillarga qaraganda sekinroq
#   - telefon ilovalari (iOS, Android) uchun asosiy til emas
#   - juda og'ir, tezlik muhim tizimlar uchun odatda boshqa til tanlanadi
# Ko'p masalada tezlik muhim emas, shuning uchun boshlovchi buni sezmaydi.


# ------------------------------------------------------------
# 9) KODNING QISMLARI (atamalar)
# ------------------------------------------------------------
# Quyidagi misolda hammasi bor. Fayl ishga tushirilsa, natija chiqadi.

# Bu IZOH. "#" dan keyingi qism Python uchun emas, odam uchun.

name = "Ali"            # O'ZGARUVCHI: qiymatni saqlaydigan nomli quti
age = 18                # QIYMAT: bu yerda 18 (butun son, int)

print("Salom")          # FUNKSIYA CHAQIRISH: print() tayyor buyruq
print(name, age)        # print ichidagi narsalar ARGUMENT deyiladi

total = age * 2         # IFODA: hisoblanadigan yozuv, natijasi total'ga tushadi
print("Ikki baravar:", total)

# Chekinish misoli (shartlarni keyinroq o'tamiz):
if age >= 18:
    print("Voyaga yetgan")   # 4 ta bo'shliq: shart ichidagi qator


# ------------------------------------------------------------
# 10) ASOSIY MA'LUMOT TURLARI
# ------------------------------------------------------------
#   int    butun son          18, -5, 0
#   float  kasr son           3.14, 0.5
#   str    matn               "Salom", "Ali"
# Tur qiymatning o'zidan aniqlanadi, alohida yozish shart emas.
print(type(18), type(3.14), type("Salom"))


# ------------------------------------------------------------
# 11) XATO NIMA? XAVFLIMI?
# ------------------------------------------------------------
# Xato dasturlashning oddiy qismi, hamma xato qiladi.
# Xato xabari "nima noto'g'ri" deb aytib turadi. Uni o'qing!
#
#   SyntaxError         yozuv xatosi (qavs, qo'shtirnoq yopilmagan)
#   NameError           mavjud bo'lmagan o'zgaruvchi ishlatildi
#   TypeError           mos kelmaydigan turlar (masalan 2026 - "2008")
#   ValueError          qiymat noto'g'ri (int("abc"))
#   ZeroDivisionError   nolga bo'lish


# ------------------------------------------------------------
# 12) PYTHON DZENI
# ------------------------------------------------------------
# Python yozish falsafasini ko'rish uchun terminalda yozing:   import this
# Ba'zi qoidalari: chiroyli xunukdan yaxshi, aniq yashirindan yaxshi,
# oddiy murakkabdan yaxshi, o'qilishi muhim.


# ------------------------------------------------------------
# 13) INTERAKTIV REJIM
# ------------------------------------------------------------
# Terminalda "python" (yoki "python3") deb yozsangiz, interaktiv rejim ochiladi.
# Har buyruq darhol bajariladi, tez sinash uchun qulay:
#     >>> 5 + 3
#     8
#     >>> print("Salom")
#     Salom
#     >>> exit()


# ------------------------------------------------------------
# 14) DASTURCHI YO'LI (Python bilan)
# ------------------------------------------------------------
#   1. Asoslar: o'zgaruvchi, turlar, amallar, input, print  (2-21-darslar)
#   2. Boshqaruv: if, for, while
#   3. Ma'lumot tuzilmalari: list, dict, tuple, set
#   4. Funksiyalar va modullar
#   5. Fayllar, xatolarni ushlash (try/except)
#   6. OOP (sinflar va obyektlar)
#   7. Yo'nalish tanlash: veb (Django), botlar, ma'lumotlar yoki AI
#   8. Loyiha qilish va GitHub'ga joylash


# ------------------------------------------------------------
# 15) QANDAY O'RGANISH KERAK
# ------------------------------------------------------------
#   1. Kodni o'qing va tushuning
#   2. O'zingiz yozing (ko'chirmang!)
#   3. Qiymatlarni o'zgartirib, natijaga qarang
#   4. Xato chiqsa, xabarni o'qing
#   5. Mashqlarni bajaring
# Kod yozish suzishga o'xshaydi: o'qib emas, qilib o'rganiladi.


# ------------------------------------------------------------
# TEKSHIRUV SAVOLLARI
# ------------------------------------------------------------
# 1) Python kodni qanday tartibda bajaradi?
# 2) int, float va str ga bittadan misol keltiring.
# 3) Python 2 va Python 3 dan qaysi birini o'rganish kerak? Nega?
# 4) Chekinish nima uchun muhim?
