# Python haqida to'liq ma'lumot

## 1. Python nima?

Python — yuqori darajali, umumiy maqsadli dasturlash tili. "Yuqori darajali" degani kod kompyuter
tiliga emas, inson tiliga yaqin yoziladi. "Umumiy maqsadli" degani u bitta sohaga emas, ko'p sohaga
mos: veb, botlar, ma'lumotlar tahlili, sun'iy intellekt, avtomatlashtirish va boshqalar.

## 2. Tarixi

| Yil | Voqea |
|---|---|
| 1980-yillar oxiri | Gvido van Rossum (Gollandiya) Python ustida ishlay boshlaydi |
| 1991 | Birinchi ommaviy versiya chiqadi |
| 2000 | Python 2.0 |
| 2008 | Python 3.0: til katta yangilanadi, 2-versiya bilan to'liq mos emas |
| 2020 | Python 2 rasman qo'llab-quvvatlanishdan chiqadi |
| Hozir | Python 3 ishlatiladi, yiliga bir marta yangi 3.x versiya chiqadi |

- Nomi ilondan emas, "Monty Python" komediya guruhidan.
- Til bepul va ochiq kodli. Uni Python Software Foundation (PSF) qo'llab-quvvatlaydi.
- **Python 3 ni o'rganing.** Eski 2-versiya endi ishlatilmaydi.

## 3. Pythonning asosiy xususiyatlari

| Xususiyat | Ma'nosi |
|---|---|
| Interpretatsiya qilinadi | Kod qatorma-qator o'qiladi va bajariladi, alohida kompilyatsiya kerak emas |
| Dinamik tipli | O'zgaruvchi turini yozmaymiz (`age = 18`), Python o'zi aniqlaydi |
| Ko'p paradigmali | Oddiy ketma-ket, funksiyalar va obyektlar (OOP) bilan yozish mumkin |
| Chiqindi yig'ish | Keraksiz xotirani Python o'zi tozalaydi |
| Bo'shliq (indent) muhim | Kod bloklari qavs bilan emas, **chekinish** bilan ajratiladi |
| Katta standart kutubxona | Ko'p narsa o'rnatmasdan tayyor ("batteries included") |
| Ko'p platformali | Windows, macOS, Linux'da bir xil ishlaydi |

Chekinish misoli (keyingi darslarda o'tamiz):

```python
age = 18
if age >= 18:
    print("Voyaga yetgan")    # 4 ta bo'shliq: shart ichidagi qator
```

## 4. Python qayerda ishlatiladi

| Soha | Misollar |
|---|---|
| Veb-dasturlash | Django, Flask, FastAPI |
| Telegram botlar | aiogram, python-telegram-bot |
| Ma'lumotlar tahlili | pandas, NumPy, Matplotlib |
| Sun'iy intellekt va ML | PyTorch, TensorFlow, scikit-learn |
| Avtomatlashtirish | fayllar, Excel, veb-saytlardan ma'lumot yig'ish |
| Testlash | pytest, Selenium |
| Ilmiy hisoblar | SciPy, Jupyter |

## 5. Pip va kutubxonalar

Python'ning kuchi tayyor kutubxonalarda. Ularni **pip** orqali o'rnatamiz:

```bash
pip install requests
```

Kutubxonalar ombori — **PyPI** (pypi.org), unda yuz minglab paket bor.
Kutubxonani ishlatish uchun kodda `import` qilinadi (masalan `import math`).

## 6. Pythonning afzalliklari va cheklovlari

**Afzalliklari**
- O'rganish oson, kod qisqa va o'qiladigan.
- Jamoasi juda katta: savollarga javob topish oson.
- Ish bozorida talab yuqori, ayniqsa web, ma'lumotlar va AI sohalarida.
- Tez prototip yasash mumkin.

**Cheklovlari**
- C, C++, Java kabi tillarga qaraganda sekinroq ishlaydi.
- Telefon ilovalari (iOS, Android) uchun asosiy til emas.
- Juda og'ir, tezlik muhim bo'lgan tizimlar uchun odatda boshqa til tanlanadi.

Ko'p masalalarda tezlik muhim emas, shuning uchun bu cheklovlar boshlovchi uchun sezilmaydi.

## 7. "Python dzeni"

Python'ning yozish falsafasini ko'rish uchun interpretatorda yozing:

```python
import this
```

Ba'zi qoidalari:
- Chiroyli — xunukdan yaxshi.
- Aniq — yashirindan yaxshi.
- Oddiy — murakkabdan yaxshi.
- O'qilishi muhim.

## 8. Interaktiv rejim

Terminalda `python` (yoki `python3`) deb yozsangiz, interaktiv rejim ochiladi.
Har buyruq darhol bajariladi, tez sinash uchun qulay:

```text
>>> 5 + 3
8
>>> print("Salom")
Salom
>>> exit()
```

## 9. Dasturchi yo'li (Python bilan)

1. **Asoslar:** o'zgaruvchi, turlar, amallar, `input`, `print` (shu repo)
2. **Boshqaruv:** `if`, `for`, `while`
3. **Ma'lumot tuzilmalari:** `list`, `dict`, `tuple`, `set`
4. **Funksiyalar va modullar**
5. **Fayllar, xatolarni ushlash** (`try/except`)
6. **OOP** (sinflar va obyektlar)
7. **Yo'nalish tanlash:** veb (Django), botlar, ma'lumotlar yoki AI
8. **Loyiha qilish va GitHub'ga joylash**

## 10. Foydali manbalar

- Rasmiy sayt: https://www.python.org
- Rasmiy qo'llanma: https://docs.python.org/3/tutorial/
- Paketlar ombori: https://pypi.org
