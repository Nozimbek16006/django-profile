from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid
import re

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('teacher', 'Teacher'),
    )
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    username = models.CharField(max_length=255, unique=True)
    email = models.EmailField()
    first_name = models.CharField(max_length=150, blank=True, null=True)
    last_name = models.CharField(max_length=150, blank=True, null=True)
    role = models.CharField(choices=ROLE_CHOICES, default='student')
    profile_image = models.ImageField(upload_to="profile_images/", blank=True, null=True)
    about = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    @property
    def course_year(self):
        match = re.search(r'(?<!\d)(23|24|25|26)(?!\d)', self.username or '')
        if not match:
            return None
        year_code = match.group(1)
        return {
            '23': 4,
            '24': 3,
            '25': 2,
            '26': 1,
        }.get(year_code)

    def __str__(self):
        return self.username

class UserOTP(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    is_used = models.BooleanField(default=False)

    def __str__(self):
        return f"OTP for {self.user.username}"