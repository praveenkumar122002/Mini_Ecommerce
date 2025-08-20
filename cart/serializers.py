from rest_framework import serializers
from .models import CartItem
from catalog.serializers import ProductSerializer

class CartItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = CartItem
        fields = ("id", "product", "product_id", "quantity", "added_at")

    def create(self, validated_data):
        user = self.context["request"].user
        product_id = validated_data.pop("product_id")
        item, created = CartItem.objects.get_or_create(user=user, product_id=product_id, defaults=validated_data)
        if not created:
            item.quantity += validated_data.get("quantity", 1)
            item.save()
        return item
