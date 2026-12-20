from django.urls import path
from . import views
urlpatterns = [
    # path('products/', views.ProductAPIView.as_view() ),
    # path('products/<int:pk>/', views.ProductDetailAPIViews.as_view() ),
    
    path('products/', views.ProductListCreateAPIView.as_view()),
    path('products/<int:pk>/', views.ProductDetailAPIView.as_view()),

]