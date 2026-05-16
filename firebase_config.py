import pyrebase

firebaseConfig = {

    "apiKey": "AIzaSyBttYzjDE0AoDvhCe6TC0Kc0DmRvgi-KtI",
  "authDomain": "fashion-gpt-3bd2c.firebaseapp.com",
  "databaseURL": "https://fashion-gpt-3bd2c-default-rtdb.firebaseio.com",
  "projectId": "fashion-gpt-3bd2c",
  "storageBucket": "fashion-gpt-3bd2c.firebasestorage.app",
  "messagingSenderId": "686044241804",
  "appId": "1:686044241804:web:06d6b5c2482a83dcb5c0a9"
}

firebase = pyrebase.initialize_app(firebaseConfig)

db = firebase.database()