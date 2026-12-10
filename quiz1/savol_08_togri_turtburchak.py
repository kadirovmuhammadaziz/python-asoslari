# ============================================================
# QUIZ 1 | 8-SAVOL
# Topshiriq: to'g'ri to'rtburchakning uzunligi 12, eni 8.
# Uning perimetri va yuzasini hisoblang va chiqaring.
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) geometrik formulalarni kodga o'girish
#   2) qavs bilan amallar tartibini boshqarish
# ============================================================

# 1-QADAM: formulalar
#   Perimetr = 2 * (uzunlik + en)    -> barcha tomonlar yig'indisi
#   Yuza     = uzunlik * en

# 2-QADAM: qiymatlarni saqlaymiz
length = 12   # uzunlik
width = 8     # en

# 3-QADAM: hisoblaymiz
perimeter = 2 * (length + width)   # QAVS shart: avval yig'indi, keyin 2 ga ko'paytirish
area = length * width

# 4-QADAM: chiqaramiz
print("Perimetr:", perimeter)   # 40
print("Yuza:", area)            # 96

# ------------------------------------------------------------
# KO'P UCHRAYDIGAN XATOLAR
# ------------------------------------------------------------
# 2 * length + width     -> qavs yo'q: 24 + 8 = 32 (noto'g'ri)
# perimeter ni yuza deb adashtirish
# length * width * 2     -> bu yuza emas, yuzaning ikkilangani

# ------------------------------------------------------------
# MASHQ
# ------------------------------------------------------------
# 1) Uzunlikni 15, enni 10 qiling. Natijani avval qo'lda hisoblang.
# 2) Kvadratning perimetri va yuzasini chiqaring (tomoni 6).
