import uuid

from rest_framework import serializers

from promo.models import PromoModel
from promos.constants import PromoStatus, UserType


class PromoSerializer(serializers.ModelSerializer):
    id = serializers.UUIDField(default=uuid.uuid4)
    product_id = serializers.UUIDField(default=uuid.uuid4)
    product = serializers.CharField(max_length=100)
    user_type = serializers.ChoiceField(choices=UserType.choices, default=UserType.FREQUENT_BUYER)
    store = serializers.CharField(max_length=100)
    schedule = serializers.DateTimeField()
    active = serializers.BooleanField(default=False)
    discount_price = serializers.DecimalField(max_digits=5, decimal_places=2)
    status = serializers.ChoiceField(choices=PromoStatus.choices, default=PromoStatus.AVAILABLE)
    reserved_until = serializers.DateTimeField(allow_null=True)

    class Meta:
        model = PromoModel
        fields = "__all__"
