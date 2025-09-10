from datetime import date

from django.db.models import Q
from django.utils import timezone

from user.models import UserModel
from util.models import UtilModel


def eligible_users(promo):
    type_user = promo.get('user_type')
    distance_store_promo_rule = UtilModel.objects.all().first().distance_store_promo_rule
    users = UserModel.objects.filter(~Q(date_active_promo=date.today()), user_type=type_user,
                                     location__lt=distance_store_promo_rule)
    return users


def update_notified_users(users):
    ids = [user.id for user in users]
    UserModel.objects.filter(id__in=ids).update(date_active_promo=timezone.now())
