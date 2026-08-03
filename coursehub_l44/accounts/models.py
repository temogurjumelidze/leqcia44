from django.db import models
from django.contrib.auth.models import User


class InstructorProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='instructor_profile')
    bio = models.CharField(max_length=200, blank=True)
    avatar = models.ImageField(upload_to='profile/', default='profile/photo.jpg', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Instructor profile of {self.user.username}"
