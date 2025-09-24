from django.contrib import admin  # <-- Import admin module
from .models import Book          # <-- Import your Book model ('.' = current app)

admin.site.register(Book)         # <-- Register Book: Adds it to admin UI for CRUD