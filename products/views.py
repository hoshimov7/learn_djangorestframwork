from django.shortcuts import render, get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Product
from .serializers import ProductSerializers

# class ProductAPIView(APIView):
#     def get(self, request):
#         products = Product.objects.all()
#         serializers = ProductSerializers(
#             products, many=True
#         )
#         return Response(serializers.data)
#     def post(self, request):
#         serializer = ProductSerializers(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(
#                 serializer.data, status=status.HTTP_201_CREATED
#             )
#         return Response(
#             serializer.errors,  status=status.HTTP_400_BAD_REQUEST
#         )

# class ProductDetailAPIViews(APIView):
#     def get(self, request, pk):
#         product = get_object_or_404(Product, pk=pk)
#         serializer = ProductSerializers(product)
#         return Response(serializer.data)
    
#     def put(self, request, pk):
#             product = get_object_or_404(Product, pk=pk)
#             serializer = ProductSerializers(product, data=request.data)
#             serializer.is_valid(raise_exception=True)
#             serializer.save()
#             return Response(serializer.data)

#     def patch(self, request, pk):
#             product = get_object_or_404(Product, pk=pk)
#             serializer = ProductSerializers(product, data=request.data, partial=True)
#             serializer.is_valid(raise_exception=True)
#             serializer.save()
#             return Response(serializer.data)
    

#     def delete(self, request, pk):
#             product = get_object_or_404(Product, pk=pk)
#             product.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)



from rest_framework import generics, mixins

# class ProductListCreateAPIView(
#      mixins.ListModelMixin,
#      mixins.CreateModelMixin,
#      generics.GenericAPIView
#      ):

#     queryset = Product.objects.all()
#     serializer_class = ProductSerializers

#     def get(self, request):
#         return self.list(request)
#     def post(self, request):
#         return self.create(request)



# class ProductDetailAPIView(
#      mixins.RetrieveModelMixin,
#      mixins.UpdateModelMixin,
#      mixins.DestroyModelMixin,
#      generics.GenericAPIView
#     ):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializers

#     def get(self, request, pk):
#          return self.retrieve(request, pk=pk)
#     def put(self, request, pk):
#          return self.update(request, pk=pk)
#     def patch(self, request, pk):
#          return self.partial_update(request=request, pk=pk)
#     def delete(self, request, pk):
#          return self.destroy(request, pk=pk)



class ProductListCreateAPIView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializers

class ProductDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializers

     