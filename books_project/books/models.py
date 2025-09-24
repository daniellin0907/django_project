from django.db import models  # <-- Import Django's models module
from django.contrib.auth.models import User

class Book(models.Model):     # <-- Define a class inheriting from models.Model (Django's base for DB tables)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)    # <-- Field: String for book name (max 200 chars)
    author = models.CharField(max_length=200)  # <-- Field: String for author (max 200 chars)
    created_at = models.DateTimeField(auto_now_add=True)  # <-- Auto-add timestamp when created (bonus for tracking)

    def __str__(self):  # <-- Special method: What to show in admin UI (e.g., "Book Title by Author")
        return f"{self.name} by {self.author}"