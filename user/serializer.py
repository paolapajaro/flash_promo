import uuid

from common_structure_microservices.exception import GenericMicroserviceError
from rest_framework import serializers, status

from promo.models import PromoModel
from promos.constants import UserType, PromoStatus
from user.models import UserModel
from util.models import UtilModel


class ProductSerializer(serializers.Serializer):
    id = serializers.UUIDField()
    name = serializers.CharField(max_length=100)
    price = serializers.IntegerField()
    promo = serializers.UUIDField()
    discount = serializers.IntegerField()


class ShoppingCartSerializer(serializers.Serializer):
    id = serializers.UUIDField(default=uuid.uuid4)
    products = serializers.ListSerializer(child=ProductSerializer(), required=False, default=list)
    quantity = serializers.IntegerField(default=0)
    id_promo = serializers.UUIDField(default=uuid.uuid4, required=False, allow_null=True)
    active_promo = serializers.BooleanField(default=False)

    def add_shopping_cart(self, data, user_id):
        instance = UserModel.objects.get(id=user_id)
        if data.get('id_promo', None) is not None:
            reserved = PromoModel().reserve(promo_id=data.get('id_promo'))
            if not reserved:
                raise GenericMicroserviceError(
                    detail="La promoción expiró, pero podrás seguir comprando el producto, sin el descuento",
                    status=status.HTTP_409_CONFLICT)
            else:
                data["active_promo"] = True

        user = super().update(instance, data)
        return user

    def add_orders(self, data, user_id):
        rules = UtilModel.objects.first()
        instance = UserModel.objects.get(id=user_id)
        instance.orders = instance.orders + 1
        instance.user_type = UserType.FREQUENT_BUYER if instance.user_type is UserType.NEW_USER and instance.orders <= rules.frequent_buyers_rule else instance.user_type
        if not instance.shopping_cart.get("active_promo"):
            self.process_payment()
            instance.shopping_cart = {}
            UserModel.objects.filter(id=user_id).update(**data)
        else:
            promo = PromoModel.objects.get(id=data.get('id_promo'))
            if promo.status is PromoStatus.AVAILABLE:
                raise GenericMicroserviceError(detail="La promoción expiró.",
                                               status=status.HTTP_409_CONFLICT)
            else:
                self.process_payment()
                instance.shopping_cart = {}
                UserModel.objects.filter(id=user_id).update(**data)

        return data["shopping_cart"]

    def process_payment(self):
        # TODO: Aqui se cobraria
        print("Cobro")


class UserSerializer(serializers.ModelSerializer):
    id = serializers.UUIDField(default=uuid.uuid4)
    name = serializers.CharField(max_length=100)
    email = serializers.EmailField(max_length=100)
    location = serializers.CharField(max_length=100)
    date_active_promo = serializers.DateField(default=False)
    user_type = serializers.CharField(max_length=100, default=UserType.NEW_USER)
    shopping_cart = ShoppingCartSerializer(required=False, default={}, allow_null=True)
    orders = serializers.IntegerField(default=0)

    class Meta:
        model = UserModel
        fields = "__all__"

    def update(self, instance, validated_data):
        user = super().update(instance, validated_data)
        return user
