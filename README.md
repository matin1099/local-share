 # Local File Sharer / اشتراک‌گذاری فایل محلی

A simple Flask application to share files and folders over your local network (LAN). It connects to your `~/Public` directory, allowing you to upload and download files directly from other devices on the same Wi-Fi.

یک برنامه ساده Flask برای اشتراک‌گذاری فایل و پوشه در شبکه محلی (LAN). این برنامه به پوشه `~/Public` شما متصل می‌شود و به شما امکان می‌دهد مستقیماً از دستگاه‌های دیگر در همان وای‌فای، فایل آپلود و دانلود کنید.

---

## 🚀 Features / ویژگی‌ها

| English | فارسی |
| :--- | :--- |
| ✅ Upload & Download Files | ✅ آپلود و دانلود فایل‌ها |
| ✅ Upload & Download Folders (Structure Preserved) | ✅ آپلود و دانلود پوشه‌ها (حفظ ساختار) |
| ✅ Drag & Drop Support | ✅ پشتیبانی از کشیدن و رها کردن |
| ✅ Access via Local Network (LAN) | ✅ دسترسی از طریق شبکه محلی |
| ✅ Secure Path Handling | ✅ مدیریت امن مسیرها |

---

## 📋 Prerequisites / پیش‌نیازها

- **Python 3.8+** installed / نصب پایتون ۳.۸ یا بالاتر
- **uv** (Optional but recommended for speed) / (اختیاری اما پیشنهاد می‌شود)
- **Network Access** / دسترسی به شبکه

### Install `uv` / نصب `uv`
`uv` is a fast Python package installer and runner. / `uv` یک نصب‌کننده و اجرای سریع بسته‌های پایتون است.

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

---

## 🛠️ Installation & Running / نصب و اجرا

### Option 1: Using `uv` (Recommended) / گزینه ۱: استفاده از `uv` (پیشنهادی)

```bash
# 1. Create a virtual environment / ساخت محیط مجازی
uv venv

# 2. Install dependencies / نصب وابستگی‌ها
uv pip install flask

# 3. Run the application / اجرای برنامه
uv run app.py
```

### Option 2: Using `pip` / گزینه ۲: استفاده از `pip`

```bash
# 1. Create a virtual environment / ساخت محیط مجازی
python -m venv venv

# 2. Activate environment / فعال‌سازی محیط
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 3. Install dependencies / نصب وابستگی‌ها
pip install flask

# 4. Run the application / اجرای برنامه
python app.py
```

---

## 🌐 How to Access / نحوه دسترسی

1.  **Find your IP Address / پیدا کردن آدرس IP:**
    *   **Windows:** Open CMD and type `ipconfig`. Look for **IPv4 Address**.
    *   **macOS/Linux:** Open Terminal and type `hostname -I`.
    *   **Windows:** CMD را باز کنید و `ipconfig` را تایپ کنید. به دنبال **IPv4 Address** بگردید.
    *   **macOS/Linux:** ترمینال را باز کنید و `hostname -I` را تایپ کنید.

2.  **Open Browser / باز کردن مرورگر:**
    *   On your phone or another PC, go to: `http://<YOUR_IP>:5000`
    *   مثال: `http://192.168.1.15:5000`

3.  **Firewall / فایروال:**
    *   If you can't connect, ensure port **5000** is allowed in your firewall settings.
    *   اگر نمی‌توانید متصل شوید، مطمئن شوید پورت **5000** در تنظیمات فایروال شما مجاز است.

---

## 📂 Folder Structure / ساختار پوشه‌ها

All files will be saved to your user's Public folder. / تمام فایل‌ها در پوشه Public کاربر شما ذخیره می‌شوند.

- **Windows:** `C:\Users\<YourName>\Public`
- **macOS/Linux:** `/home/<YourName>/Public` or `~/Public`

---

## ⚠️ Security Warning / هشدار امنیتی

| 🇬🇧 English | 🇮🇷 فارسی |
| :--- | :--- |
| **LOCAL NETWORK ONLY** | **فقط شبکه محلی** |
| This app allows file uploads to your computer. | این برنامه امکان آپلود فایل به کامپیوتر شما را می‌دهد. |
| **DO NOT** expose this to the public internet. | این برنامه را در اینترنت عمومی **قرار ندهید**. |
| Do not forward port 5000 on your router. | پورت 5000 را روی مودم خود فوروارد نکنید. |
| Only use on trusted Wi-Fi networks. | فقط از شبکه‌های وای‌فای مورد اعتماد استفاده کنید. |

---

## 📄 License / مجوز

MIT License / مجوز MIT

---

## 🆘 Troubleshooting / عیب‌یابی

| Issue / مشکل | Solution / راه حل |
| :--- | :--- |
| **Connection Refused** / اتصال رد شد | Check Firewall / فایروال را بررسی کنید |
| **Permission Denied** / دسترسی رد شد | Check Public Folder Permissions / مجوزهای پوشه Public را بررسی کنید |
| **Upload Fails** / آپلود ناموفق است | Check File Size Limit (500MB) / محدودیت حجم فایل را بررسی کنید |
