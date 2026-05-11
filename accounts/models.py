# accounts/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models
class CustomUser(AbstractUser):
    # 定義角色選項
    ROLE_CHOICES = (
        ('reader', '讀者'),
        ('editor', '編輯'),
        ('admin', '管理者'),
    )
    
    age = models.PositiveIntegerField(null=True, blank=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='reader')

