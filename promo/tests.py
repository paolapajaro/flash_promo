import uuid

import pytest
from django.utils import timezone
from rest_framework.test import APIClient

from promo.models import PromoModel
from promos.constants import UserType


@pytest.mark.django_db
class TestPromoModel:

    def setup_method(self):
        self.client = APIClient()
        self.url = "/promos/"

    def test_create_with_custom_values(self):
        promo = PromoModel.objects.create(id=uuid.uuid4(), product_id=uuid.uuid4(), product="Audifonos JBL",
                                          store="JBL",
                                          schedule=timezone.now(), active=True, discount_price=30, status="Available",
                                          user_type=UserType.NEW_USER,
                                          reserved_until=timezone.now()
                                          )
        assert isinstance(promo.id, uuid.UUID)
        assert isinstance(promo.product_id, uuid.UUID)
        assert promo.product == "Audifonos JBL"
        assert promo.store == "JBL"
        assert isinstance(promo.schedule, type(timezone.now()))
        assert promo.active is True
        assert promo.discount_price == 30
        assert promo.status == "Available"
        assert promo.user_type == UserType.NEW_USER
        assert isinstance(promo.reserved_until, type(timezone.now()))

    def create_promo(self, **kwargs):
        data = {
            "product_id": str(uuid.uuid4()),
            "product": "Audífonos JBL",
            "user_type": "frequent buyer",
            "store": "JBL",
            "schedule": timezone.now(),
            "active": True,
            "discount_price": "30.00",
            "status": "Available",
            "reserved_until": timezone.now(),
        }
        data.update(kwargs)
        return PromoModel.objects.create(**data)

    def test_list_promos(self):
        self.create_promo(product="Audífonos JBL")

        response = self.client.get(self.url)
        assert response.status_code == 200

    def test_retrieve_promo(self):
        promo = self.create_promo(product="Producto Test")
        response = self.client.get(f"{self.url}{promo.id}/")
        assert response.status_code == 200
        assert response.json()["product"] == "Producto Test"

    def test_create_promo(self):
        data = {
            "product_id": str(uuid.uuid4()),
            "product": "Nuevo Producto",
            "user_type": "new user",
            "store": "Nike",
            "schedule": timezone.now().isoformat(),
            "active": False,
            "discount_price": "15.00",
            "status": "Available",
            "reserved_until": None,
        }
        response = self.client.post(self.url, data, format="json")
        assert response.status_code == 201
        assert response.json()["product"] == "Nuevo Producto"

    def test_delete_promo(self):
        promo = self.create_promo(product="Borrar Producto")
        response = self.client.delete(f"{self.url}{promo.id}/")
        assert response.status_code == 204
        assert not PromoModel.objects.filter(id=promo.id).exists()

    def test_activate_send_promo_notification_triggers_email_exception(self, mocker):
        """Si status=True y schedule coincide con now → dispara tarea"""
        promo = self.create_promo(product="Promo Activable")
        mock_task = mocker.patch("promo.views.send_notification_email.delay")

        payload = {
            "status": "AVALIBLE",
            "schedule": timezone.now().isoformat(),
            "product": promo.product,
            "product_id": str(promo.product_id),
            "user_type": promo.user_type,
            "store": promo.store,
            "active": promo.active,
            "discount_price": str(promo.discount_price),
            "reserved_until": promo.reserved_until,
        }

        response = self.client.patch(f"{self.url}{promo.id}/activate_send_promo_notification/", payload, format="json")

        assert response.status_code == 400
