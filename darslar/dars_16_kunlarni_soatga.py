# ============================================================
# DARS 16
# Topshiriq: foydalanuvchidan necha kun yashaganini so'rang.
# Bu taxminan necha soat va daqiqaga teng ekanini hisoblang.
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) 4-darsdagi zanjir usulini input() bilan ishlatish
#   2) birliklarni aylantirish: kun -> soat -> daqiqa
# ============================================================

# 1-QADAM: bog'liqlik
#   1 kun  = 24 soat
#   1 soat = 60 daqiqa

# 2-QADAM: kunlarni so'raymiz (kasr bo'lishi mumkin, shuning uchun float)
days = float(input("Necha kun yashagansiz: "))

# 3-QADAM: zanjir bo'yicha hisoblaymiz
hours = days * 24        # kun -> soat
minutes = hours * 60     # soat -> daqiqa (tayyor "hours" dan foydalandik)

# 4-QADAM: chiqaramiz
print("Soat:", hours)
print("Daqiqa:", minutes)
# 1000 kiritilsa -> Soat: 24000.0, Daqiqa: 1440000.0

# ------------------------------------------------------------
# TEKSHIRISH USULI
# ------------------------------------------------------------
# Daqiqa > soat > kun bo'lishi kerak. Tartib buzilsa, formulada xato bor.

# ------------------------------------------------------------
# KO'P UCHRAYDIGAN XATOLAR
# ------------------------------------------------------------
# minutes = hours * 24      -> 24 emas, 60
# minutes = days * 60       -> avval soatga aylantirish kerak edi
# days = input(...)         -> float() unutilgan

# ------------------------------------------------------------
# MASHQ
# ------------------------------------------------------------
# 1) Soniyani ham chiqaring: seconds = minutes * 60
# 2) Natijani butun son qiling: int() bilan o'rang. Farqi nima?
