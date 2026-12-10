# ============================================================
# QUIZ 1 | 7-SAVOL
# Topshiriq: berilgan sonning kvadratini va kubini hisoblang
# va konsolga chiqaring.
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) daraja olish: **
#   2) kvadrat va kub nima
#   3) ** va * ning farqi
# ============================================================


# ------------------------------------------------------------
# 1-QADAM: ta'rifni bilamiz
# ------------------------------------------------------------
# Kvadrat = son o'zini o'ziga 1 marta ko'paytiriladi:  n * n
# Kub     = son 3 marta ko'paytiriladi:                n * n * n
#
# Python'da buni qisqa yozish uchun "**" (daraja) belgisi bor:
#   n ** 2   ->  n * n
#   n ** 3   ->  n * n * n


# ------------------------------------------------------------
# 2-QADAM: sonni saqlaymiz
# ------------------------------------------------------------
n = 5


# ------------------------------------------------------------
# 3-QADAM: hisoblab chiqaramiz
# ------------------------------------------------------------
print("Kvadrat:", n ** 2)   # 5 * 5     = 25
print("Kub:", n ** 3)       # 5 * 5 * 5 = 125


# ------------------------------------------------------------
# TEKSHIRISH: ** ni qo'lda yozilgan ko'paytirish bilan solishtiramiz
# ------------------------------------------------------------
print(n * n)        # 25  (n ** 2 bilan bir xil)
print(n * n * n)    # 125 (n ** 3 bilan bir xil)


# ------------------------------------------------------------
# ESLAB QOLING: ** va * ni adashtirmang
# ------------------------------------------------------------
#   n ** 2  ->  5 ** 2 = 25   (kvadrat)
#   n * 2   ->  5 * 2  = 10   (2 ga ko'paytirish)
# Natijalar har xil!


# ------------------------------------------------------------
# KO'P UCHRAYDIGAN XATOLAR
# ------------------------------------------------------------
# n ^ 2        -> Python'da "^" daraja emas (boshqa amal), natija noto'g'ri
# n x 2        -> daraja uchun "**"
# n ** 2 ni "n * 2" deb yozish -> kvadrat emas, 2 ga ko'paytirish


# ------------------------------------------------------------
# MASHQ (o'zingiz bajaring)
# ------------------------------------------------------------
# 1) n = 9 qilib ko'ring. Kvadrat va kubni avval qo'lda hisoblang.
# 2) To'rtinchi darajani ham chiqaring: n ** 4
