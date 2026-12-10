# ============================================================
# QUIZ 1 | 12-SAVOL
# Topshiriq: number nomli o'zgaruvchi yarating, qiymati 10.
# Chiqaring. Keyin unga 25 bering va yana chiqaring.
# Asl 10 qiymatiga nima bo'ldi?
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) o'zgaruvchiga qayta qiymat berish
#   2) eski qiymat yo'qolishi (ustiga yozilish)
# ============================================================

number = 10
print(number)    # 10

number = 25      # YANGI qiymat beramiz
print(number)    # 25

# ------------------------------------------------------------
# JAVOB
# ------------------------------------------------------------
# Asl 10 qiymati YO'QOLDI.
# O'zgaruvchi bitta qiymatni saqlaydigan quti.
# Unga yangi qiymat solinsa, eskisi o'chadi (ustiga yoziladi).
# Endi "number" ichida faqat 25 bor.

# ------------------------------------------------------------
# QIZIQARLI: eski qiymatdan foydalanib yangisini hisoblash
# ------------------------------------------------------------
number = 10
number = number + 5   # avval o'ng tomon hisoblanadi: 10 + 5 = 15
print(number)         # 15
# Bu yerda "=" tenglik emas, "saqla" degani.

# Qisqa yozuv:
number += 5           # number = number + 5 bilan bir xil
print(number)         # 20

# ------------------------------------------------------------
# ESLATMA: eski qiymatni saqlab qolish kerak bo'lsa
# ------------------------------------------------------------
old_number = 10
new_number = 25
print(old_number, new_number)   # 10 25 (ikkalasi ham saqlanadi)

# ------------------------------------------------------------
# MASHQ
# ------------------------------------------------------------
# 1) x = 3; x = x * 2; x = x + 1 ketma-ket yozing. x oxirida nechchi? Avval o'ylang.
# 2) Ikki o'zgaruvchi a = 1, b = 2 ni "almashtirib" chiqaring (a=2, b=1)
#    Maslahat: uchinchi o'zgaruvchi kerak bo'ladi.
