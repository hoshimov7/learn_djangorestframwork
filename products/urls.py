from django.urls import path, include

from . import views

from rest_framework.routers import DefaultRouter

router = DefaultRouter()

router.register('products', views.ProductViewset, basename='product' )

urlpatterns = [
    # path('products/', ProductAPIView.as_view()),
    # path('products/', views.ProductListCreateAPIView.as_view() ),
    # path('products/<int:pk>/', views.ProductDetailAPIView.as_view()),

    path('', include(router.urls)),
]