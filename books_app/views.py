from django.shortcuts import render, redirect
from django.contrib import messages
from .models import User, Book, Review
import bcrypt



#==============LOGIN/ REGISTER ===================

def index(request):
	if 'user_id' in request.session:
		return redirect('/books')
	return render(request, 'index.html')



#=======================REGISTEr - A new User=============

def register(request):
	if request.method != 'POST':
		return redirect('/')
	
	errors = User.objects.register_validator(request.POST)

	if errors:
		for error in errors.values():
			messages.error(request, error)
		return redirect('/')
	
	#========== bcrypt===
	hashed_pw = bcrypt.hashpw(
		request.POST['password'].encode(),
		bcrypt.gensalt()
	).decode()

	user = User.objects.create(
		name = request.POST['name'],
		email = request.POST['email'],
		password = hashed_pw
	)

	request.session['user_id'] = user.id
	request.session['user_name'] = user.name

	return redirect('/books')

#================ login====================
def login(request):
	if request.method != 'POST':
		return redirect('/')
	
	errors = User.objects.login_validator(request.POST)

	if errors:
		for error in errors.values():
			messages.error(request, error)
		return redirect('/')
	
	user = User.objects.get(email=request.POST['email'])
	request.session['user_id'] = user.id
	request.session['user_name'] = user.name

	return redirect('/books')


#===================== Logout ==============

def logout(request):
	request.session.clear()
	return redirect('/')

#====================== Books===============
def books(request):
	if 'user_id' not in request.session:
		return redirect('/')
	context = {
		'user': User.objects.get(id=request.session['user_id']),

		'recent_reviews': Review.objects.all().order_by('-created_at')[:3],

		'books_with_reviews': Book.objects.filter(
			reviews__isnull=False
		).distinct(),

		'books_no_reviews': Book.objects.filter(
			reviews__isnull=True
		),
	}
	return render(request, 'books.html', context)


def add_book(request):
	if 'user_id' not in request.session:
		return redirect('/')
	
	if request.method == 'POST':
		errors = {}

		if len(request.POST['title']) < 2:
			errors['title'] = 'Book title must be at least 2 characters'

		if len(request.POST['author']) < 2:
			errors['author'] = 'Author name must be at least 2 characters'

		if len(request.POST['review']) < 10:
			errors['review'] = 'Review must be at least 10 characters'

		if not request.POST.get('rating'):
			errors['rating'] = 'Please select a rating'

		if errors:
			for error in errors.values():
				messages.error(request, error)
			return redirect('/books/add')
		
		user = User.objects.get(id=request.session['user_id'])

		book = Book.objects.create(
			title = request.POST['title'],
			author = request.POST['author'],
			uploaded_by = user
		)
		Review.objects.create(
			content = request.POST['review'],
			rating = int(request.POST['rating']),
			user = user,
			book = book,
		)
		return redirect('/books')
	return render(request, 'add_book.html')


#============= book_detail====================

def book_detail(request, book_id):
	if 'user_id' not in request.session:
		return redirect('/')
	
	if request.method == 'POST':
		errors = {}

		if len(request.POST['review']) < 10:
			errors['review'] = 'Review must be at least 10 characters'

		if not request.POST.get('rating'):
			errors['rating'] = 'Please select a rating'

		if errors:
			for error in errors.values():
				messages.error(request, error)
			return redirect(f"/books/{book_id}")
		
		user = User.objects.get(id=request.session['user_id'])
		book = Book.objects.get(id=book_id)

		Review.objects.create(
			content = request.POST['review'],
			rating = int(request.POST['rating']),
			user = user,
			book = book
		)
		return redirect(f'/books/{book_id}')
	context = {
		'book': Book.objects.get(id=book_id),
		'reviews': Review.objects.filter(book_id=book_id).order_by('-created_at'),
		'user_id': request.session['user_id'],
	}
	return render(request, 'book_detail.html', context)

#========================= delete review======================

def delete_review(request, review_id):
	if 'user_id' not in request.session:
		return redirect('/')
	review = Review.objects.get(id=review_id)

	if review.user.id != request.session['user_id']:
		messages.error(request, "You can only delete your own reviews")
		return redirect('/books')
	
	book_id = review.book.id
	review.delete()
	return redirect(f'/books/{book_id}')

#=====================User_reviews=============

def user_reviews(request):
	if 'user_id' not in request.session:
		return redirect('/')
	
	user = User.objects.get(id=request.session['user_id'])

	context = {
		'user': user,
		'reviews': Review.objects.filter(user=user).order_by('-created_at'), 		
	}
	return render(request, 'user_reviews.html', context)
