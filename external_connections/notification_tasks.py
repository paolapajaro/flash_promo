import logging

from celery import shared_task

from user.service import eligible_users, update_notified_users

logger = logging.getLogger(__name__)


@shared_task(bind=True, autoretry_for=(Exception,), retry_backoff=True)
def send_notification_email(self, promo):
    """
    Enviar correos de notificación en background.
    """
    users = eligible_users(promo)
    email_list = [user.email for user in users]
    message = f"Consigue es@s {promo.get('product')} que tanto tiempo llevas esperando, por solo {promo.get('discount_price')}"
    subject = f"Tu promo favorita te esta esperando por tan solo {promo.get('discount_price')}"
    update_notified_users(users)

    """send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        email_list,
        fail_silently=False,
    )"""
    logger.info(f"Id del task {self.request.id}")
    return f"Correo enviado a {len(email_list)} destinatarios"


"""@shared_task(bind=True, autoretry_for=(Exception,), retry_backoff=True)
def send_notification_email_and_update_promo(self, promo):
    users = eligible_users(promo)
    email_list = [user.email for user in users]
    message = f"Consigue es@s {promo.get('product')} que tanto tiempo llevas esperando, por solo {promo.get('discount_price')}"
    subject = f"Tu promo favorita te esta esperando por tan solo {promo.get('discount_price')}"
    update_notified_users(users)

    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        email_list,
        fail_silently=False,
    )
    logger.info(f"Id del task {self.request.id}")
    return f"Correo enviado a {len(email_list)} destinatarios"""""
