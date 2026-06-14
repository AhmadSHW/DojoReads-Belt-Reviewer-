# 📚 DojoReads — Book Review Platform

A full-stack Django web application where users can register, log in, and share reviews on books. Built as part of the AXSOS Academy Full-Stack Python/Django curriculum.

---

## 🚀 Features

- User Registration & Login with **bcrypt** password hashing
- Session-based authentication (no Django built-in auth)
- Add new books with an initial review
- View all books and their reviews
- Add multiple reviews to existing books
- Delete your own reviews only
- View all reviews you've written
- Star rating system (1–5 stars)
- Responsive UI with **Bootstrap 5**

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3, Django 6 |
| Database | SQLite (default) |
| Frontend | HTML5, Bootstrap 5 |
| Auth | bcrypt, Django Sessions |
| Tools | VS Code, Git |

---

## 📁 Project Structure

```
dojo_reads/
├── dojo_reads_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── books_app/
│   ├── models.py        # User, Book, Review models
│   ├── views.py         # All business logic
│   ├── urls.py          # URL routing
│   └── templates/
│       ├── base.html
│       ├── index.html
│       ├── books.html
│       ├── add_book.html
│       ├── book_detail.html
│       └── user_reviews.html
├── manage.py
└── requirements.txt
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/your-username/dojo-reads.git
cd dojo-reads
```

### 2. Create and activate virtual environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Start the development server
```bash
python manage.py runserver
```

### 6. Open in browser
```
http://localhost:8000
```

---

## 📦 Requirements

```
django
bcrypt
django-extensions
```

Install with:
```bash
pip install django bcrypt django-extensions
```

---

## 🗺️ URL Routes

| URL | Method | Description |
|-----|--------|-------------|
| `/` | GET | Login & Register page |
| `/register/` | POST | Register new user |
| `/login/` | POST | Login existing user |
| `/logout/` | GET | Logout & clear session |
| `/books/` | GET | Main books dashboard |
| `/books/add/` | GET/POST | Add new book with review |
| `/books/<id>/` | GET/POST | Book detail + add review |
| `/reviews/<id>/delete/` | POST | Delete own review |
| `/user/reviews/` | GET | View your own reviews |

---

## 🗄️ Database Models

### User
| Field | Type |
|-------|------|
| name | CharField |
| email | EmailField (unique) |
| password | CharField (bcrypt hash) |
| created_at | DateTimeField |
| updated_at | DateTimeField |

### Book
| Field | Type |
|-------|------|
| title | CharField |
| author | CharField |
| uploaded_by | ForeignKey → User |
| created_at | DateTimeField |
| updated_at | DateTimeField |

### Review
| Field | Type |
|-------|------|
| content | TextField |
| rating | IntegerField (1–5) |
| user | ForeignKey → User |
| book | ForeignKey → Book |
| created_at | DateTimeField |
| updated_at | DateTimeField |

---

## 🔐 Security

- Passwords are never stored in plain text — hashed with **bcrypt**
- All forms are protected with **Django CSRF tokens**
- Pages are protected — unauthenticated users are redirected to login
- Users can only delete their **own** reviews

---

## 📸 Pages Overview

- **Home `/`** — Registration and Login forms side by side
- **Books `/books/`** — Recent reviews + books list
- **Add Book `/books/add/`** — Form to add a new book and first review
- **Book Detail `/books/<id>/`** — All reviews for a book + add review form
- **My Reviews `/user/reviews/`** — All reviews written by the logged-in user

---

## 👨‍💻 Author

**Ahmad Shweiki**
Full-Stack Developer | AXSOS Academy Graduate
- GitHub: [@AhmadSHW](https://github.com/AhmadSHW)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).