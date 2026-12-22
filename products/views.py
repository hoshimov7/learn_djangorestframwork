from django.shortcuts import render, get_object_or_404
from rest_framework.views import APIView
from .serializers import ProductSerializer
from .models import Product

from rest_framework import status
from rest_framework.response import Response

from rest_framework import generics, mixins
from rest_framework.viewsets import ModelViewSet


# filter lar shu erda 
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from .filters import ProductFilter
from .pagination import ProductPagination

class ProductViewset(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    pagination_class = ProductPagination
    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter
    ]

    # filterset_fields = ['price', 'quantity']
    # filterset_fields = ProductFilter          
  
    filterset_class = ProductFilter
    search_fields = ['name']
    ordering_fields = ['price', 'quantity', 'name']
    ordering = ['-id']







# class ProductListCreateAPIView(generics.ListCreateAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer


# class ProductDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer









#----------------------------------------------------------

# class ProductListCreateAPI(
#     mixins.ListModelMixin,
#     mixins.CreateModelMixin,
#     generics.GenericAPIView
# ):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer

#     def get(self, request):
#         return self.list(request)
#     def post(self, request):
#         return self.create(request)


# class ProductDetailAPIView(
#     generics.GenericAPIView,
#     mixins.DestroyModelMixin,
#     mixins.RetrieveModelMixin,
#     mixins.UpdateModelMixin
# ):
#     queryset = Product.objects.all()
#     serializer_class=ProductSerializer

#     def get(self, request, pk):
#         return self.retrieve(request, pk=pk)

#     def put(self, request, pk):
#         return self.update(request, pk=pk)
    
#     def patch(self, request, pk):
#         return self.partial_update(request, pk=pk)
    
#     def delete(self, request, pk):
#         return self.destroy(request, pk=pk)
            







#---------------------------------------------------------------------------------------



# 
# class ProductAPIView(APIView):
    # def get(self, request ):
        # product = Product.objects.all()
# 
        # serializer = ProductSerializer(product, many=True)
        # return Response(serializer.data)
# 
    # 
    # def post(self, request):
        # serializer = ProductSerializer(data=request.data)
        # if serializer.is_valid():
            # serializer.save()
            # return Response(serializer.data, status=status.HTTP_201_CREATED)
        # return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
# 
# 
# class ProductDetailAPIView(APIView):
# 
    # def get(self, request, pk):
        # product = get_object_or_404(Product, pk=pk)
        # serializer = ProductSerializer(product)
        # return Response(serializer.data)
# 
    # def put(self, request, pk):
        # product = get_object_or_404(Product, pk=pk)
        # serializer = ProductSerializer(product, data=request.data)
        # serializer.is_valid(raise_exception=True)
        # serializer.save()
        # return Response(serializer.data)
    # def patch(self, request, pk):
        # product = get_object_or_404(Product, pk=pk)
        # serializers = ProductSerializer(product, data=request.data, partial=True)
        # serializers.is_valid(raise_exception=True)
        # serializers.save()
        # return Response(serializers.data)
# 
    # def delete(self, request, pk):
        # product = get_object_or_404(Product, pk=pk)
        # product.delete()
        # return Response(status=status.HTTP_204_NO_CONTENT)