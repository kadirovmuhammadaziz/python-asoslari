# ============================================================
# DARS 2
# Topshiriq: ismingiz va yoshingizni konsolga chiqaring.
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) print()      - ekranga nimadir chiqarish
#   2) o'zgaruvchi  - qiymatni saqlaydigan "quti"
#   3) str va int   - matn va son turlari
#   4) o'zgaruvchi haqida batafsil (nom qoidalari, snake_case / camelCase /
#      PascalCase uslublari, qiymatni o'zgartirish)
# ============================================================


# ------------------------------------------------------------
# 1-USUL: to'g'ridan-to'g'ri yozish (eng oddiy)
# ------------------------------------------------------------
# Matn (str) har doim qo'shtirnoq ichida yoziladi: "Muhammadaziz"
# Son (int) qo'shtirnoqsiz yoziladi: 18
# Vergul ikkalasini ajratadi va Python orasiga bo'sh joy qo'yadi.
print("Muhammadaziz", 18)
# Natija: Muhammadaziz 18


# ------------------------------------------------------------
# 2-USUL: o'zgaruvchilar bilan (to'g'ri usul)
# ------------------------------------------------------------
# O'zgaruvchi - qiymatni saqlaydigan, nomi bor quti.
# "=" belgisi "teng" emas, "o'ngdagini chapdagi qutiga saqla" degani.
name = "Muhammadaziz"   # name qutisida matn turibdi (str)
age = 18                # age qutisida butun son turibdi (int)

# Endi qiymatlarni qayta yozmaymiz, qutilar nomini beramiz.
# Foydasi: ism o'zgarsa, faqat BIR joyni o'zgartiramiz.
print(name, age)
# Natija: Muhammadaziz 18


# ------------------------------------------------------------
# TURNI TEKSHIRISH: type()
# ------------------------------------------------------------
print(type(name))   # <class 'str'>  -> matn
print(type(age))    # <class 'int'>  -> butun son


# ============================================================
# O'ZGARUVCHI HAQIDA BATAFSIL
# ============================================================

# ------------------------------------------------------------
# O'ZGARUVCHI NIMA?
# ------------------------------------------------------------
# O'zgaruvchi - qiymat saqlaydigan NOMLI QUTI.
# Qiymatni bir marta yozib, keyin nomi bilan ishlatamiz.
name = "Ali"        # "name" qutisiga "Ali" matnini soldik
age = 18            # "age" qutisiga 18 sonini soldik
print(name)         # Ali
print(age + 1)      # 19  (qutidagi qiymat bilan hisoblash mumkin)

# NEGA KERAK? Qiymatni har safar qayta yozmaymiz.
# O'zgarsa, faqat BIR joyni o'zgartiramiz:
price = 200
print(price * 2)    # 400
print(price * 3)    # 600
# narx o'zgarsa, faqat "price = 200" qatorini o'zgartirasiz.


# ------------------------------------------------------------
# QANDAY YARATILADI?
# ------------------------------------------------------------
#   nom = qiymat
# "=" bu "teng" emas, "o'ngdagini chapdagi qutiga SAQLA" degani.
# Alohida e'lon qilish shart emas: yozgan zahoti yaratiladi.
# Turini yozmaymiz: Python qiymatdan o'zi aniqlaydi.
#   18       -> int (butun son)
#   3.5      -> float (kasr son)
#   "Ali"    -> str (matn)
print(type(age), type(3.5), type(name))


# ------------------------------------------------------------
# NOM QO'YISH QOIDALARI
# ------------------------------------------------------------
#   TO'G'RI                 XATO            SABABI
#   age                     1age            raqam bilan boshlanmaydi
#   first_name              first name      bo'shliq bo'lmaydi
#   total_price             total-price     "-" emas, "_" ishlatiladi
#   age va Age              -               HAR XIL o'zgaruvchi (katta-kichik harf muhim)
#
# Yaxshi nom ma'noli bo'ladi: "x" o'rniga "price", "a" o'rniga "age".
# Odat bo'yicha nomlar kichik harfda, so'zlar "_" bilan ajratiladi.


# ------------------------------------------------------------
# NOMLASH USLUBLARI (3 ta asosiy qoida)
# ------------------------------------------------------------
# Nom bir nechta so'zdan iborat bo'lsa, so'zlarni ajratish uchun
# dasturchilar uchta uslubdan foydalanadi:
#
# 1) snake_case  - kichik harflar, so'zlar "_" bilan ajratiladi
#      first_name, total_price, user_age
#      Ilon (snake) yerda yotganidek, pastki chiziq "yotadi".
#
# 2) camelCase   - birinchi so'z kichik, keyingi so'zlar BOSH harf bilan
#      firstName, totalPrice, userAge
#      Katta harflar tuyaning (camel) o'rkachiga o'xshaydi.
#
# 3) PascalCase  - har bir so'z BOSH harf bilan
#      FirstName, TotalPrice, UserAge
#
# PYTHONDA QAYSI BIRI?
#   - o'zgaruvchi va funksiya nomlari  ->  snake_case   (Python standarti, PEP 8)
#   - sinf (class) nomlari             ->  PascalCase   (sinflarni keyinroq o'tamiz)
#   - camelCase Pythonda ishlaydi, lekin Python kodida odat emas.
#     JavaScript, Java kabi tillarda camelCase keng qo'llanadi.
#
# Uchalasi ham xatosiz ishlaydi, lekin Python dasturchisi sifatida
# o'zgaruvchilarni snake_case bilan yozing:
first_name = "Ali"        # snake_case  (Python uchun TO'G'RI uslub)
firstName = "Ali"         # camelCase   (ishlaydi, Pythonda odat emas)
FirstName = "Ali"         # PascalCase  (odatda sinf nomlari uchun)
print(first_name, firstName, FirstName)

# BONUS: o'zgarmas qiymatlar (konstanta) KATTA_HARFLAR bilan yoziladi:
PI = 3.14159              # UPPER_SNAKE_CASE: "bu qiymat o'zgarmasligi kerak"
#
# Eslatma: bu uchta nom bir-biridan farq qiladi (harf katta-kichikligi muhim),
# shuning uchun bitta dasturda bir xil uslubga amal qiling.


# ------------------------------------------------------------
# QIYMATNI O'ZGARTIRISH
# ------------------------------------------------------------
# Nomi "o'zgaruvchi", chunki qiymati o'zgarishi mumkin.
# Yangi qiymat eskisining USTIGA YOZILADI:
number = 10
number = 25
print(number)       # 25  (10 yo'qoldi)

# Eski qiymatdan hisoblab, yangisini saqlash:
score = 10
score = score + 5   # avval o'ng tomon hisoblanadi (15), keyin saqlanadi
print(score)        # 15


# ------------------------------------------------------------
# TEKSHIRUV SAVOLLARI (o'zgaruvchi)
# ------------------------------------------------------------
# 1) x = 5, keyin x = x * 2 yozsak, x nechchi bo'ladi?
# 2) 2name = "Ali" nega xato?
# 3) age = 18 va age == 18 ning farqi nima? (22-darsda ko'ramiz)
# 4) user_name, userName, UserName: qaysi biri qaysi uslub?
#    Pythonda o'zgaruvchi uchun qaysi biri to'g'ri?
#
# Javoblar: 1) 10   2) nom raqam bilan boshlanmaydi
#           3) "=" saqlaydi, "==" tenglikni tekshiradi
#           4) snake_case, camelCase, PascalCase; Pythonda snake_case

# ------------------------------------------------------------
# KO'P UCHRAYDIGAN XATOLAR
# ------------------------------------------------------------
# print("Salom)          -> qo'shtirnoq yopilmagan
# print("Ali" 20)        -> orada vergul yo'q
# Print("Salom")         -> "Print" emas, "print" (kichik harf)
# print "Salom"          -> qavs yo'q


# ------------------------------------------------------------
# MASHQ (o'zingiz bajaring)
# ------------------------------------------------------------
# 1) name va age ga o'zingizning ma'lumotingizni yozing.
# 2) print ichida orasini ":" qilib chiqaring.
#    Masalan:  Ism: Ali, Yosh: 20
