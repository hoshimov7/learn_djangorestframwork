from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Product
        fields = '__all__'

    def validate_price(self, value):
        if value <= 0 :
            raise serializers.ValidationError(
                "Нарх нолдан катта бўлиши керак"
            )
        return value

    def validate_quantity(self, value):
        if value <= 0 :
            raise serializers.ValidationError(
                    "Миқдор манфий бўлмаслиги керак"
            )
        return value

    def validate_name(self, value):
        if len(value) < 3:
            raise serializers.ValidationError(
                 "Ном камида 3 та белгидан иборат бўлсин"
            )
        return value