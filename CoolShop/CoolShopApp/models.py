from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Category(models.Model):
    category = models.CharField(max_length=150, blank=True, null=True)


class Product(models.Model):
    title = models.CharField(max_length=2500, blank=False)
    description = models.TextField(blank=True)
    create_at = models.TimeField(auto_created=True, auto_now_add=True, blank=False)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, blank=True, null=True)
    shop = models.CharField(max_length=2500000000, blank=False)
    product_image = models.FileField(upload_to="media", verbose_name="product_image" )
    price = models.IntegerField()
    discount = models.IntegerField(blank=True, null=True)



class Wallet(models.Model):
    money = models.ImageField(max_length=100000)



class Advertising(models.Model):
    title = models.CharField(max_length=2555555, blank=False, null=False)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, blank=True, null=True)
    description = models.TextField(blank=False, null=False)
    author = models.ForeignKey(User, on_delete=models.CASCADE, blank=False, null=False)
    urls = models.URLField(blank=True, null=True)
    image_upload_advertising = models.FileField(upload_to="media", verbose_name="ad_image", blank=True, null=True)
    create_at = models.DateTimeField(auto_created=True, auto_now_add=True)



class AdAuthor(models.Model):
    first_name = models.CharField(max_length=150, blank=False, null=False)
    last_name = models.CharField(max_length=150, blank=False, null=False)
    Company_name = models.CharField(max_length=500, blank=False, null=False)
    url_company = models.URLField(blank=False, null=False)
    is_active_author = models.BooleanField(default=False)