from rest_framework import serializers

from util.models import UtilModel


class UtilSerializer(serializers.ModelSerializer):
    new_users_rule = serializers.IntegerField(default=0, allow_null=False)
    frequent_buyers_rule = serializers.IntegerField(default=0, allow_null=False)
    distance_store_promo_rule = serializers.IntegerField(default=0, allow_null=False)
    limit_time_buy_promo_rule = serializers.IntegerField(default=0, allow_null=False)

    class Meta:
        model = UtilModel
        fields = "__all__"
