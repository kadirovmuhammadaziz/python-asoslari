# ============================================================
# QUIZ 1 | 1-SAVOL
# Topshiriq: ismingiz va yoshingizni konsolga chiqaring.
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) print()      - ekranga nimadir chiqarish
#   2) o'zgaruvchi  - qiymatni saqlaydigan "quti"
#   3) str va int   - matn va son turlari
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
