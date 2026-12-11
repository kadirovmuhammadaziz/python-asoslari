# ============================================================
# DARS 20
# Topshiriq: foydalanuvchidan doira radiusini so'rang.
# Uning yuzasi va aylana uzunligini hisoblang.
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) 3-darsni (doira yuzasi) input() bilan birlashtirish
#   2) bitta formuladan ikkinchisiga o'tish
# ============================================================

# 1-QADAM: formulalar
#   Yuza            = π * r²
#   Aylana uzunligi = 2 * π * r

# 2-QADAM: π va radius
pi = 3.14159                        # 3-darsdagidek, importsiz
r = float(input("Radius: "))        # kasr bo'lishi mumkin

# 3-QADAM: hisoblaymiz
area = pi * r ** 2                  # r ** 2 = r * r
circumference = 2 * pi * r

# 4-QADAM: chiqaramiz
print("Yuza:", area)
print("Aylana uzunligi:", circumference)
# 5 kiritilsa -> Yuza: 78.53975, Aylana uzunligi: 31.4159

# ------------------------------------------------------------
# FARQI
# ------------------------------------------------------------
# Yuza        -> r ** 2 bor (o'lchami "birlik kvadrat")
# Uzunlik     -> r ** 2 yo'q, oddiy ko'paytma (o'lchami "birlik")
# Bu ikki formulani adashtirmang.

# ------------------------------------------------------------
# KO'P UCHRAYDIGAN XATOLAR
# ------------------------------------------------------------
# area = pi * r * 2          -> "**" o'rniga "*": kvadrat emas
# circumference = pi * r ** 2 -> bu yuza formulasi
# r = input(...)             -> float() unutilgan

# ------------------------------------------------------------
# MASHQ
# ------------------------------------------------------------
# 1) Diametrni ham chiqaring: 2 * r
# 2) round(area, 2) bilan natijani 2 xona qilib chiqaring.
