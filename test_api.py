"""
סקריפט בדיקה מהיר ל-API
הפעל את השרת לפני הרצת הסקריפט: python manage.py runserver
"""
import requests
import json

BASE_URL = "http://127.0.0.1:8000/api"

def test_registration():
    print("\n=== בדיקת הרשמה ===")
    url = f"{BASE_URL}/register/"
    data = {
        "username": "testuser",
        "password": "Test123456!",
        "password2": "Test123456!",
        "email": "test@example.com",
        "first_name": "משתמש",
        "last_name": "בדיקה"
    }
    response = requests.post(url, json=data)
    print(f"סטטוס: {response.status_code}")
    print(f"תשובה: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
    return response.status_code == 201

def test_login():
    print("\n=== בדיקת התחברות ===")
    url = f"{BASE_URL}/token/"
    data = {
        "username": "testuser",
        "password": "Test123456!"
    }
    response = requests.post(url, json=data)
    print(f"סטטוס: {response.status_code}")
    if response.status_code == 200:
        token_data = response.json()
        print(f"Token קיבלנו: {token_data.get('access')[:20]}...")
        return token_data.get('access')
    return None

def test_create_article(token):
    print("\n=== בדיקת יצירת מאמר ===")
    url = f"{BASE_URL}/articles/"
    headers = {"Authorization": f"Bearer {token}"}
    data = {
        "title": "מאמר בדיקה על Django REST Framework",
        "content": "זהו מאמר בדיקה שנכתב במסגרת פרוייקט מסכם. Django REST Framework הוא כלי מצוין לבניית API מתקדמים.",
        "author_name": "משתמש בדיקה",
        "tags": "django, python, rest api, טכנולוגיה"
    }
    response = requests.post(url, json=data, headers=headers)
    print(f"סטטוס: {response.status_code}")
    print(f"תשובה: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
    if response.status_code == 201:
        return response.json().get('id')
    return None

def test_get_articles():
    print("\n=== בדיקת קבלת רשימת מאמרים ===")
    url = f"{BASE_URL}/articles/"
    response = requests.get(url)
    print(f"סטטוס: {response.status_code}")
    print(f"מספר מאמרים: {len(response.json().get('results', []))}")
    return response.status_code == 200

def test_search_articles():
    print("\n=== בדיקת חיפוש מאמרים ===")
    url = f"{BASE_URL}/articles/?search=django"
    response = requests.get(url)
    print(f"סטטוס: {response.status_code}")
    print(f"נמצאו: {len(response.json().get('results', []))} מאמרים")
    return response.status_code == 200

def test_create_comment(token, article_id):
    print("\n=== בדיקת יצירת תגובה ===")
    url = f"{BASE_URL}/articles/{article_id}/comments/"
    headers = {"Authorization": f"Bearer {token}"}
    data = {
        "content": "תגובה מעולה! מאמר מאוד מועיל ומעניין."
    }
    response = requests.post(url, json=data, headers=headers)
    print(f"סטטוס: {response.status_code}")
    print(f"תשובה: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
    return response.status_code == 201

def run_tests():
    print("🚀 מתחיל בדיקות API...")
    print("=" * 50)
    # בדיקת הרשמה (אם המשתמש כבר קיים, ממשיכים הלאה)
    test_registration()
    # בדיקת התחברות
    token = test_login()
    if not token:
        print("❌ שגיאה בהתחברות - עוצרים את הבדיקות")
        return
    # בדיקת יצירת מאמר
    article_id = test_create_article(token)
    # בדיקת קבלת מאמרים
    test_get_articles()
    # בדיקת חיפוש
    test_search_articles()
    # בדיקת יצירת תגובה
    if article_id:
        test_create_comment(token, article_id)
    print("\n" + "=" * 50)
    print("✅ הבדיקות הסתיימו!")

if __name__ == "__main__":
    run_tests()
