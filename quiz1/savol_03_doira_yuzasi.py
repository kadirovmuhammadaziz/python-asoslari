# ============================================================
# QUIZ 1 | 3-SAVOL
# Topshiriq: radiusi 7 birlik bo'lgan doiraning yuzasini
# hisoblang va konsolga chiqaring.
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) import        - tayyor modulni chaqirish
#   2) math.pi       - π soni (3.14159...)
#   3) **            - daraja olish
#   4) float         - kasr son turi
# ============================================================


# ------------------------------------------------------------
# 1-QADAM: formulani bilamiz
# ------------------------------------------------------------
# Doira yuzasi:  S = π * r²
#   π (pi) ≈ 3.14159...
#   r      - radius
#   r²     - radiusning kvadrati (r * r)


# ------------------------------------------------------------
# 2-QADAM: math modulini chaqiramiz
# ------------------------------------------------------------
# Python'da ko'p narsa tayyor "modul"larda turadi.
# math - matematika uchun modul. π ni o'zimiz yozmaymiz,
# Python'ning o'zidan olamiz (aniqroq bo'ladi).
# import har doim faylning ENG TEPASIDA yoziladi.
import math


# ------------------------------------------------------------
# 3-QADAM: radiusni saqlaymiz
# ------------------------------------------------------------
r = 7


# ------------------------------------------------------------
# 4-QADAM: formulani kodga o'giramiz
# ------------------------------------------------------------
# math.pi   -> math modulidagi π
# r ** 2    -> r ning kvadrati (** daraja belgisi)
# Tartib: avval ** bajariladi, keyin *
area = math.pi * r ** 2


# ------------------------------------------------------------
# 5-QADAM: chiqaramiz
# ------------------------------------------------------------
print("Doira yuzasi:", area)
# Natija: Doira yuzasi: 153.93804002589985
# Bu float (kasr son) - kasr qismi ko'p raqamli bo'ladi.


# ------------------------------------------------------------
# BONUS: chiroyli ko'rinish uchun yaxlitlash
# ------------------------------------------------------------
# round(son, nechta_raqam) - kasr qismini qisqartiradi
print("Yaxlitlangan:", round(area, 2))   # 153.94


# ------------------------------------------------------------
# KO'P UCHRAYDIGAN XATOLAR
# ------------------------------------------------------------
# area = pi * r ** 2        -> "math." yozilmagan: NameError
# (import math unutilgan)   -> NameError: name 'math' is not defined
# area = math.pi * r * 2    -> "**" o'rniga "*" : bu kvadrat emas, 2 ga ko'paytirish
# area = math.pi * (r ** 2) -> bu ham to'g'ri, qavs ixtiyoriy


# ------------------------------------------------------------
# MASHQ (o'zingiz bajaring)
# ------------------------------------------------------------
# 1) Radiusni 10 ga o'zgartiring. Yuza qancha bo'ladi?
# 2) Aylana uzunligini ham chiqaring: 2 * math.pi * r
