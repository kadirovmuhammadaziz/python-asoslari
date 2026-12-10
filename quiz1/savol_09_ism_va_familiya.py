# ============================================================
# QUIZ 1 | 9-SAVOL
# Topshiriq: foydalanuvchidan ism va familiyasini so'rang,
# ikkita o'zgaruvchida saqlang va quyidagicha chiqaring:
#   Hello, John Smith!
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) input()   - foydalanuvchidan ma'lumot olish
#   2) f-string  - matn ichiga o'zgaruvchi qo'yish
# ============================================================

# 1-QADAM: input()
# input("savol") ekranga savolni chiqaradi, foydalanuvchi yozib
# Enter bossa, yozgan narsasini MATN (str) sifatida qaytaradi.
# Uni o'zgaruvchiga saqlaymiz.
first_name = input("Ismingiz: ")
last_name = input("Familiyangiz: ")

# 2-QADAM: f-string bilan chiqarish
# Qo'shtirnoq oldiga "f" yoziladi.
# {} ichiga o'zgaruvchi nomi qo'yiladi, Python uni qiymatiga almashtiradi.
print(f"Hello, {first_name} {last_name}!")
# Kiritilsa: John, Smith  ->  Hello, John Smith!

# ------------------------------------------------------------
# BOSHQA USUL (vergul bilan)
# ------------------------------------------------------------
# print("Hello,", first_name, last_name + "!")
# f-string qulayroq va o'qilishi oson, shuning uchun shuni afzal ko'ring.

# ------------------------------------------------------------
# KO'P UCHRAYDIGAN XATOLAR
# ------------------------------------------------------------
# print("Hello, {first_name}")   -> "f" yo'q: {first_name} so'zma-so'z chiqadi
# print(f"Hello, first_name")     -> {} yo'q: o'zgaruvchi qiymati o'rniga nomi chiqadi
# print(f"Hello, {first_name} {last_name}")  -> oxirida "!" unutilgan

# ------------------------------------------------------------
# MASHQ
# ------------------------------------------------------------
# 1) Format o'zgartiring: "Salom, Ali Valiyev! Xush kelibsiz."
# 2) Uchinchi input qo'shing: yosh. Chiqaring: "Ali Valiyev, 18 yosh"
