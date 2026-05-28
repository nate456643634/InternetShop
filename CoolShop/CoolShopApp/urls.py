from django.urls import path
from .views import *
urlpatterns = [
    path('', Home, name="home"),
    path('shop', Shop, name="shop" ),
    path('create_product', Create_product, name="create_product"),
    path('author', Author, name="author"),
    path('auth', Auth, name="auth"),
    path('reg', Reg, name='reg'),
    path('delite', logaut_user, name='logaut'),
    path('cart', cart_views, name="cart"),
    path('ad-trans', Advertising_trans, name="ad-trans"),
    path('advertising-author-create', Advertising_author_create, name="ad-create-author"),
    path('create_ad', CreateAd, name="CreateAd"),
    path('are_you_sure', are_you_sure, name="AreYouSure"),



    path('add/<int:product_id>', add_to_card, name="add_to_cart"),
    path('remove/<int:product_id>', remove_from_cart, name="remove_from_cart"),
    path('update/<int:product_id>', update_from_cart, name="update_cart"),
    path('delite/<int:product_id>', delite_product_page, name="delite_product_page"),
    path('buy/<int:product_id>', buy_product, name="buy"),
    path('product_page/<int:product_id>', product_page, name="product_page")
]