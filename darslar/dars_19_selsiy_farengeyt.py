# ============================================================
# DARS 19
# Topshiriq: foydalanuvchidan haroratni Selsiy (C) da so'rang
# va uni Farengeyt (F) ga o'giring.
# ------------------------------------------------------------
# Bu darsda o'rganamiz:
#   1) tayyor formulani kodga o'girish
#   2) amallar tartibi: * va / dan keyin +
# ============================================================

# 1-QADAM: formula
#   F = C * 9 / 5 + 32

# 2-QADAM: haroratni olamiz (manfiy va kasr bo'lishi mumkin: -5, 36.6)
celsius = float(input("Selsiy: "))

# 3-QADAM: formulani yozamiz
# Tartib: avval "* 9", keyin "/ 5", oxirida "+ 32".
# Qavs shart emas, chunki Python * va / ni + dan oldin bajaradi.
fahrenheit = celsius * 9 / 5 + 32

print("Farengeyt:", fahrenheit)
# 25 kiritilsa -> Farengeyt: 77.0

# ------------------------------------------------------------
# TEKSHIRISH uchun ma'lum nuqtalar
# ------------------------------------------------------------
#    0 C -> 32 F   (suv muzlaydi)
#  100 C -> 212 F  (suv qaynaydi)
#  -40 C -> -40 F  (ikkala shkala bir xil)
# Kodingiz shu uchtasini to'g'ri bersa, formula to'g'ri.

# ------------------------------------------------------------
# KO'P UCHRAYDIGAN XATOLAR
# ------------------------------------------------------------
# celsius * 9 / 5 - 32      -> "+" o'rniga "-"
# celsius * (9 / 5 + 32)    -> noto'g'ri qavs
# celsius = int(input(...)) -> 36.6 kiritilsa ValueError
# 9 / 5 ni 1 deb adashish    -> 9/5 = 1.8 (butun emas)

# ------------------------------------------------------------
# MASHQ
# ------------------------------------------------------------
# 1) Teskarisini yozing: Farengeytdan Selsiyga: C = (F - 32) * 5 / 9
# 2) 0, 100, -40 ni sinab, yuqoridagi jadvalga mosligini tekshiring.
