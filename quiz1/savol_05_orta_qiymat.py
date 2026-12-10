# ============================================================
# QUIZ 1 | 5-SAVOL
# Topshiriq: berilgan to'rtta butun sonning o'rtacha qiymatini
# hisoblang va float ko'rinishida chiqaring.
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) o'rtacha qiymat formulasi
#   2) QAVS - amallar tartibini boshqarish
#   3) "/" bo'lish - natija doim float
#   4) bir qatorda bir nechta o'zgaruvchi yaratish
# ============================================================


# ------------------------------------------------------------
# 1-QADAM: formulani bilamiz
# ------------------------------------------------------------
# O'rtacha = (barcha sonlar yig'indisi) / (sonlar soni)
# Bizda 4 ta son bor, demak 4 ga bo'lamiz.


# ------------------------------------------------------------
# 2-QADAM: to'rtta sonni saqlaymiz
# ------------------------------------------------------------
a = 4
b = 7
c = 10
d = 3

# Qisqaroq yozuv (natija o'sha, bir qatorda):
# a, b, c, d = 4, 7, 10, 3


# ------------------------------------------------------------
# 3-QADAM: hisoblaymiz  (ENG MUHIM JOYI)
# ------------------------------------------------------------
# Python matematikadagi tartibni saqlaydi:
# avval * va /, keyin + va -.
#
# TO'G'RI:   (a + b + c + d) / 4   -> avval yig'indi (qavs ichi), keyin bo'lish
# XATO:       a + b + c + d / 4    -> faqat d bo'linadi: 4 + 7 + 10 + 0.75
#
# Qavs "bu qismni birinchi hisobla" degani.
average = (a + b + c + d) / 4   # (4 + 7 + 10 + 3) / 4 = 24 / 4 = 6.0


# ------------------------------------------------------------
# 4-QADAM: chiqaramiz
# ------------------------------------------------------------
print("O'rtacha:", average)
# Natija: O'rtacha: 6.0
# "6.0" - float. Python'da "/" butun sonlarni bo'lganda ham
# natijani HAR DOIM float qiladi, shuning uchun alohida float()
# yozish shart emas.


# ------------------------------------------------------------
# TURNI TEKSHIRISH
# ------------------------------------------------------------
print(type(average))   # <class 'float'>


# ------------------------------------------------------------
# KO'P UCHRAYDIGAN XATOLAR
# ------------------------------------------------------------
# a + b + c + d / 4      -> qavs unutilgan: noto'g'ri natija (21.75)
# (a + b + c + d) / 3    -> 4 ta son bor, 3 ga bo'lib yuborish
# (a + b + c + d) // 4   -> "//" butun qismini beradi (6), float emas
# (a + b + c + d) / 4.0  -> to'g'ri, lekin 4 yetarli


# ------------------------------------------------------------
# MASHQ (o'zingiz bajaring)
# ------------------------------------------------------------
# 1) Sonlarni 5, 8, 2, 9 ga o'zgartiring. O'rtacha qancha? Avval qo'lda hisoblang.
# 2) Qavsni olib tashlang va natija qanday o'zgarishini ko'ring.
