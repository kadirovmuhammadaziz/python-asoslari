# ============================================================
# QUIZ 1 | 4-SAVOL
# Topshiriq: yoshingizni taxminan oy, kun, soat va daqiqalarda
# hisoblang. Kabisa yillarini hisobga olmang.
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) birliklarni ketma-ket aylantirish (zanjir usuli)
#   2) oldingi natijani keyingi hisobda ishlatish
#   3) katta sonlar bilan ishlash
# ============================================================


# ------------------------------------------------------------
# 1-QADAM: birliklar o'rtasidagi bog'liqlikni yozib olamiz
# ------------------------------------------------------------
#   1 yil  = 12 oy
#   1 yil  = 365 kun   (kabisa yili hisobga olinmaydi)
#   1 kun  = 24 soat
#   1 soat = 60 daqiqa
#
# Zanjir:  yil -> kun -> soat -> daqiqa
# Har bosqichda oldingi natijani keyingisiga ko'paytiramiz.


# ------------------------------------------------------------
# 2-QADAM: yoshni saqlaymiz
# ------------------------------------------------------------
age = 18


# ------------------------------------------------------------
# 3-QADAM: zanjir bo'yicha hisoblaymiz
# ------------------------------------------------------------
months = age * 12        # yil -> oy:       18 * 12      = 216
days = age * 365         # yil -> kun:      18 * 365     = 6570
hours = days * 24        # kun -> soat:     6570 * 24    = 157680
minutes = hours * 60     # soat -> daqiqa:  157680 * 60  = 9460800

# E'tibor bering: hours ni hisoblashda yoshni emas, tayyor "days" ni
# ishlatdik. Shunda har bir qadam oldingisiga tayanadi va xato kam bo'ladi.


# ------------------------------------------------------------
# 4-QADAM: chiqaramiz
# ------------------------------------------------------------
print("Oy:", months)
print("Kun:", days)
print("Soat:", hours)
print("Daqiqa:", minutes)
# Natija:
#   Oy: 216
#   Kun: 6570
#   Soat: 157680
#   Daqiqa: 9460800


# ------------------------------------------------------------
# TEKSHIRISH USULI
# ------------------------------------------------------------
# Natija mantiqan to'g'rimi?
#   - Daqiqa soatdan ko'p bo'lishi kerak  (9460800 > 157680)
#   - Soat kundan ko'p bo'lishi kerak     (157680 > 6570)
#   - Kun oydan ko'p bo'lishi kerak       (6570 > 216)
# Agar tartib buzilsa, formulada xato bor.


# ------------------------------------------------------------
# KO'P UCHRAYDIGAN XATOLAR
# ------------------------------------------------------------
# minutes = hours * 24   -> 24 emas, 60 (1 soatda 60 daqiqa)
# hours = age * 24       -> yoshni to'g'ridan 24 ga ko'paytirib bo'lmaydi,
#                           avval kunga aylantirish kerak
# days = age * 356       -> raqamni adashtirish (365 bo'lishi kerak)


# ------------------------------------------------------------
# MASHQ (o'zingiz bajaring)
# ------------------------------------------------------------
# 1) age ni o'z yoshingizga o'zgartirib ko'ring.
# 2) Yana bitta birlik qo'shing: seconds (soniya) = minutes * 60
