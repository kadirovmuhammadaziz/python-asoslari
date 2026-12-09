# ============================================================
# QUIZ 1 | 2-SAVOL
# Topshiriq: Siz 21 yoshdasiz. Taxminan necha oy, hafta va kun
# yashaganingizni hisoblang va natijani chiqaring.
# Kabisa yillarini hisobga olmang.
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) arifmetik amallar:  *  (ko'paytirish)
#   2) o'zgaruvchi bilan hisoblash
#   3) natijani o'zgaruvchida saqlash va chiqarish
# ============================================================


# ------------------------------------------------------------
# 1-QADAM: masalani matematik tushunib olamiz
# ------------------------------------------------------------
# Kod yozishdan oldin savol: 1 yilda nechta oy, hafta, kun bor?
#   1 yil = 12 oy
#   1 yil = 52 hafta
#   1 yil = 365 kun   (kabisa yili hisobga olinmaydi)
# Demak: yosh * (shu son) = yashagan vaqt.


# ------------------------------------------------------------
# 2-QADAM: berilgan qiymatni o'zgaruvchiga saqlaymiz
# ------------------------------------------------------------
age = 21   # 21 sonini raqam sifatida alohida yozamiz.
           # Keyin yosh o'zgarsa, faqat shu qatorni almashtiramiz.


# ------------------------------------------------------------
# 3-QADAM: hisoblaymiz
# ------------------------------------------------------------
# "*" - ko'paytirish belgisi (matematikadagi × emas).
# Natijani yangi o'zgaruvchilarda saqlaymiz.
months = age * 12    # 21 * 12 = 252
weeks = age * 52     # 21 * 52 = 1092
days = age * 365     # 21 * 365 = 7665


# ------------------------------------------------------------
# 4-QADAM: natijani chiqaramiz
# ------------------------------------------------------------
print("Oy:", months)
print("Hafta:", weeks)
print("Kun:", days)
# Natija:
#   Oy: 252
#   Hafta: 1092
#   Kun: 7665


# ------------------------------------------------------------
# AMALLAR JADVALI (yodlab oling)
# ------------------------------------------------------------
#   +    qo'shish         5 + 2  -> 7
#   -    ayirish          5 - 2  -> 3
#   *    ko'paytirish     5 * 2  -> 10
#   /    bo'lish          5 / 2  -> 2.5
#   **   daraja           5 ** 2 -> 25


# ------------------------------------------------------------
# KO'P UCHRAYDIGAN XATOLAR
# ------------------------------------------------------------
# age = "21"       -> qo'shtirnoq bilan YOZMANG! Bu matn bo'lib qoladi,
#                     "21" * 12 esa 12 marta takrorlangan matn beradi.
# months = age x 12 -> ko'paytirish belgisi "x" emas, "*"
# print(Oy: months) -> matnni qo'shtirnoqqa olishni unutish


# ------------------------------------------------------------
# MASHQ (o'zingiz bajaring)
# ------------------------------------------------------------
# 1) age ni 30 ga o'zgartiring. Natija qanday o'zgaradi?
# 2) Yana bitta o'zgaruvchi qo'shing: hours (soat) = days * 24
