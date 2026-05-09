# 🌐 Smart Translator

A web-based language translation app built with Django, inspired by Google Translate.

> ⚡ Built in 30 minutes as a rapid development challenge using AI assistance.

## 🔧 Tech Stack
- Python (Django)
- HTML, CSS
- deep-translator (Google Translate API)

## ✨ Features
- 20+ language support
- Auto language detection
- Clean dark VS Code-themed UI
- CSRF-secure AJAX calls

## 🚀 Run Locally

```bash
git clone https://github.com/poojithaah/smart-translator.git
cd smart-translator
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000`

## 📦 Requirements
```
django
deep-translator
```
