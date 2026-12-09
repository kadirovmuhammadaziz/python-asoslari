# ============================================================
# QUIZ 1 | 3-SAVOL
# Topshiriq: radiusi 7 birlik bo'lgan doiraning yuzasini
# hisoblang va konsolga chiqaring.
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) formulani kodga o'girish
#   2) o'zgarmas qiymat (pi) ni o'zgaruvchida saqlash
#   3) **  - daraja olish
#   4) float - kasr son turi
# Hech qanday import kerak emas.
# ============================================================


# ------------------------------------------------------------
# 1-QADAM: formulani bilamiz
# ------------------------------------------------------------
# Doira yuzasi:  S = π * r²
#   π (pi) ≈ 3.14159
#   r      - radius
#   r²     - radiusning kvadrati (r * r)


# ------------------------------------------------------------
# 2-QADAM: kerakli qiymatlarni o'zgaruvchilarga yozamiz
# ------------------------------------------------------------
pi = 3.14159   # π sonini o'zimiz yozamiz. Bu float (kasr son).
r = 7          # radius


# ------------------------------------------------------------
# 3-QADAM: formulani kodga o'giramiz
# ------------------------------------------------------------
# r ** 2  -> r ning kvadrati (** daraja belgisi)
# Tartib: avval ** bajariladi, keyin *
area = pi * r ** 2


# ------------------------------------------------------------
# 4-QADAM: chiqaramiz
# ------------------------------------------------------------
print("Doira yuzasi:", area)
# Natija: Doira yuzasi: 153.93790999999998 (taxminan 153.94)
# Kasr qismidagi uzun raqamlar float'ning odatiy holati.


# ------------------------------------------------------------
# BONUS: chiroyli ko'rinish uchun yaxlitlash
# ------------------------------------------------------------
# round(son, nechta_raqam) - kasr qismini qisqartiradi
print("Yaxlitlangan:", round(area, 2))   # 153.94


# ------------------------------------------------------------
# KO'P UCHRAYDIGAN XATOLAR
# ------------------------------------------------------------
# area = pi * r * 2     -> "**" o'rniga "*": bu kvadrat emas, 2 ga ko'paytirish
# area = pi * (r ** 2)  -> bu ham to'g'ri, qavs ixtiyoriy
# pi ni yozmay ishlatish -> NameError: name 'pi' is not defined


# ------------------------------------------------------------
# MASHQ (o'zingiz bajaring)
# ------------------------------------------------------------
# 1) Radiusni 10 ga o'zgartiring. Yuza qancha bo'ladi?
# 2) Aylana uzunligini ham chiqaring: 2 * pi * r
