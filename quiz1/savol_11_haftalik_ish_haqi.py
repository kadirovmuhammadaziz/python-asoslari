# ============================================================
# QUIZ 1 | 11-SAVOL
# Topshiriq: foydalanuvchidan soatlik ish haqi va shu hafta
# ishlagan soatlarini so'rang. Haftalik ish haqini chiqaring.
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) float() - kasr sonlarni qabul qilish
#   2) int() va float() qachon qaysi biri
# ============================================================

# 1-QADAM: int yoki float?
# Soatlik haq 12.5 bo'lishi mumkin, ishlangan soat 37.5 bo'lishi mumkin.
# int() kasrni qabul qilmaydi (int("12.5") -> ValueError).
# Pul va vaqt kabi qiymatlar uchun float() xavfsizroq:
# u butun sonni ham (40), kasrni ham (12.5) qabul qiladi.
hourly_wage = float(input("Soatlik ish haqi: "))
hours_worked = float(input("Shu hafta ishlagan soatlar: "))

# 2-QADAM: formula
#   haftalik ish haqi = soatlik haq * ishlangan soat
weekly_salary = hourly_wage * hours_worked

# 3-QADAM: chiqaramiz
print("Haftalik ish haqi:", weekly_salary)
# 12.5 va 40 kiritilsa -> Haftalik ish haqi: 500.0

# ------------------------------------------------------------
# QOIDA: qaysi turni tanlaymiz?
# ------------------------------------------------------------
#   int()   -> yil, yosh, tovar soni (doim butun)
#   float() -> pul, uzunlik, vazn, harorat (kasr bo'lishi mumkin)
#   Ikkilansangiz -> float()

# ------------------------------------------------------------
# KO'P UCHRAYDIGAN XATOLAR
# ------------------------------------------------------------
# hourly_wage = input(...)   -> float() unutilgan: matnni ko'paytirib bo'lmaydi
# int(input(...))            -> 12.5 kiritilsa ValueError
# hours * wage ni "+" bilan yozish

# ------------------------------------------------------------
# MASHQ
# ------------------------------------------------------------
# 1) Oylik ish haqini ham chiqaring (4 hafta deb oling).
# 2) 40 soatdan ortiq ishlangan soat uchun qo'shimcha haq yo'q deb o'ylang, natijani tekshiring.
