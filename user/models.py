import uuid

from django.db import models

from promos.constants import UserType


class UserModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    location = models.CharField(max_length=100)
    date_active_promo = models.DateTimeField()
    user_type = models.CharField(choices=UserType, default=UserType.FREQUENT_BUYER)
    shopping_cart = models.JSONField(default=dict)
    orders = models.IntegerField(default=0)

    class Meta:
        app_label = "user"