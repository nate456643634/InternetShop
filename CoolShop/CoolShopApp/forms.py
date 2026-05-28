from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User
from .models import Product, Advertising, AdAuthor
from django import forms



class AuthForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'username', 'placeholder': 'Введите username'
    }))
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'password', 'placeholder': 'Введите ваш пароль'
    }))
    class Meta:
        fields = ['username', 'password']
        model = User



class CreateUser(UserCreationForm):
    first_name = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'first_name', 'placeholder': 'Введите ваше имя', 'label': 'Имя: '
    }))
    last_name = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'last_name', 'placeholder': 'Введите вашу фамилию', 'label': 'Фамилия: '
    }))
    username = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'user_name', 'placeholder': 'Введите ваш никнейм', 'label': 'Никнейм: '
    }))
    email = forms.EmailField(widget=forms.EmailInput(attrs={
        'class': 'ema_il', 'placeholder': 'Введите ваш email', 'label': 'email: '
    }))
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'pass_word1', 'placeholder': "Введите ваш пароль", 'label': 'Пароль: '
    }))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'pass_word2', 'placeholder': "Повторите ваш пароль", 'label': 'Пароль2: '
    }))
    class Meta:
        fields = ['first_name', 'last_name', 'username', 'email', 'password1', 'password2']
        model = User



class PostProducts(forms.ModelForm):
    title = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'title-product', 'placeholder': 'Название Продукта'
    }))
    description = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'description-product', 'placeholder': 'Описание'
    }))
    shop = forms.URLField(widget=forms.TextInput(attrs={
        'class': 'shop-product', 'placeholder': 'Ссылка на магазин'
    }))
    product_image = forms.FileField(widget=forms.FileInput(attrs={
        'class': 'image-product', 'placeholder': 'Изабражение'
    }))
    price = forms.IntegerField(widget=forms.NumberInput(attrs={
        'class': 'price-product', 'placeholder': 'Цена'
    }))
    class Meta:
        fields = ['title', 'description', 'shop', 'product_image', 'price']
        model = Product



class PostAdvertising(forms.ModelForm):
    title = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'title-advertising', 'placeholder': 'Заголовок рекламы'
    }))
    description = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'description-ad', 'placeholder': 'Описание Товара'
    }))
    urls = forms.URLField(widget=forms.URLInput(attrs={
        'class': 'url-ad', 'placeholder': 'Ссылка на товар'
    }))
    image_upload = forms.ImageField(widget=forms.FileInput(attrs={
        'class': 'image-ad', 'placeholder': 'рекламный баннер'
    }))
    class Meta:
        fields = ['title', 'description', 'urls', 'image_upload']
        model = Advertising



class AuthorAdvertising(UserCreationForm):
    first_name = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'author-name', 'placeholder': 'Введите ваше имя'
    }))
    last_name = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'last_name-author', 'placeholder': 'Введите вашу фамилию'
    }))
    company_name = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'company-name', 'placeholder': 'Введите название компании'
    }))
    url_company = forms.URLField(widget=forms.URLInput(attrs={
        'class': 'url-company', 'placeholder': 'Введите ссылку на вашу компанию'
    }))
    class Meta:
        fields = ['first_name', 'last_name', 'company_name', 'url_company']
        model = AdAuthor



class CreateAD(forms.ModelForm):
    title = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'title', 'placeholder': 'Введите заголовок рекламы'
    }))
    description = forms.CharField(widget=forms.Textarea(attrs={
        'rows': 5, 'class': 'form-control'
    }))
    urls = forms.URLField(widget=forms.URLInput(attrs={
        'class': 'url_class', 'placeholder': 'Ссылка компании'
    }))
    image_upload_advertising = forms.ImageField(widget=forms.FileInput(attrs={
        'class': 'image_upload_advertising'
    }))
    class Meta:
        fields = ['title', 'description', 'urls', 'image_upload_advertising']
        model = Advertising