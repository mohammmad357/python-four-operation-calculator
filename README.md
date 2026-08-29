# ماشین حساب چهار عمل اصلی با پایتون

[![Tests](https://github.com/mohammmad357/python-four-operation-calculator/actions/workflows/tests.yml/badge.svg)](https://github.com/mohammmad357/python-four-operation-calculator/actions/workflows/tests.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

یک ماشین حساب تمیز، تست‌شده و خط فرمانی (CLI) که چهار عمل اصلی ریاضی را انجام می‌دهد:

- جمع (`+`)
- تفریق (`-`)
- ضرب (`*`)
- تقسیم (`/`)

## قابلیت‌ها

- پشتیبانی از عددهای صحیح، اعشاری و منفی
- مدیریت ورودی نامعتبر
- جلوگیری از تقسیم بر صفر
- جلوگیری از محاسبه با مقادیر نامتناهی مانند `inf` و `nan`
- نمایش خوانای نتیجه بدون نویز غیرضروری اعداد اعشاری
- امکان خروج سریع با وارد کردن `q`
- تست‌های خودکار با کتابخانه داخلی `unittest`
- اجرای خودکار تست‌ها روی Python 3.10 تا 3.13 با GitHub Actions
- بدون هیچ وابستگی خارجی

## پیش‌نیاز

[Python 3.10](https://www.python.org/downloads/) یا نسخه جدیدتر.

## اجرا

ابتدا مخزن را دریافت و وارد پوشه آن شوید:

```bash
git clone https://github.com/mohammmad357/python-four-operation-calculator.git
cd python-four-operation-calculator
```

سپس برنامه را اجرا کنید:

```bash
python calculator.py
```

در لینوکس یا macOS، اگر فرمان `python` در دسترس نبود از `python3` استفاده کنید.

نمونه استفاده:

```text
عدد اول: 12
عملگر (+، -، *، /): *
عدد دوم: 3
نتیجه: 36
```

## اجرای تست‌ها

```bash
python -m unittest -v
```

مجموعه تست‌ها عملیات اصلی، اعداد منفی و اعشاری، ورودی نامعتبر، تقسیم بر صفر و قالب‌بندی خروجی را پوشش می‌دهد. همین تست‌ها با هر Push و Pull Request در GitHub Actions نیز اجرا می‌شوند.

## استفاده در کد پایتون

تابع اصلی پروژه را می‌توان مستقیماً import کرد:

```python
from calculator import calculate

result = calculate(12, "*", 3)
print(result)  # 36.0
```

## ساختار پروژه

```text
.
├── calculator.py       # کد اصلی برنامه
├── test_calculator.py  # تست‌های خودکار
├── README.md           # راهنمای پروژه
├── LICENSE             # مجوز MIT
├── .github/
│   └── workflows/
│       └── tests.yml   # پیکربندی اجرای خودکار تست‌ها
└── .gitignore          # فایل‌های نادیده‌گرفته‌شده توسط Git
```

## مشارکت

برای پیشنهاد بهبود یا گزارش مشکل می‌توانید یک Issue باز کنید. Pull Requestهای کوچک و متمرکز همراه با تست مرتبط نیز پذیرفته می‌شوند.

## مجوز استفاده

این پروژه تحت [مجوز MIT](LICENSE) منتشر شده است.
