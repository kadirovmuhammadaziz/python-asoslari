# ============================================================
# QUIZ 1 | 14-SAVOL
# Topshiriq: foydalanuvchidan ikkita son so'rang va ularning
# o'rtacha qiymatini chiqaring.
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) 5-savol (o'rtacha) + 10-savol (input) ni birlashtirish
#   2) float() bilan kasr sonlarni qabul qilish
# ============================================================

# 1-QADAM: ikkita sonni so'raymiz
# Son kasr bo'lishi mumkin (masalan 7.5), shuning uchun float().
a = float(input("Birinchi son: "))
b = float(input("Ikkinchi son: "))

# 2-QADAM: o'rtacha = yig'indi / sonlar soni
# QAVS shart: (a + b) birinchi bajarilsin.
average = (a + b) / 2

# 3-QADAM: chiqaramiz
print("O'rtacha:", average)
# 10 va 15 kiritilsa -> O'rtacha: 12.5

# ------------------------------------------------------------
# KO'P UCHRAYDIGAN XATOLAR
# ------------------------------------------------------------
# a + b / 2              -> qavs yo'q: faqat b ga bo'linadi
# (a + b) / 3            -> ikki son bor, 2 ga bo'lamiz
# a = input(...)         -> float() unutilgan: matn + matn = ulanib ketadi ("1015")

# ------------------------------------------------------------
# MASHQ
# ------------------------------------------------------------
# 1) Uchta son uchun o'rtachani yozing (3 ga bo'lasiz).
# 2) 5-savol bilan solishtiring: u yerda sonlar kodning ichida berilgan,
#    bu yerda foydalanuvchi kiritadi. Farqi nima?
