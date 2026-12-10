# ============================================================
# QUIZ 1 | 10-SAVOL
# Topshiriq: foydalanuvchidan tug'ilgan yilini so'rang,
# taxminiy yoshini hisoblang (joriy yil 2026).
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) int() - matnni butun songa aylantirish
#   2) input() doim MATN qaytarishi
# ============================================================

# 1-QADAM: nega int() kerak?
# input() har doim matn (str) qaytaradi. Foydalanuvchi 2008 yozsa ham,
# bu son emas, "2008" matni. Matn bilan ayirish (-) ishlamaydi:
#   2026 - "2008"  ->  TypeError
# Shuning uchun int() bilan songa aylantiramiz.

# 2-QADAM: input + int bir qatorda
birth_year = int(input("Tug'ilgan yilingiz: "))

# 3-QADAM: hisoblaymiz
current_year = 2026
age = current_year - birth_year

# 4-QADAM: chiqaramiz
print("Taxminiy yosh:", age)
# 2008 kiritilsa -> Taxminiy yosh: 18
# "Taxminiy" deyilgan, chunki tug'ilgan oy hisobga olinmayapti.

# ------------------------------------------------------------
# QADAMMA-QADAM ko'rinishi (tushunish uchun)
# ------------------------------------------------------------
# text = input("Yil: ")     # "2008"   (str)
# year = int(text)          # 2008     (int)

# ------------------------------------------------------------
# KO'P UCHRAYDIGAN XATOLAR
# ------------------------------------------------------------
# birth_year = input(...)   -> int() unutilgan: TypeError
# int("abc")                -> ValueError (raqam bo'lmagan matn)
# age = birth_year - 2026   -> tartib teskari: manfiy natija

# ------------------------------------------------------------
# MASHQ
# ------------------------------------------------------------
# 1) Yilni 2026 ni o'zgaruvchi (current_year) qilib yozdik. Nega yaxshi?
# 2) Yoshni oyda ham chiqaring: age * 12
