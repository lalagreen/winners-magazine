# 📰 Winners Magazine – Digital News Platform

Winners Magazine is a modern, scalable **online news and magazine platform** built with **Django**.  
It supports **article publishing, subscriptions, real-time comments, newsletters, and payments**, designed to scale as a professional media product.

---

## 🚀 Features

### 🧑 Users & Authors
- User registration & authentication
- Author dashboard for managing articles
- Profile management (bio & avatar)
- Role-based access (Readers, Authors, Admins)

### 📰 Content Management
- Rich text editor (CKEditor 5)
- Categories & tags
- Draft & publish workflow
- SEO-friendly article URLs
- Infinite scroll for articles

### 💬 Realtime Engagement
- Realtime comments using **Django Channels**
- WebSocket updates without page refresh
- Redis-powered message handling

### 💳 Subscriptions & Payments
- Subscription plans (Free / Premium)
- **Paystack payment integration** (Nigeria-supported)
- Secure payment callbacks
- Subscription cancellation support

### 📧 Email & Marketing
- Mailchimp integration
- Newsletter signup
- Tag-based subscriber segmentation
- Automated emails for:
  - Subscription success
  - Subscription cancellation

### ☁️ Media & Deployment
- DigitalOcean Spaces (S3-compatible) for images
- CDN-served media files
- Auto-deploy from GitHub
- Daphne ASGI server for realtime features

---

## 🛠 Tech Stack

- **Backend:** Django 4.x
- **Realtime:** Django Channels, Redis
- **Payments:** Paystack API
- **Email & Marketing:** Mailchimp API, Gmail OAuth
- **Editor:** CKEditor 5
- **Storage:** DigitalOcean Spaces
- **Database:** PostgreSQL
- **Deployment:** DigitalOcean, Nginx, Gunicorn, Daphne

---

## ⚙️ Local Setup

```bash
git clone https://github.com/yourusername/winners-magazine.git
cd winners-magazine

python -m venv venv
source venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver