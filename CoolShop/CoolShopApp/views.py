from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import  login, logout
from .forms import *
from .models import Product, AdAuthor
from django.contrib import messages
# Create your views here.
#Гл
def Home(request):
    user = request.user
    advirtising = Advertising.objects.all()
    return render(request, 'CoolShopApp/HomePage.html', {
        'user': user,
        'ad': advirtising
    })


#Страница магазина/The Shop Page
def Shop(request):
    product = Product.objects.all()
    user = request.user
    return render(request, 'CoolShopApp/Shop.html', {'product': product,
                                                                         'user': user})

#Выход пользователя/Logaut User
def logaut_user(request):
    user = request.user
    if user.is_active:
        logout(request)
        return redirect('home')


#Создать продукт/Create product
def Create_product(request):
    if request.method == 'POST':
        form = PostProducts(request.POST, request.FILES)
        print(f"Принет POST: {request.POST} ")
        if form.is_valid():
            print("Форма валидна")
            form.save(commit=True)
            return redirect("shop")
        else:
            print(f"Форма не валидна {form.errors}")
            form = PostProducts()
            return render(request, 'CoolShopApp/create_product.html', {'form': form})
    else:
        form = PostProducts()
        return render(request, 'CoolShopApp/create_product.html', {'form': form})

#Профиль Пользователя/User profile
def Author(request):
    user = request.user
    username = user.get_username()
    return render(request, 'CoolShopApp/Author.html', {'username': username})


#Авторизация/Authorization
def Auth(request):
    if request.method == 'POST':
        form = AuthForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            print("Форма не валидна")
            if user is not None:
                if user.is_active:
                    login(request, user)
                    return redirect("home")
                else:
                    print(f"Аккаунт {user.get_username()} не активен ")
            else:
                return redirect("auth")
        else:
            print(f"Ошибка формы {form.errors}")
            return render(request, 'CoolShopApp/Authorisation.html', {'form': form})
    else:
        form = AuthForm()
        return render(request, 'CoolShopApp/Authorisation.html', {'form': form})


#Регистрация/Registration
def Reg(request):
    if request.method == 'POST':
        form = CreateUser(request.POST)
        if form.is_valid():
            form.save(commit=True)
            messages.success(request, "Регистрация успешно пройдена")
            return redirect("auth")
        else:
            print(f"Ошибка формы {form.errors}")
            return render(request, 'CoolShopApp/Regestration.html', {'form': form})
    else:
        form = CreateUser()
        return render(request, 'CoolShopApp/Regestration.html', {'form': form})



#Страница Продукта/Product page
def product_page(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    user = request.user
    return render(request, 'CoolShopApp/product_page.html', {'product': product, 'user': user})


#Корзина/cart
def cart_views(request):
    cart = request.session.get('cart', {})
    product = Product.objects.all()

    cart_items = []
    total_price = 0

    for product_id, quantity in cart.items():
        try:
            product = get_object_or_404(Product, id=product_id)
            subtotal = total_price * quantity
            total_price += subtotal

            cart_items.append({
                'product': product,
                'subtotal': subtotal,
                'quantity': quantity
            })
        except Product.DoesNotExist:
            del cart[product_id]
            request.session['cart'] = cart

    return render(request, 'CoolShopApp/cart_detail.html',
                  {'cart_items': cart_items,
                   'total_price': total_price,
                   'product': product}
                  )


#Добавить в корзину/add to cart
def add_to_card(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = request.session.get('cart', {})

    product_id_str = str(product_id)
    if product_id_str in cart:
        cart[product_id_str] += 1
    else:
        cart[product_id_str] = 1

    request.session['cart'] = cart
    messages.success(request, f'Товар "{product.title}" добавлен в корзину')
    return redirect('cart')


#Удалить из корзины/remove from cart
def remove_from_cart(request, product_id):
    product_id_str = str(product_id)
    cart = request.session.get('cart', {})

    if product_id_str in cart:
        del cart[product_id_str]
        request.session['cart'] = cart
        messages.success(request, 'товар удален')
    return redirect('cart')


#обнавить корзину/update cart
def update_from_cart(request, product_id):
    if request.method == "POST":
        quantity = int(request.POST.get('quantity', 1))
        cart = request.session.get('cart', {})

        if quantity <= 0:
            cart.pop(str(product_id), None)
        else:
            cart[str(product_id)] = quantity

        request.session['cart'] = cart
    return redirect('cart')


#Удалить продукт/delite product
def delite_product_page(request, product_id):
    user = request.user

    if user.is_active:
        product = get_object_or_404(Product, id=product_id)
        if product_id is not None:
            product.delete()
            return redirect("shop")
        return redirect("shop")


#Купить продукт/buy the product
def buy_product(request, product_id):
    product_id_str = str(product_id)
    product = get_object_or_404(Product, id=product_id)
    cart = request.session.get('cart', {})

    if product_id_str in cart:
        messages.success(request, f"Продукт {product.title} ")
        del cart[product_id_str]
        request.session['cart'] = cart
        return redirect("cart")
    return redirect("cart")


#Страница перехода на регистрацию рекламного пользователя/Advertising user registration transition page
def Advertising_trans(request):
    auth = AdAuthor
    if auth.is_active_author:
        return redirect("CreateAd")
    return render(request, 'CoolShopApp/Advertising-Transition.html')


#Создать рекламный профиль/Create an advertising profile
def Advertising_author_create(request):
    if request.method == "POST":
        form = AuthorAdvertising(request.POST)
        if form.is_valid():
            author = form.save(commit=True)
            if author.is_authenticated:
                return redirect("CreateAd")
            return redirect("home")
    else:
        form = AuthorAdvertising
        return render(request, 'CoolShopApp/Advertising-author-create.html', {'form': form})


#Создать рекламный пость/Create an advertising post
def CreateAd(request):
    if request.method == 'POST':
        form = CreateAD(request.POST, request.FILES)
        if form.is_valid():
            ad = form.save(commit=False)
            ad.author = request.user
            ad.save()
            return redirect("home")
        else:
            messages.error(request, f"Ошибка формы {form.errors}")
            form = CreateAD()
            return render(request, 'CoolShopApp/CreateAd.html', {'form': form})
    else:
        form = CreateAD()
        return render(request, "CoolShopApp/CreateAd.html", {'form': form})



def are_you_sure(request):
    return render(request, "CoolShopApp/Sure.html")