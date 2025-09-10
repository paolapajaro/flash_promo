from django.db import models

class UtilModel(models.Model):
    new_users_rule = models.IntegerField(default=0)
    frequent_buyers_rule = models.IntegerField(default=0)
    distance_store_promo_rule = models.IntegerField(default=0)
    limit_time_buy_promo_rule = models.IntegerField(default=0)

    class Meta:
        app_label = "util"