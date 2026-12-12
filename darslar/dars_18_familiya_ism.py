# ============================================================
# DARS 18
# Topshiriq: foydalanuvchidan ism va familiyasini so'rang,
# so'ng quyidagi formatda chiqaring:
#   Familiya, Ism      (masalan: Turgunov, Aziz)
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) f-string'da o'zgaruvchilar TARTIBINI almashtirish
#   2) formatdagi vergul va bo'shliqni aniq yozish
# ============================================================

# 1-QADAM: ikkita matn olamiz (10-darsdagidek)
first_name = input("Ismingiz: ")
last_name = input("Familiyangiz: ")

# 2-QADAM: tartibni almashtirib chiqaramiz
# 10-darsda:  {first_name} {last_name}
# Bu yerda: avval familiya, keyin vergul, bo'shliq, keyin ism.
print(f"{last_name}, {first_name}")
# Aziz, Turgunov kiritilsa -> Turgunov, Aziz

# ------------------------------------------------------------
# FORMAT TAFSILOTLARI
# ------------------------------------------------------------
# f"{last_name}, {first_name}"
#            ^^ vergul va bitta bo'shliq matn ichida yoziladi.
# Ular ham chiqadi, chunki f-string ichidagi hamma narsa chiqadi.

# ------------------------------------------------------------
# BOSHQA USUL (qo'shish bilan, + matnlarni ulaydi)
# ------------------------------------------------------------
# print(last_name + ", " + first_name)
# Natija bir xil. f-string qisqaroq va o'qilishi oson.

# ------------------------------------------------------------
# KO'P UCHRAYDIGAN XATOLAR
# ------------------------------------------------------------
# print(f"{first_name}, {last_name}")  -> tartib teskari
# print(f"{last_name},{first_name}")   -> vergul'dan keyin bo'shliq yo'q
# print("{last_name}, {first_name}")   -> "f" yo'q: {} so'zma-so'z chiqadi

# ------------------------------------------------------------
# MASHQ
# ------------------------------------------------------------
# 1) Format: "Ism: Aziz | Familiya: Turgunov"
# 2) Ismni BOSH HARFDA chiqaring: first_name.upper()
