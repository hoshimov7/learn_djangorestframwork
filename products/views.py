from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .serializers import ProductSerializer as ProductSerializers
from .models import Product

from rest_framework.decorators import action
from django.db.models import Sum, F



from rest_framework.viewsets import ModelViewSet

class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializers

    @action(detail=False, methods=['get'])
    def report(self, request):
        product = self.get_queryset()

        total = product.aggregate(
            value=Sum(F('price') * F('quantity')))['value']
        return Response({
            'total_products': product.count(),
            'total_value': total or 0 
        })




































from rest_framework import generics, mixins





class ProductListCreateAPIView(generics.ListCreateAPIView):
    queryset = Product
    serializer_class = ProductSerializers


class ProductDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product
    serializer_class = ProductSerializers





















#//////////////////// kals yardaminda /////////////////////////

# class ProductListCreateAPIView(
#     mixins.CreateModelMixin,
#     mixins.ListModelMixin,
#     generics.GenericAPIView
#     ):

#     queryset = Product.objects.all()
#     serializer_class = ProductSerializers

#     def get(self, request):
#         return self.list(request)
#     def post(self, request):
#         return self.create(request)

# class ProductDetailAPIView(
#     mixins.RetrieveModelMixin,
#     mixins.UpdateModelMixin,
#     mixins.DestroyModelMixin,
#     generics.GenericAPIView
#     ):

#     queryset = Product
#     serializer_class = ProductSerializers

#     def get(self,  request, pk):
#         return self.retrieve(request, pk=pk)
#     def put(self, request, pk):
#         return self.update(request, pk=pk)
#     def patch(self, request, pk):
#         return self.partial_update(request, pk=pk)
#     def delete(self, request, pk):
#         return self.destroy(request, pk=pk)
    



    





























#///////////////////////// qolda yasalgan //////////////////////////////////////


# class ProductAPIView(APIView):
#     def get(self, request):
#         products = Product.objects.all()
#         serializer = ProductSerializers(
#             products, many=True
#         )
#         return Response(serializer.data)
#     def post(self, request):
#         serializer = ProductSerializers(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# class ProductDetailAPIViews(APIView):
#     def get(self, request, pk):
#         product = get_object_or_404(Product, pk=pk)
#         serializer = ProductSerializers(product)
#         return Response(serializer.data)

#     def put(self, request, pk):
#         product = get_object_or_404(Product, pk=pk)
#         serializer = ProductSerializers(product, data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data)

#     def patch(self, request, pk):
#         product = get_object_or_404(Product, pk=pk)
#         serializer = ProductSerializers(
#             product,
#             data=request.data,
#             partial=True
#         )
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data)

#     def delete(self, request, pk):
#         product = get_object_or_404(Product, pk=pk)
#         product.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)

        

