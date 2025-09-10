from django.db.models import TextChoices


class UserType(TextChoices):
    NEW_USER = "new user"
    FREQUENT_BUYER = "frequent buyer"


class PromoStatus(TextChoices):
    AVAILABLE = "Available"
    RESERVED = "Reserved"
