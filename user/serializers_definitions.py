from user.serializer import ShoppingCartSerializer

class SerializerDefinitions:
    action_serializers = {
        "add_product_cart": ShoppingCartSerializer,
    }


    @classmethod
    def get(cls, action, default):
        return cls.action_serializers.get(action, default)
