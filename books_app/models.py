from django.db import models
import bcrypt
import re


class UserManager(models.Manager):
	def register_validator(self, postData):
		errors = {}

		if len(postData['name']) < 2:
			errors['name'] = 'Name must be at least 2 characters'

		EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+$')
		if not EMAIL_REGEX.match(postData['email']):
			errors['email'] = 'Invalid email address'

		if User.objects.filter(email=postData['email']).exists():
			errors['email_taken'] = 'Email already registered'

		if len(postData['password']) < 8:
			errors['password'] = 'password must be at least 8 characters'

		if postData['password'] != postData['confirm_password']:
			errors['confirm'] = 'password do not match'

		return errors

	def login_validator(self, postData):
		errors = {}

		user = User.objects.filter(email=postData['email'])

		if not user.exists():
			errors['login'] = 'Invalid email or password'
			return errors


		if not bcrypt.checkpw(
			postData['password'].encode(),
			user[0].password.encode()
		):
			errors['login'] = 'Invalid email or password'

		return errors
	
class User(models.Model):
	name = models.CharField(max_length=255)
	email = models.EmailField(unique=True)
	password = models.CharField(max_length=255)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	objects = UserManager()

	def __str__(self):
		return self.name





class Book(models.Model):
	title = models.CharField(max_length=255)
	author = models.CharField(max_length=255)

	uploaded_by = models.ForeignKey(
		User,
		related_name='books_added',
		on_delete=models.CASCADE
	)
	
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self):
		return self.title
	



class Review(models.Model):
	content = models.TextField()
	rating = models.IntegerField()

	user = models.ForeignKey(
		User, 
		related_name='reviews',
		on_delete=models.CASCADE
	)
	book = models.ForeignKey(
		Book,
		related_name='reviews',
		on_delete=models.CASCADE
	)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self):
		return f"Review for {self.book.title} by {self.user.name}"
	
	def filled_stars(self):
		return range(self.rating)
	
	def empty_stars(self):
		return range(5 - self.rating)
	
	


