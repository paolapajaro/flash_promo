import pytest
from util.models import UtilModel

@pytest.mark.django_db
class TestUtilModel:

    def test_create_with_defaults(self):
        util = UtilModel.objects.create()

        assert util.new_users_rule == 0
        assert util.frequent_buyers_rule == 0
        assert util.distance_store_promo_rule == 0
        assert util.limit_time_buy_promo_rule == 0

    def test_create_with_custom_values(self):
        util = UtilModel.objects.create(
            new_users_rule=10,
            frequent_buyers_rule=20,
            distance_store_promo_rule=30,
            limit_time_buy_promo_rule=40,
        )
        assert util.new_users_rule == 10
        assert util.frequent_buyers_rule == 20
        assert util.distance_store_promo_rule == 30
        assert util.limit_time_buy_promo_rule == 40

    def test_update_values(self):
        util = UtilModel.objects.create()
        util.new_users_rule = 5
        util.frequent_buyers_rule = 15
        util.save()

        util.refresh_from_db()
        assert util.new_users_rule == 5
        assert util.frequent_buyers_rule == 15