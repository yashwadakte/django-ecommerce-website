from django.urls import path
from .views import *

urlpatterns = [
    path('', product_list),
    path('product/<slug:slug>/', product_detail),
    path('add-to-cart/<int:id>/', add_to_cart),
    path('cart/', cart_view),
    path('remove/<int:id>/', remove_from_cart),
    path('checkout/', checkout),
    path('contact/', contact_view),  # ✅ NEW
]