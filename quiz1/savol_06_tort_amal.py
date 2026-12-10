# ============================================================
# QUIZ 1 | 6-SAVOL
# Topshiriq: berilgan ikkita son uchun yig'indi, ayirma,
# ko'paytma va bo'linmani hisoblang va konsolga chiqaring.
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) to'rtta asosiy amal:  +  -  *  /
#   2) print ichida to'g'ridan-to'g'ri hisoblash
#   3) natijani o'zgaruvchida saqlash bilan farqi
#   4) nolga bo'lish xatosi
# ============================================================


# ------------------------------------------------------------
# 1-QADAM: ikkita sonni saqlaymiz
# ------------------------------------------------------------
a = 20
b = 4


# ------------------------------------------------------------
# 2-QADAM: to'rtta amalni bajarib chiqaramiz
# ------------------------------------------------------------
# print ichida hisoblash mumkin: Python avval hisoblaydi,
# keyin natijani chiqaradi.
print("Yig'indi:", a + b)      # 20 + 4 = 24
print("Ayirma:", a - b)        # 20 - 4 = 16
print("Ko'paytma:", a * b)     # 20 * 4 = 80
print("Bo'linma:", a / b)      # 20 / 4 = 5.0  (bo'lishda natija doim float)


# ------------------------------------------------------------
# 2-USUL: natijani o'zgaruvchiga saqlab, keyin chiqarish
# ------------------------------------------------------------
# Natija keyinroq yana kerak bo'lsa, shunday yozgan qulay.
total = a + b
difference = a - b
product = a * b
quotient = a / b
print(total, difference, product, quotient)
# Natija: 24 16 80 5.0


# ------------------------------------------------------------
# ESLAB QOLING: tartib muhim (faqat ayirma va bo'lishda)
# ------------------------------------------------------------
#   a - b  ->  20 - 4 = 16
#   b - a  ->  4 - 20 = -16   (boshqa natija!)
#   a / b  ->  20 / 4 = 5.0
#   b / a  ->  4 / 20 = 0.2
# Qo'shish va ko'paytirishda tartib farq qilmaydi.


# ------------------------------------------------------------
# KO'P UCHRAYDIGAN XATOLAR
# ------------------------------------------------------------
# print("Yig'indi:" a + b)   -> matn va hisob orasida vergul yo'q
# print("Yig'indi: a + b")   -> hammasi qo'shtirnoq ichida: Python hisoblamaydi,
#                              "Yig'indi: a + b" matnini o'zini chiqaradi
# a / 0                      -> ZeroDivisionError: nolga bo'lib bo'lmaydi
# a x b                      -> ko'paytirish "*" bilan, "x" bilan emas


# ------------------------------------------------------------
# MASHQ (o'zingiz bajaring)
# ------------------------------------------------------------
# 1) a = 15, b = 6 qilib ko'ring. Hamma natijani avval qo'lda hisoblang.
# 2) b = 0 qilib bo'linmani ishga tushiring. Qanday xato chiqadi?
