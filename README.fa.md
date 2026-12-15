🌐 [English](README.md) · **فارسی**

# V2RayProxyMaster

[![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Telethon](https://img.shields.io/badge/Telethon-1.42+-26A5E4?logo=telegram&logoColor=white)](https://docs.telethon.dev/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Redis](https://img.shields.io/badge/Redis-7-DC382D?logo=redis&logoColor=white)](https://redis.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

یک ربات تلگرام ناهمگام (Asynchronous) ساخته شده با **Telethon**، **SQLAlchemy**، **Alembic**، **Redis** و **ARQ** برای ارائه کانفیگ‌های **V2Ray**، **پروکسی تلگرام** و **Napsternet** بر اساس اپراتور کاربر، همراه با سیستم امتیازدهی اتصال کاربران، قفل عضویت اجباری در کانال، پاداش زیرمجموعه‌گیری و پنل مدیریت کامل.

---

## امکانات

- **دریافت کانفیگ بر اساس اپراتور**: کاربران اپراتور اینترنت یا سیم‌کارت خود (**همراه اول**، **ایرانسل**، **سامانتل**، **رایتل**، **شاتل** یا **مخابرات**) را انتخاب کرده و به صورت تصادفی کانفیگ‌های ذخیره شده را در سه دسته دریافت می‌کنند:
  - **کانفیگ V2Ray**
  - **پروکسی تلگرام**
  - **کانفیگ Napsternet**
  - همراه با دکمه شیشه‌ای **سرویس بعدی** برای دریافت سریع کانفیگ بعدی از همان نوع.
- **امتیازدهی کاربران به وضعیت اتصال**: کاربران می‌توانند اتصال یا عدم اتصال هر کانفیگ را ثبت کنند (`بله، متصل شد` / `خیر، متصل نشد`). پس از ثبت بیش از ۱۰ رأی، درصد موفقیت اتصال همراه کانفیگ نمایش داده می‌شود.
- **عضویت اجباری در کانال‌ها**:
  - میان‌افزار (Middleware) پیش از ارائه خدمات، عضویت کاربر در کانال‌های تعریف‌شده را بررسی می‌کند.
  - شنونده رویدادهای لحظه‌ای (`ChatAction`) عضویت و خروج کاربران در کانال‌ها را پیگیری کرده و در صورت خروج کاربر، دسترسی او را محدود و به وی اطلاع می‌دهد.
  - تسک زمان‌بندی‌شده ساعتی ARQ (`membership_checker`) وضعیت عضویت کاربران را به صورت دوره‌ای بررسی می‌کند.
- **سیستم زیرمجموعه‌گیری و پاداش**: تولید کد دعوت یکتا برای هر کاربر (`shortuuid`) و واریز خودکار پاداش شروع و پاداش دعوت با قابلیت تنظیم مقدار.
- **پنل مدیریت کامل (`/admin`)**:
  - **آمار ربات**: تعداد کل کاربران، کاربران امروز، ۷ روز و ۳۰ روز اخیر، تعداد ادمین‌ها، کاربران مسدود و کانال‌ها.
  - **مدیریت VPN**: افزودن کانفیگ بر اساس اپراتور و نوع سرویس (ذخیره‌سازی در `VPN_CHANNEL`)، مشاهده با شناسه و حذف کانفیگ.
  - **مدیریت کاربران**: جستجوی کاربر با شناسه تلگرام، مسدود/رفع مسدودیت، و افزایش یا کاهش موجودی تکی یا همگانی.
  - **مدیریت ادمین‌ها**: مشاهده لیست ادمین‌ها، افزودن و حذف ادمین (با محافظت از مالک ربات).
  - **مدیریت کانال‌ها**: افزودن کانال (از طریق فوروارد پیام کانال) و حذف کانال‌های عضویت اجباری.
  - **پنل پیام همگانی**: ارسال یا فوروارد پیام به یک کاربر خاص یا تمام کاربران به صورت صف ناهمگام از طریق ARQ.
  - **تنظیمات ربات**: تغییر پویا و لحظه‌ای مقدار پاداش شروع و پاداش زیرمجموعه‌گیری.
- **پشتیبانی چندزبانه (i18n)**: پیاده‌سازی‌شده با Babel / GNU Gettext و فایل‌های ترجمه کامپایل‌شده فارسی در `locales/fa/LC_MESSAGES/`.

---

## پشته فناوری (Tech Stack)

- **زبان و مدیر بسته**: Python `>=3.10` (نسخه Docker بر پایه Python `3.13-slim`)، [`uv`](https://docs.astral.sh/uv/)
- **فریمورک تلگرام**: `telethon`
- **پایگاه داده و مهاجرت‌ها**: PostgreSQL (`asyncpg`، `sqlalchemy` async ORM، `alembic`) — کتابخانه `beanie` (MongoDB) نیز در وابستگی‌ها موجود است
- **کش، وضعیت FSM و صف پردازش**: `redis`، `arq` (ورکرهای ناهمگام و کرون‌جاب)
- **اعتبارسنجی و سریال‌سازی**: `pydantic`، `pydantic-settings`، `orjson`
- **بومی‌سازی و ابزارها**: `babel`، `shortuuid`، `nest-asyncio`، `ruff`
- **کانتینرسازی**: Docker و Docker Compose

---

## ساختار پروژه

```text
v2ray-proxy-master/
├── alembic/                    # تنظیمات و فایل‌های مهاجرت Alembic
├── app/
│   ├── bot/
│   │   ├── handlers/           # هندلرهای ادمین، کاربر، کانال، میان‌افزار و بازگشت
│   │   ├── keyboards/          # کیبوردهای متنی و شیشه‌ای و دستورات ربات
│   │   ├── utils/              # فیلترهای رویداد و ابزارهای کمکی ربات
│   │   └── entrypoint.py       # نقطه ورود ربات و مقداردهی اولیه دیتابیس
│   ├── constants/              # متن‌های مشترک دکمه‌ها و پیام‌ها
│   ├── core/                   # تنظیمات (pydantic-settings)، وضعیت‌های FSM و i18n
│   ├── infrastructure/         # اتصال دیتابیس (SQL/Mongo)، کش Redis، لاگر و کلاینت Telethon
│   ├── repositories/           # لایه دسترسی به دیتابیس و کش FSM در Redis
│   ├── schemas/                # اسکیماهای Pydantic دامنه برنامه
│   ├── services/               # لایه منطق تجاری (کاربران، VPN، امتیازها، کانال‌ها، تنظیمات)
│   └── workers/                # نقطه ورود ورکر ARQ، صف و تسک‌های پس‌زمینه
├── locales/                    # قالب POT و فایل‌های ترجمه فارسی (.po/.mo)
├── scripts/
│   ├── alembic/                # اسکریپت‌های اجرای alembic revision و upgrade
│   └── i18n/                   # اسکریپت‌های pybabel برای extract، update و compile
├── tests/                      # پوشه تست‌ها
├── .env.example                # نمونه متغیرهای محیطی
├── Dockerfile                  # ایمیج چندمرحله‌ای مبتنی بر uv
├── docker-compose.yml          # سرویس‌های PostgreSQL، Redis، migrate، bot و worker
└── pyproject.toml              # مشخصات پروژه، وابستگی‌ها و اسکریپت‌های اجرایی
```

---

## راه‌اندازی

### پیش‌نیازها

- **Docker و Docker Compose** (پیشنهادی)، یا:
- **Python 3.10+** (نسخه 3.13 پیشنهادی)، **`uv`**، **PostgreSQL** و **Redis**
- مقادیر `API_ID` و `API_HASH` (از [my.telegram.org](https://my.telegram.org)) و `BOT_TOKEN` (از [@BotFather](https://t.me/BotFather))
- یک کانال تلگرام ذخیره‌سازی (`VPN_CHANNEL`) که ربات به عنوان ادمین در آن اضافه شده باشد

### ۱. کلون کردن مخزن

```bash
git clone https://github.com/Arbabpouri/v2ray-proxy-master.git
cd v2ray-proxy-master
```

### ۲. تنظیم متغیرهای محیطی

فایل `.env.example` را به `.env` کپی کرده و مقادیر خود را وارد کنید:

```bash
cp .env.example .env
```

> **نکته:** مقدار `BOT_SESSION_NAME` (الزامی در `app/core/settings.py`) را تنظیم کنید. در صورت استفاده از `docker-compose.yml`، متغیرهای `POSTGRES_USER`، `POSTGRES_PASSWORD`، `POSTGRES_DB` و `REDIS_PASSWORD` را نیز در `.env` قرار دهید و مطمئن شوید `SESSION_PATH` به یک مسیر پوشه اشاره دارد (مانند `sessions/`).

### ۳. اجرا با Docker Compose

```bash
docker compose up --build -d
```

این دستور سرویس‌های زیر را بالا می‌آورد:
- `postgres` (PostgreSQL 16)
- `redis` (Redis 7)
- `migrate` (اجرای خودکار `alembic_upgrade`)
- `bot` (اجرای ربات Telethon)
- `worker` (اجرای ورکر ARQ و کرون بررسی ساعتی عضویت)

### ۴. اجرای محلی با `uv`

```bash
# نصب وابستگی‌ها
uv sync

# کامپایل فایل‌های ترجمه
uv run i18n_compile

# اجرای مهاجرت‌های پایگاه داده
uv run alembic_upgrade

# اجرای ربات تلگرام
uv run bot

# در یک ترمینال جداگانه، اجرای ورکر ARQ
uv run worker
```

---

## پیکربندی

تمامی تنظیمات از طریق `pydantic-settings` از فایل `.env` خوانده می‌شوند (`app/core/settings.py`):

| متغیر | الزامی | پیش‌فرض | توضیحات |
| --- | --- | --- | --- |
| `SESSION_PATH` | بله | — | مسیر پوشه ذخیره فایل‌های سشن Telethon |
| `BOT_SESSION_NAME` | بله | — | نام فایل سشن کلاینت ربات |
| `WORKER_SESSION_NAME` | خیر | `worker` | نام فایل سشن کلاینت Telethon در ورکر ARQ |
| `API_ID` | بله | — | شناسه API تلگرام |
| `API_HASH` | بله | — | هش API تلگرام |
| `BOT_TOKEN` | بله | — | توکن ربات تلگرام |
| `POSTGRES_DSN` | مشروط* | `None` | آدرس اتصال ناهمگام PostgreSQL (`postgresql+asyncpg://...`) |
| `MONGO_DSN` | مشروط* | `None` | آدرس اتصال MongoDB (در صورت استفاده به جای PostgreSQL) |
| `REDIS_DSN` | بله | — | آدرس Redis برای وضعیت‌های FSM و کش |
| `REDIS_WORKER_DSN` | بله | — | آدرس Redis برای صف تسک‌های ARQ |
| `OWNER_USER_ID` | بله | — | شناسه عددی تلگرام مالک ربات |
| `ADMINS` | خیر | `[]` | لیست شناسه‌های تلگرام ادمین‌ها |
| `SUPPORT_CHAT` | خیر | `None` | شناسه چت یا کانال گزارش/پشتیبانی |
| `VPN_CHANNEL` | بله | — | شناسه کانال نگهداری پیام‌های کانفیگ (ربات باید ادمین باشد) |
| `I18N_PATH` | خیر | `locales` | مسیر پوشه فایل‌های ترجمه Babel |
| `DEFAULT_LANG` | خیر | `fa` | کد زبان پیش‌فرض |
| `LANGUAGES` | خیر | `["fa"]` | لیست زبان‌های فعال (مانند `["fa", "en"]`) |
| `DEFAULT_REFERRAL_BONUS` | خیر | `5` | پاداش پیش‌فرض زیرمجموعه‌گیری در راه‌اندازی اولیه |
| `DEFAULT_START_BONUS` | خیر | `10` | پاداش پیش‌فرض شروع در راه‌اندازی اولیه |
| `ENVIRONMENT` | خیر | `development` | محیط اجرای برنامه |
| `LOG_LEVEL` | خیر | `DEBUG` | سطح ثبت لاگ‌ها |

\* حداقل یکی از `POSTGRES_DSN` یا `MONGO_DSN` باید مقداردهی شود.

برای استفاده از `docker-compose.yml`، متغیرهای `POSTGRES_USER`، `POSTGRES_PASSWORD`، `POSTGRES_DB` و `REDIS_PASSWORD` را نیز در `.env` تعریف کنید.

---

## نحوه استفاده

### دستورات ربات

- `/start` — ورود به پنل کاربری، بررسی عضویت در کانال‌های اجباری، انتخاب اپراتور و دریافت کانفیگ‌های V2Ray، پروکسی تلگرام یا Napsternet.
- `/admin` — باز کردن پنل مدیریت ادمین (برای کاربران تعریف‌شده در `ADMINS` یا ادمین‌های اضافه‌شده در پنل).

### اسکریپت‌های CLI (`pyproject.toml`)

```bash
uv run bot               # اجرای ربات تلگرام
uv run worker            # اجرای ورکر پس‌زمینه ARQ
uv run alembic_upgrade   # اعمال مهاجرت‌های Alembic (پیش‌فرض: head)
uv run alembic_revision  # ساخت فایل مهاجرت جدید Alembic
uv run i18n_extract      # استخراج رشته‌های قابل ترجمه به locales/messages.pot
uv run i18n_update       # به‌روزرسانی فایل‌های .po از روی locales/messages.pot
uv run i18n_compile      # کامپایل فایل‌های .po به باینری .mo
uv run i18n_new_locale   # ایجاد ساختار پوشه برای زبان جدید
```

---

## مجوز (License)

این پروژه تحت مجوز MIT منتشر شده است — برای جزئیات بیشتر فایل [LICENSE](LICENSE) را مطالعه کنید.
