# سیستم مدیریت محصولات

یک نرم‌افزار دسکتاپ برای مدیریت محصولات که با زبان Python و کتابخانه PyQt6 توسعه داده شده است. این پروژه از معماری چندلایه استفاده می‌کند و ارتباط بین رابط کاربری و پایگاه داده از طریق یک API انجام می‌شود.

## امکانات

- ثبت محصول جدید
- مشاهده فهرست محصولات
- ویرایش اطلاعات محصولات
- حذف محصولات
- جستجو و فیلتر محصولات
- مدیریت نام، تصویر، قیمت و موجودی محصولات
- ارتباط رابط کاربری با API
- ذخیره اطلاعات در پایگاه داده MySQL
- راه‌اندازی خودکار API و پایگاه داده با Docker
- حفظ اطلاعات پایگاه داده با استفاده از Docker Volume

## تکنولوژی‌های استفاده‌شده

| تکنولوژی | کاربرد |
|---|---|
| Python 3.12 | زبان برنامه‌نویسی |
| PyQt6 | طراحی رابط کاربری دسکتاپ |
| FastAPI | توسعه API |
| SQLAlchemy | مدیریت ارتباط با پایگاه داده |
| MySQL 8.4 | پایگاه داده رابطه‌ای |
| PyMySQL | درایور ارتباط با MySQL |
| Pydantic | اعتبارسنجی اطلاعات |
| Requests | ارسال درخواست‌های HTTP |
| Docker | اجرای سرویس‌ها در کانتینر |
| Docker Compose | مدیریت سرویس‌های پروژه |

## ساختار پروژه

```text
product-management-system/
├── api/
│   ├── routes/
│   └── main.py
├── db/
│   ├── db.py
│   └── db_init.py
├── models/
│   ├── base/
│   └── product.py
├── repository/
│   └── product_repository.py
├── service/
│   └── product_service.py
├── view/
│   ├── api/
│   └── ...
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── requirements.txt
├── requirements-desktop.txt
├── README.md
└── main.py
```

## پیش‌نیازها

- سیستم‌عامل Windows 10 یا 11
- Python 3.12
- Docker Desktop
- فعال بودن قابلیت WSL 2 در Docker Desktop

## تنظیمات اولیه

در مسیر اصلی پروژه، یک فایل با نام `.env` ایجاد کنید و تنظیمات زیر را در آن قرار دهید:

```env
MYSQL_ROOT_PASSWORD=your_password
MYSQL_DATABASE=product_management_db
```

به‌جای `your_password` یک رمز عبور دلخواه قرار دهید.

**توجه:** فایل `.env` حاوی اطلاعات محرمانه است و نباید در مخزن GitHub قرار بگیرد.

## نصب و اجرای پروژه

### ۱. دریافت پروژه

```bash
git clone https://github.com/the404developer/product-management-system.git
cd product-management-system
```

### ۲. اجرای API و پایگاه داده

ابتدا Docker Desktop را اجرا کنید. سپس در مسیر اصلی پروژه دستور زیر را اجرا کنید:

```bash
docker compose up --build -d
```

با اجرای این دستور:

- سرویس MySQL راه‌اندازی می‌شود.
- API با استفاده از FastAPI اجرا می‌شود.
- پایگاه داده و جدول‌های موردنیاز به‌صورت خودکار آماده می‌شوند.

### ۳. نصب وابستگی‌های برنامه دسکتاپ

در محیط مجازی Python دستور زیر را اجرا کنید:

```bash
pip install -r requirements-desktop.txt
```

### ۴. اجرای برنامه

```bash
python main.py
```

## مستندات API

پس از اجرای سرویس API، مستندات و رابط آزمایش API از طریق آدرس‌های زیر در دسترس هستند:

- مستندات Swagger: http://localhost:8000/docs
- مستندات ReDoc: http://localhost:8000/redoc

## ماندگاری اطلاعات پایگاه داده

اطلاعات MySQL در یک Docker Volume با نام `mysql_data` ذخیره می‌شوند.

بنابراین با متوقف کردن یا راه‌اندازی مجدد کانتینرها، اطلاعات ذخیره‌شده از بین نمی‌روند.

برای متوقف کردن سرویس‌ها:

```bash
docker compose down
```

**توجه:** اجرای دستور `docker compose down -v` باعث حذف Volume و اطلاعات ذخیره‌شده پایگاه داده می‌شود. از این دستور استفاده نکنید، مگر اینکه قصد حذف کامل اطلاعات را داشته باشید.

## مجوز

این پروژه تحت مجوز MIT منتشر شده است. برای اطلاعات بیشتر فایل [LICENSE](LICENSE) را مطالعه کنید.