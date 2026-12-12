# ============================================================
# DARS 16
# Topshiriq: foydalanuvchidan to'g'ri to'rtburchak shaklidagi
# qutining uzunligi, eni va balandligini so'rang. Hajmini
# hisoblang va chiqaring.
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) uchta input() ketma-ket ishlatish
#   2) hajm formulasi
#   3) 9-dars (yuza) va 15-dars (input) ni birlashtirish
# ============================================================

# 1-QADAM: formula
#   Hajm = uzunlik * en * balandlik
#   (9-darsdagi yuza = uzunlik * en edi, endi balandlik qo'shildi)

# 2-QADAM: uchta qiymatni so'raymiz
# O'lchamlar kasr bo'lishi mumkin (masalan 2.5 metr), shuning uchun float().
length = float(input("Uzunlik: "))
width = float(input("En: "))
height = float(input("Balandlik: "))

# 3-QADAM: hisoblaymiz
volume = length * width * height

# 4-QADAM: chiqaramiz
print("Hajm:", volume)
# 5, 4, 3 kiritilsa -> Hajm: 60.0
# Natija "60.0" chiqadi: float() ishlatganimiz uchun.

# ------------------------------------------------------------
# KO'P UCHRAYDIGAN XATOLAR
# ------------------------------------------------------------
# length + width + height   -> hajm yig'indi emas, KO'PAYTMA
# length = input(...)       -> float() unutilgan: matnni ko'paytirib bo'lmaydi
# o'zgaruvchi nomlarini adashtirish (heigth, hieght)

# ------------------------------------------------------------
# MASHQ
# ------------------------------------------------------------
# 1) Qutining to'liq sirt yuzasini ham chiqaring:
#    2 * (length * width + length * height + width * height)
# 2) Kub uchun (barcha tomonlar teng) hajmni 8-dars bilan solishtiring.
