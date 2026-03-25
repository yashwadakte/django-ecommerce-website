# Django E-commerce Website

A full-stack e-commerce web application developed using Django. The project demonstrates core web development concepts including product management, search and filtering, cart functionality, user authentication, and order processing.

---

## Features

* Product listing with images and categories
* Search, filtering, sorting, and pagination
* Product detail pages using slug-based URLs
* Add to cart and cart management system
* Checkout process with order creation
* User authentication (signup, login, logout)
* Contact form with database storage
* Admin panel for managing products, orders, and user data

---

## Tech Stack

* **Backend:** Django (Python)
* **Frontend:** HTML, CSS, Bootstrap
* **Database:** SQLite
* **Authentication:** Django built-in auth system

---

## Installation

1. Clone the repository
   git clone https://github.com/yashwadakte/django-ecommerce-website.git
   cd django-ecommerce-website

2. Create and activate virtual environment
   python -m venv venv
   venv\Scripts\activate

3. Install dependencies
   pip install django

4. Apply migrations
   python manage.py makemigrations
   python manage.py migrate

5. Run the development server
   python manage.py runserver

6. Open in browser
   http://127.0.0.1:8000/

---

## Admin Access

Create superuser:
python manage.py createsuperuser

Access admin panel:
http://127.0.0.1:8000/admin/

---

## Project Structure

ecommerce/
│
├── shop/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── templates/
│
├── media/
├── db.sqlite3
├── manage.py

---

## Key Learning Outcomes

* Building scalable Django applications
* Implementing CRUD operations and database relationships
* Handling user authentication and sessions
* Designing responsive UI with Bootstrap
* Managing data flow between frontend and backend

---

## Future Enhancements

* Payment gateway integration (Razorpay/Stripe)
* Order history and tracking
* Wishlist functionality
* REST API using Django REST Framework
* Deployment on cloud platforms

---

## Author

**Yash Wadakte**
GitHub: https://github.com/yashwadakte
