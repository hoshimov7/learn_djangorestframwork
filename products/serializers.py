from .models import Product
from rest_framework import serializers

class ProductSerializers(serializers.Serializer):
    model = Product
    fields = "__all__"