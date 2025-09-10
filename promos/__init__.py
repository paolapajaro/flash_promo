from celery.contrib.pytest import celery_app

from promos.celery import app as celery_app

__all__ = ("celery_app",)
