from django.urls import path
from .import views

urlpatterns = [
	path('', views.index, name='index'),
	path('register/', views.register, name='register'),
	path('login/', views.login, name='login'),
	path('logout/', views.logout, name='logout'),
	path('books/', views.books, name='books'),
	path('books/add/', views.add_book, name='add_book'),
	path('books/<int:book_id>/', views.book_detail, name='book_detail'),
	path('reviews/<int:review_id>/delete/', views.delete_review, name='delete_review'),
	path('user/reviews/', views.user_reviews, name='user_reviews'),
]