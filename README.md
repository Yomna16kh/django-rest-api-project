# Django REST API – פרויקט מסכם

## תיאור הפרויקט
מערכת RESTful API לניהול תוכן שנבנתה עם Django REST Framework.
המערכת כוללת אימות משתמשים באמצעות JWT, ניהול מאמרים ותגובות, והרשאות מבוססות משתמש.

## פיצ'רים עיקריים
- אימות והרשאה עם JWT (Simple JWT)
- ניהול מאמרים (CRUD עם הרשאות)
- מערכת תגובות למאמרים
- חיפוש מאמרים
- ממשק ניהול Django Admin

---

## מודלים

### Article
- title – כותרת
- content – תוכן
- author_name – שם מחבר
- author – קשר למשתמש
- tags – תגיות
- created_at / updated_at

### Comment
- article – קשר למאמר
- author – משתמש
- content – תוכן
- created_at / updated_at

---

## Authentication (JWT)

| Method | Endpoint | Description |
|------|--------|------------|
| POST | /api/register/ | הרשמת משתמש |
| POST | /api/token/ | קבלת Access + Refresh token |
| POST | /api/token/refresh/ | חידוש Token |

---

## Articles API

| Method | Endpoint | Description |
|------|--------|------------|
| GET | /api/articles/ | קבלת כל המאמרים |
| GET | /api/articles/?search= | חיפוש מאמרים |
| GET | /api/articles/<id>/ | מאמר בודד |
| POST | /api/articles/ | יצירת מאמר (Authenticated) |
| PUT | /api/articles/<id>/ | עדכון מאמר (Author only) |
| DELETE | /api/articles/<id>/ | מחיקה (Author only) |

---

## Comments API

| Method | Endpoint | Description |
|------|--------|------------|
| GET | /api/articles/<id>/comments/ | תגובות למאמר |
| POST | /api/articles/<id>/comments/ | הוספת תגובה |
| DELETE | /api/comments/<id>/ | מחיקת תגובה |

---

## התקנה והפעלה

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver