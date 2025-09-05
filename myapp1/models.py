from django.db import models
# Create your models here.
from django.db import models
from django.contrib.auth.models import User
CATEGORY_CHOICES = [
    ('Food', 'Food'),
    ('Clothes', 'Clothes'),
    ('Books', 'Books'),
    ('Household', 'Household'),
    ('Others', 'Others'),
]

STATUS_CHOICES = [
    ('Available', 'Available'),
    ('Requested', 'Requested'),
    ('Donated', 'Donated'),
]

class Item(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    image = models.ImageField(upload_to='uploads/', blank=True, null=True)
    location = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Available')
    donated_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

# ✅ Add this BELOW the Item model:
class ItemImage(models.Model):
    item = models.ForeignKey(Item, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='uploads/multiple/')

    def __str__(self):
        return f"Image for {self.item.title}"
class Request(models.Model):
    item = models.ForeignKey(Item, on_delete=models.CASCADE)
    requester_name = models.CharField(max_length=100)
    contact_number = models.CharField(max_length=15)
    request_date = models.DateTimeField(auto_now_add=True)
    is_approved = models.BooleanField(default=False)
    is_anonymous = models.BooleanField(default=False)

# pickup/models.py
class Pickup(models.Model):
    request = models.OneToOneField(Request, on_delete=models.CASCADE)
    otp = models.CharField(max_length=6)
    is_verified = models.BooleanField(default=False)
    verified_on = models.DateTimeField(null=True, blank=True)


