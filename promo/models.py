import uuid
from datetime import timedelta

from django.db import models
from django.db import transaction
from django.utils import timezone

from promos.constants import PromoStatus, UserType


class PromoModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    product_id = models.UUIDField(default=uuid.uuid4, editable=False)
    product = models.CharField(max_length=100)
    user_type = models.CharField(choices=UserType, default=UserType.FREQUENT_BUYER)
    store = models.TextField()
    schedule = models.DateTimeField()
    active = models.BooleanField(default=False)
    discount_price = models.DecimalField(max_digits=5, decimal_places=2)
    status = models.CharField(choices=PromoStatus, default=PromoStatus.AVAILABLE)
    reserved_until = models.DateTimeField(null=True, blank=True)

    def reserve(self, promo_id, minutes=1) -> bool:
        now = timezone.now()
        with (transaction.atomic()):
            promo = PromoModel.objects.select_for_update().get(id=uuid.UUID(promo_id))
            #Este if hay que preguntar por exactamente la fecha y la hora actual
            if promo.status == PromoStatus.AVAILABLE or (promo.status == PromoStatus.RESERVED and promo.reserved_until < now):
                promo.status = PromoStatus.RESERVED
                promo.reserved_until = now + timedelta(minutes=minutes)
                promo.save()
                return True
            else:
                return False

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["product_id", "product", "store"], name="unique_product_by_store")
        ]
