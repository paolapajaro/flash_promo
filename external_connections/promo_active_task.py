import logging
from datetime import date, datetime

from celery import shared_task
from django.db.models.functions import ExtractHour

from external_connections.notification_tasks import send_notification_email
from promo.models import PromoModel

logger = logging.getLogger(__name__)


@shared_task(bind=True)
def active_the_promo(self):
    today = date.today()
    hour_now = datetime.now().hour
    promos = (PromoModel.objects.filter(schedule__date=today).annotate(hora=ExtractHour("schedule"))
              .filter(hora=hour_now))
    if len(promos):
        promos.update(active=True)
        for promo in promos:
            send_notification_email(promo)

    logger.info(f"Id del task {self.request.id}")
    logger.info(f"Se ejecutó la activación de las promos")
