# Python asoslari

Python'ni noldan, qadam-baqadam o'rganish uchun darslar. Har dars alohida faylda,
o'qitish uslubidagi izohlar, namunalar, ko'p uchraydigan xatolar va mashqlar bilan.

> Bu repo boshlovchilar uchun: oldingi dasturlash tajribasi shart emas.

---

## Mundarija

1. [Python nima?](#python-nima)
   - Batafsil: [`malumot/python_haqida.md`](malumot/python_haqida.md)
2. [Nima uchun Python?](#nima-uchun-python)
3. [Python'ni qanday ishga tushiramiz](#pythonni-qanday-ishga-tushiramiz)
4. [Birinchi dastur](#birinchi-dastur)
5. [Asosiy tushunchalar](#asosiy-tushunchalar)
6. [Darslar ro'yxati](#darslar-royxati)
7. [Qanday o'rganish kerak](#qanday-organish-kerak)
8. [Xatolar lug'ati](#xatolar-lugati)
9. [1 haftalik reja](#1-haftalik-reja)

---

## Python nima?

Python — dasturlash tili. Dasturlash esa kompyuterga aniq buyruqlarni u tushunadigan
tilda yozib berishdir. Kompyuter o'zi o'ylamaydi, faqat yozilgan buyruqlarni bajaradi.

- Pythonni Gvido van Rossum yaratgan, birinchi versiyasi 1991-yilda chiqqan.
- Nomi ilondan emas, "Monty Python" komediya guruhidan olingan.
- Batafsil ma'lumot (tarix, xususiyatlar, qo'llanish sohalari, `pip`): [`malumot/python_haqida.md`](malumot/python_haqida.md)
- Python **interpretator** orqali ishlaydi: kodni yuqoridan pastga, qatorma-qator o'qiydi
  va har qatorni darhol bajaradi. Xato topilsa, o'sha qatorda to'xtaydi.

## Nima uchun Python?

- **O'qish oson:** kod deyarli ingliz tiliga o'xshaydi.
- **Boshlovchilar uchun qulay:** kam qoida, aniq xato xabarlari.
- **Ko'p sohada ishlatiladi:**
  - veb-saytlar (Django, Flask)
  - Telegram botlar
  - ma'lumotlar tahlili va sun'iy intellekt
  - kundalik ishlarni avtomatlashtirish

## Python'ni qanday ishga tushiramiz

### 1-variant: o'rnatmasdan, brauzerda

Onlayn kompilyatorlardan birini oching, o'rnatish shart emas:

- https://www.programiz.com/python-programming/online-compiler

### 2-variant: kompyuteringizga o'rnatish

1. https://www.python.org/downloads/ saytidan Python'ni yuklab oling.
2. O'rnatishda (Windows) **"Add Python to PATH"** katakchasini belgilang.
3. Terminalda tekshiring:

```bash
python --version        # Windows
python3 --version       # macOS / Linux
```

Versiya raqami chiqsa, o'rnatilgan.

### Faylni ishga tushirish

```bash
python dars_02_ism_va_yosh.py        # Windows
python3 dars_01_ism_va_yosh.py       # macOS / Linux
```

## Birinchi dastur

Fayl yarating (`salom.py`) va ichiga yozing:

```python
print("Salom, dunyo!")
```

Ishga tushiring. Ekranda `Salom, dunyo!` chiqadi. Bu dasturlashdagi an'anaviy birinchi qadam.

## Asosiy tushunchalar

| Tushuncha | Ma'nosi | Misol |
|---|---|---|
| Izoh | Odam uchun eslatma, Python o'tkazib yuboradi | `# bu izoh` |
| O'zgaruvchi | Qiymat saqlaydigan nomli quti | `age = 18` |
| Qiymat | O'zgaruvchida saqlanadigan ma'lumot | `18`, `"Ali"` |
| Funksiya | Tayyor buyruq | `print()`, `input()` |
| Argument | Funksiyaga beriladigan qiymat | `print("Salom")` ichidagi `"Salom"` |
| Ifoda | Hisoblanadigan yozuv | `age * 2` |

### Ma'lumot turlari

| Tur | Nima | Misol |
|---|---|---|
| `int` | butun son | `18`, `-5`, `0` |
| `float` | kasr son | `3.14`, `0.5` |
| `str` | matn (qo'shtirnoqda) | `"Salom"` |

### Amallar

| Belgi | Amal | Misol | Natija |
|---|---|---|---|
| `+` | qo'shish | `5 + 2` | `7` |
| `-` | ayirish | `5 - 2` | `3` |
| `*` | ko'paytirish | `5 * 2` | `10` |
| `/` | bo'lish (natija doim `float`) | `5 / 2` | `2.5` |
| `**` | daraja | `5 ** 2` | `25` |

Amallar tartibi matematikadagidek: avval `**`, keyin `*` va `/`, oxirida `+` va `-`.
Qavs tartibni o'zgartiradi: `(4 + 6) / 2` = `5.0`.

### `input()` haqida eng muhim qoida

`input()` foydalanuvchidan ma'lumot oladi va **har doim matn (`str`)** qaytaradi.
Son kerak bo'lsa, o'rash kerak:

```python
year = int(input("Tug'ilgan yil: "))       # butun son
wage = float(input("Soatlik haq: "))       # kasr bo'lishi mumkin
```

## Darslar ro'yxati

Har dars `darslar/` papkasida. **1-dars bilan boshlang**, keyin tartib bilan davom eting.

| Dars | Fayl | Mavzu |
|---|---|---|
| 1 | `darslar/dars_01_python_haqida.py` | Python haqida to'liq ma'lumot: tarix, xususiyatlar, sohalar, atamalar, xatolar |
| 2 | `darslar/dars_02_ism_va_yosh.py` | `print()`, o'zgaruvchi (batafsil: nom qoidalari, `snake_case` / `camelCase` / `PascalCase`, qiymatni o'zgartirish), `str` va `int` |
| 3 | `darslar/dars_03_oy_hafta_kun.py` | arifmetik amallar, o'zgaruvchi bilan hisoblash |
| 4 | `darslar/dars_04_doira_yuzasi.py` | formulani kodga o'girish, `**`, `float` |
| 5 | `darslar/dars_05_yosh_oy_kun_soat_daqiqa.py` | birliklarni ketma-ket aylantirish (zanjir usuli) |
| 6 | `darslar/dars_06_orta_qiymat.py` | qavs va amallar tartibi, `/` natijasi `float` |
| 7 | `darslar/dars_07_tort_amal.py` | `+ - * /`, print ichida hisoblash, nolga bo'lish xatosi |
| 8 | `darslar/dars_08_kvadrat_va_kub.py` | daraja `**`, kvadrat va kub |
| 9 | `darslar/dars_09_togri_turtburchak.py` | geometrik formulalar, qavs |
| 10 | `darslar/dars_10_ism_va_familiya.py` | `input()`, f-string |
| 11 | `darslar/dars_11_tugilgan_yil.py` | `int()`, `input()` doim matn qaytarishi |
| 12 | `darslar/dars_12_haftalik_ish_haqi.py` | `float()`, `int()` va `float()` farqi |
| 13 | `darslar/dars_13_ozgaruvchi_qiymati.py` | o'zgaruvchiga qayta qiymat berish |
| 14 | `darslar/dars_14_xatolarni_tuzatish.py` | `SyntaxError`, xato qidirish tartibi |
| 15 | `darslar/dars_15_ikki_son_orta.py` | `input()` + o'rtacha qiymat |
| 16 | `darslar/dars_16_quti_hajmi.py` | uchta `input()`, hajm formulasi |
| 17 | `darslar/dars_17_kunlarni_soatga.py` | birliklarni aylantirish (kun, soat, daqiqa) `input()` bilan |
| 18 | `darslar/dars_18_familiya_ism.py` | f-string'da tartibni almashtirish |
| 19 | `darslar/dars_19_chegirma.py` | foizni hisoblash, qadamlarga bo'lish |
| 20 | `darslar/dars_20_selsiy_farengeyt.py` | formulani kodga o'girish, tekshirish nuqtalari |
| 21 | `darslar/dars_21_doira_aylana.py` | doira yuzasi va aylana uzunligi |
| 22 | `darslar/dars_22_shart_if_else.py` | taqqoslash, `True`/`False`, `if`/`else`, chekinish, `%` |

To'liq yechimlar (izohlar bilan): `darslar/yechimlar.py`

## Qanday o'rganish kerak

1. Darsdagi kodni **o'qing va tushuning**.
2. Kodni **o'zingiz yozing**, ko'chirmang.
3. Qiymatlarni o'zgartirib, natija qanday o'zgarishini ko'ring.
4. Faylning oxiridagi **mashqni** bajaring.
5. Xato chiqsa, xato xabarini o'qing: u nima noto'g'ri ekanini aytib turadi.
6. `yechimlar.py` ga faqat o'zingiz urinib ko'rgandan keyin qarang.

Kod yozish suzishga o'xshaydi: o'qib emas, qilib o'rganiladi.

## Xatolar lug'ati

| Xato | Sababi | Misol |
|---|---|---|
| `SyntaxError` | yozuv xatosi: qavs yoki qo'shtirnoq yopilmagan | `print("Salom` |
| `NameError` | mavjud bo'lmagan o'zgaruvchi ishlatildi | `print(x)` (x yaratilmagan) |
| `TypeError` | mos kelmaydigan turlar | `2026 - "2008"` |
| `ValueError` | qiymat noto'g'ri | `int("abc")`, `int("12.5")` |
| `ZeroDivisionError` | nolga bo'lish | `5 / 0` |

Xato xabarida qator raqami ko'rsatiladi. Avval o'sha qatorga, keyin undan oldingi qatorga qarang.

## Keyingi mavzular

Asosiy darslardan (1–21) keyin quyidagi mavzular ketma-ket o'tiladi:

| Bosqich | Mavzu | Holati |
|---|---|---|
| 1 | Shartlar: `if`, `else` (22-dars) | tayyor |
| 2 | `elif` va mantiqiy amallar: `and`, `or`, `not` | keyingi |
| 3 | Sikllar: `while`, `for`, `range()` | keyingi |
| 4 | Ro'yxatlar (`list`), tuple, set | keyingi |
| 5 | Lug'atlar (`dict`) | keyingi |
| 6 | Funksiyalar | keyingi |
| 7 | Fayllar bilan ishlash, `try/except` | keyingi |
| 8 | Kichik loyiha | keyingi |

## Muallif

Muhammadaziz
