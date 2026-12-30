from django.db import models

# Create your models here.
from django.contrib.auth.models import User

class Event(models.Model):
    CATEGORY_CHOICES = [
        ('Tech','Technical Workshop'),
        ('Seminar', 'seminar / Talk'),
        ('cultural', 'suports'),
    ]
    title = models.CharField(max_length=150)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='Tech')
    description = models.TextField()
    date = models.DateField()
    venue = models.PositiveIntegerField(default=50)
    created_by = models.ForeignKey(User,on_delete=models.SET_NULL,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.date})"

    @property
    def seats_left(self):
        return max(self.seats - self.registered_count, 0)