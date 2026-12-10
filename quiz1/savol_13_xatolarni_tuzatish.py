# ============================================================
# QUIZ 1 | 13-SAVOL
# Topshiriq: quyidagi dasturda bir nechta xato bor. Toping
# va tuzating.
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) SyntaxError - yozuv xatosi
#   2) xatoni qidirish usuli: qatorma-qator o'qish
# ============================================================

# ------------------------------------------------------------
# XATOLI KOD (bu qismni ishga tushirib bo'lmaydi)
# ------------------------------------------------------------
# name = input("Enter your name: ")
#
# age = input("Enter your age: )
#
# print("Name: " name)
#
# print("Age:", age
#
# print("Welcome", name)

# ------------------------------------------------------------
# TOPILGAN XATOLAR
# ------------------------------------------------------------
# 1) 2-qator: input("Enter your age: )
#    -> yopuvchi qo'shtirnoq (") unutilgan.
#       Python matn qayerda tugashini bilmaydi.
#
# 2) 3-qator: print("Name: " name)
#    -> matn bilan o'zgaruvchi orasida VERGUL yo'q.
#
# 3) 4-qator: print("Age:", age
#    -> yopuvchi qavs ")" unutilgan.

# ------------------------------------------------------------
# TUZATILGAN KOD
# ------------------------------------------------------------
name = input("Enter your name: ")
age = input("Enter your age: ")        # 1) qo'shtirnoq yopildi
print("Name:", name)                   # 2) vergul qo'yildi
print("Age:", age)                     # 3) qavs yopildi
print("Welcome", name)

# ------------------------------------------------------------
# XATONI QIDIRISH TARTIBI (boshqalarga o'rgatish uchun)
# ------------------------------------------------------------
# Har qatorda 3 narsani tekshiring:
#   1) Har ochilgan qo'shtirnoq yopilganmi?
#   2) Har ochilgan qavs yopilganmi?
#   3) print ichidagi bo'laklar vergul bilan ajratilganmi?
# Python xato xabarida qator raqamini ko'rsatadi. Avval o'sha qatorga,
# keyin undan OLDINGI qatorga qarang (xato ko'pincha oldingi qatorda bo'ladi).

# ------------------------------------------------------------
# MASHQ
# ------------------------------------------------------------
# Bu kodda xatoni toping:
#   city = input("Shahar: ")
#   print("Siz " city " shahridansiz")
