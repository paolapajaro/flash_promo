import os

from celery import Celery
from celery.schedules import crontab

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "promos.settings")

app = Celery("promos")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks(['external_connections'])

app.conf.beat_schedule = {
    "active_the_promo_task": {
        "task": "external_connections.promo_active_task.active_the_promo",
        "schedule": crontab(minute="*"),  # cada hora exacta
    },
}
