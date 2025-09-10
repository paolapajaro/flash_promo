import uuid
from datetime import date

import pytest

from user.serializer import UserSerializer


@pytest.mark.django_db
class TestUserSerializer:
    def test_valid_user_with_shopping_cart_and_products(self):
        data = {
            "name": "Paola",
            "email": "paola@example.com",
            "location": "Bogotá",
            "date_active_promo": date.today(),
            "user_type": "NEW_USER",
            "orders": 2,
            "shopping_cart": {
                "id": str(uuid.uuid4()),
                "products": [
                    {
                        "id": str(uuid.uuid4()),
                        "name": "Audífonos JBL",
                        "price": 200,
                        "promo": str(uuid.uuid4()),
                        "discount": 20
                    }
                ],
                "quantity": 1,
                "active_promo": True
            }
        }

        serializer = UserSerializer(data=data)
        assert serializer.is_valid(), serializer.errors
        validated = serializer.validated_data

        assert validated["name"] == "Paola"
        assert validated["orders"] == 2
        assert validated["shopping_cart"]["quantity"] == 1
        assert validated["shopping_cart"]["products"][0]["discount"] == 20

    def test_missing_required_field_fails(self):
        """Si falta un campo obligatorio debe dar error"""
        data = {
            "email": "paola@example.com",
            "location": "Bogotá",
            "date_active_promo": date.today()
        }
        serializer = UserSerializer(data=data)
        assert not serializer.is_valid()
        assert "name" in serializer.errors

    def test_invalid_email_fails(self):
        """Email debe tener formato válido"""
        data = {
            "name": "UserX",
            "email": "not-an-email",
            "location": "Medellín",
            "date_active_promo": date.today(),
        }
        serializer = UserSerializer(data=data)
        assert not serializer.is_valid()
        assert "email" in serializer.errors

    def test_default_values_applied(self):
        """Cuando no envío shopping_cart ni orders, se aplican defaults"""
        data = {
            "name": "Default User",
            "email": "default@example.com",
            "location": "Cali",
            "date_active_promo": date.today(),
        }
        serializer = UserSerializer(data=data)
        assert serializer.is_valid(), serializer.errors
        validated = serializer.validated_data

        assert validated["orders"] == 0
        assert validated["shopping_cart"] == {}  # default vacío
        assert validated["user_type"] == "new user"

    def test_invalid_product_in_shopping_cart(self):
        """Si un producto del carrito está mal definido, falla"""
        data = {
            "name": "User with Bad Product",
            "email": "bad@example.com",
            "location": "Cartagena",
            "date_active_promo": date.today(),
            "shopping_cart": {
                "products": [
                    {
                        "id": str(uuid.uuid4()),
                        "name": "Laptop",
                        # Falta price y promo
                        "discount": 10
                    }
                ]
            }
        }

        serializer = UserSerializer(data=data)
        assert not serializer.is_valid()
        assert "shopping_cart" in serializer.errors
