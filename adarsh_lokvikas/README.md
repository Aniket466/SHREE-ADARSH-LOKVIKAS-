# श्री आदर्श लोकविकास — Django Website

## 🚀 Quick Start (3 steps)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run auto-setup (migrations + admin user + sample data)
python setup.py

# 3. Start server
python manage.py runserver
```

Open: http://127.0.0.1:8000/

---

## 🔐 Admin Panel

URL: http://127.0.0.1:8000/admin-panel/login/

| Username | Password |
|----------|----------|
| admin    | Adarsh2026 |

> Change password at: http://127.0.0.1:8000/django-admin/auth/user/

---

## 📋 Admin Panel Features

| Section | What you can do |
|---------|----------------|
| **डॅशबोर्ड** | Stats, recent enquiries, quick actions |
| **योजना** | Add/Edit/Delete loan & deposit schemes |
| **शाखा** | Add/Edit/Delete branches |
| **चौकशी** | View contact form submissions, update status, reply via WhatsApp |
| **सूचना** | Add/Delete homepage notices |
| **सेटिंग्स** | Update notice bar text, phone, email, address, tagline |

---

## 🗄️ Database Models

- **Branch** — शाखा (name, address, phone, is_main)
- **LoanScheme** — योजना (name, type, icon, description, interest_rate, amounts)
- **Notice** — Homepage announcements
- **ContactEnquiry** — Contact form submissions (name, mobile, subject, message, status)
- **SiteSettings** — Global site config (single instance)
- **GalleryImage** — Photo gallery (via Django admin)

---

## 🌐 URL Structure

```
/                    → Homepage
/about/              → आमच्याबद्दल
/services/           → सेवा (dynamic from DB)
/schemes/            → योजना (dynamic from DB)
/branches/           → शाखा (dynamic from DB)
/contact/            → संपर्क (AJAX form → saves to DB)

/admin-panel/        → Custom Admin Dashboard
/django-admin/       → Django built-in admin (superuser only)
```

---

## 📁 Project Structure

```
adarsh_lokvikas/
├── manage.py
├── setup.py              ← One-command setup
├── requirements.txt
├── db.sqlite3            ← Created after setup
├── patsanstha/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── main/
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── admin.py
    ├── context_processors.py
    ├── migrations/
    └── templates/main/
        ├── base.html
        ├── index.html
        ├── about.html
        ├── services.html
        ├── schemes.html
        ├── branches.html
        ├── contact.html
        ├── admin_login.html
        ├── admin_base.html
        ├── admin_dashboard.html
        ├── admin_schemes.html
        ├── admin_scheme_form.html
        ├── admin_branches.html
        ├── admin_branch_form.html
        ├── admin_enquiries.html
        ├── admin_notices.html
        ├── admin_notice_form.html
        └── admin_settings.html
```

---

## 🔒 Production Deployment

In `patsanstha/settings.py`:
```python
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
SECRET_KEY = 'your-very-long-random-secret-key-here'
```

Then run:
```bash
python manage.py collectstatic
```
