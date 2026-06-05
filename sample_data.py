import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_library.settings')
django.setup()

from users.models import User
from books.models import Book

# Create default users
admin_user, created = User.objects.get_or_create(
    username='admin',
    defaults={
        'email': 'admin@library.com',
        'role': 'admin',
        'is_staff': True,
        'is_superuser': True,
    },
)
if created:
    admin_user.set_password('adminpass123')
    admin_user.save()
else:
    admin_user.role = 'admin'
    admin_user.is_staff = True
    admin_user.is_superuser = True
    admin_user.save()

librarian_user, created = User.objects.get_or_create(
    username='librarian',
    defaults={
        'email': 'librarian@library.com',
        'role': 'librarian',
        'is_staff': True,
    },
)
if created:
    librarian_user.set_password('librarian123')
    librarian_user.save()

student_user, created = User.objects.get_or_create(
    username='student',
    defaults={
        'email': 'student@library.com',
        'role': 'student',
    },
)
if created:
    student_user.set_password('student123')
    student_user.save()

# Create sample books
books = [
    {
        'title': 'Computer Networks',
        'author': 'Andrew S. Tanenbaum',
        'category': 'Computer Science',
        'isbn': '9780132126953',
        'quantity': 5,
        'available_copies': 5,
    },
    {
        'title': 'Operating System Concepts',
        'author': 'Silberschatz',
        'category': 'Computer Science',
        'isbn': '9781118063330',
        'quantity': 4,
        'available_copies': 4,
    },
    {
        'title': 'Data Structures and Algorithms',
        'author': 'Narasimha Karumanchi',
        'category': 'Computer Science',
        'isbn': '9788126531712',
        'quantity': 6,
        'available_copies': 6,
    },
]
for book_data in books:
    Book.objects.update_or_create(isbn=book_data['isbn'], defaults=book_data)

print('Sample users and books created successfully.')
