# ============================================================
# DARS 19
# Topshiriq: do'kon mahsulot narxi va chegirma foizini beradi.
# Foydalanuvchidan ikkalasini so'rang va chegirmadan keyingi
# yakuniy narxni hisoblang.
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) foizni hisoblash
#   2) masalani qadamlarga bo'lish
#   3) ikki xil formula, bitta natija
# ============================================================

# 1-QADAM: foiz nima?
#   15% = 15 / 100 = 0.15
#   Narxning 15% i = narx * 15 / 100

# 2-QADAM: ma'lumotlarni olamiz
price = float(input("Narx: "))
discount = float(input("Chegirma (%): "))

# 3-QADAM: avval chegirma SUMMASINI topamiz
discount_amount = price * discount / 100   # 200 * 15 / 100 = 30.0

# 4-QADAM: narxdan ayiramiz
final_price = price - discount_amount      # 200 - 30 = 170.0

print("Yakuniy narx:", final_price)
# 200 va 15 kiritilsa -> Yakuniy narx: 170.0

# ------------------------------------------------------------
# QISQA USUL (natija bir xil)
# ------------------------------------------------------------
# final_price = price * (1 - discount / 100)
# 1 - 0.15 = 0.85  ->  narxning 85% i to'lanadi.
# Boshlovchi uchun birinchi usul tushunarliroq: har qadam ko'rinib turadi.

# ------------------------------------------------------------
# TEKSHIRISH
# ------------------------------------------------------------
# Yakuniy narx boshlang'ich narxdan KAM bo'lishi kerak.
# 0% chegirmada narx o'zgarmasligi kerak.
# 100% chegirmada narx 0 bo'lishi kerak.

# ------------------------------------------------------------
# KO'P UCHRAYDIGAN XATOLAR
# ------------------------------------------------------------
# price - discount           -> 15 ni to'g'ridan ayirdik (foiz emas, so'm bo'lib qoldi)
# price * discount / 100 ni yakuniy narx deb chiqarish -> bu chegirma SUMMASI
# discount / 100 ni qavssiz ishlatish: price * 1 - discount / 100 xato

# ------------------------------------------------------------
# MASHQ
# ------------------------------------------------------------
# 1) Chegirma summasini ham chiqaring: "Tejadingiz: ..."
# 2) 80 va 25% kiritib, natijani avval qo'lda hisoblang.
