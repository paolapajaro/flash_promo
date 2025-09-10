from common_structure_microservices.responses import response
from django_filters.rest_framework.backends import DjangoFilterBackend
from rest_framework.decorators import action
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework.mixins import CreateModelMixin, ListModelMixin, RetrieveModelMixin, DestroyModelMixin
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet

from user.models import UserModel
from user.serializer import UserSerializer, ShoppingCartSerializer
from user.serializers_definitions import SerializerDefinitions


class UserView(CreateModelMixin, ListModelMixin, GenericViewSet, RetrieveModelMixin, DestroyModelMixin):
    queryset = UserModel.objects.all()
    lookup_field = 'id'
    serializer_class = UserSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter, SearchFilter]

    @action(methods=['patch'], url_path="add_product_cart", detail=True, serializer_class=ShoppingCartSerializer)
    def add_product_cart(self, request, id):
        serializer_class = SerializerDefinitions.get(self.action, self.serializer_class)
        serializer = serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        respond = serializer.add_shopping_cart(request.data, id)
        return Response(response(data=respond, message="Producto Agreggado al carrito!"))

    @action(methods=['put'], url_path="buy_order", detail=True, serializer_class=ShoppingCartSerializer)
    def buy_order(self, request, id=None):
        serializer_class = SerializerDefinitions.get(self.action, self.serializer_class)
        serializer = serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        respond = serializer.add_orders(data=request.data, user_id=id)
        return Response(response(data=respond, message="Compra realizada con exito!"))
