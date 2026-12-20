from django.urls import path
from . import views

from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(
    'products',
    views.ProductViewSet,
    basename="product"
)

# urlpatterns = router.urls

urlpatterns = [
    # path('products/', views.ProductAPIView.as_view() ),
    # path('products/<int:pk>/', views.ProductDetailAPIViews.as_view() ),

    
    # path('products/', views.ProductListCreateAPIView.as_view()),
    # path('products/<int:pk>/', views.ProductDetailAPIView.as_view()),
]
urlpatterns += router.urls