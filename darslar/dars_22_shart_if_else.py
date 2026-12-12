# ============================================================
# DARS 22: SHART (if / else)
# ------------------------------------------------------------
# Hozirgacha kodimiz yuqoridan pastga, hamma qatorni bajardi.
# Endi dastur QAROR qabul qilishni o'rganadi: shart to'g'ri
# bo'lsa bitta ishni, bo'lmasa boshqasini bajaradi.
#
# Bu darsda o'rganamiz:
#   1) taqqoslash amallari  (>, <, >=, <=, ==, !=)
#   2) True va False (bool turi)
#   3) if / else
#   4) CHEKINISH (indent) - Python uchun juda muhim
# ============================================================


# ------------------------------------------------------------
# 1-QADAM: taqqoslash amallari
# ------------------------------------------------------------
# Taqqoslash natijasi har doim True (to'g'ri) yoki False (noto'g'ri).
#
#   >    katta            5 > 3     -> True
#   <    kichik           5 < 3     -> False
#   >=   katta yoki teng  5 >= 5    -> True
#   <=   kichik yoki teng 4 <= 3    -> False
#   ==   teng             5 == 5    -> True
#   !=   teng emas        5 != 3    -> True
#
# MUHIM: "=" - qiymat saqlash (age = 18).
#        "==" - tenglikni TEKSHIRISH (age == 18).
print(5 > 3)       # True
print(5 == 3)      # False
print(type(True))  # <class 'bool'>  (bool - yangi tur: True yoki False)


# ------------------------------------------------------------
# 2-QADAM: if
# ------------------------------------------------------------
# Sintaksis:
#   if shart:
#       shart to'g'ri bo'lsa bajariladigan qator
#
# DIQQAT:
#   - shartdan keyin ikki nuqta ":" shart
#   - ichidagi qatorlar 4 ta bo'shliq bilan CHEKINTIRILADI
age = int(input("Yoshingiz: "))

if age >= 18:
    print("Siz voyaga yetgansiz")


# ------------------------------------------------------------
# 3-QADAM: else (aks holda)
# ------------------------------------------------------------
# else shart noto'g'ri bo'lganda ishlaydi. Unda shart yozilmaydi.
if age >= 18:
    print("Kirish mumkin")
else:
    print("Kirish mumkin emas")
# 20 kiritilsa -> Kirish mumkin
# 15 kiritilsa -> Kirish mumkin emas


# ------------------------------------------------------------
# 4-QADAM: juft yoki toq? (% qoldiq amali)
# ------------------------------------------------------------
# "%" bo'lishdagi QOLDIQNI beradi:  7 % 2 = 1,  8 % 2 = 0
# Son 2 ga qoldiqsiz bo'linsa, u juft.
number = int(input("Son kiriting: "))

if number % 2 == 0:
    print("Juft son")
else:
    print("Toq son")


# ------------------------------------------------------------
# KO'P UCHRAYDIGAN XATOLAR
# ------------------------------------------------------------
# if age = 18:          -> "=" emas, "==" kerak (SyntaxError)
# if age >= 18          -> ":" unutilgan (SyntaxError)
# if age >= 18:
# print("Salom")         -> chekinish yo'q (IndentationError)
# else age < 18:         -> else'da shart yozilmaydi
# age = input(...)       -> int() unutilgan: matnni songa solishtirib bo'lmaydi (TypeError)


# ------------------------------------------------------------
# TEKSHIRUV SAVOLLARI
# ------------------------------------------------------------
# 1) "=" va "==" ning farqi nima?
# 2) 10 % 3 nechchi? 12 % 4 nechchi?
# 3) if/else ichidagi qatorlar nega chekintiriladi?
#
# MASHQ
# 1) Son musbatmi, manfiymi yoki nolmi? (hozircha faqat musbat/boshqa deb yozing)
# 2) Parol "1234" ga teng bo'lsa "Xush kelibsiz", aks holda "Noto'g'ri parol" chiqaring.
