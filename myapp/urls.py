from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CartViewSet, ProductViewSet, OrderViewSet, OrderItemViewSet, PaymentViewSet, home
from .views import CategoryViewSet, home


router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='product')
router.register(r'category', CategoryViewSet, basename='Category')
router.register(r'cart', CartViewSet, basename='cart')
router.register(r'order', OrderViewSet, basename='Order')
router.register(r'orderItem', OrderItemViewSet, basename='OrderItem')
router.register(r'payment', PaymentViewSet, basename='Payment')

urlpatterns = [
    path('', home, name='home'),
    path('api/', include(router.urls)),
]

