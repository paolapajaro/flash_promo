from common_structure_microservices.responses import response
from common_structure_microservices.view import get_object_or_404
from django.utils import timezone
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.filters import SearchFilter
from rest_framework.mixins import CreateModelMixin, ListModelMixin, RetrieveModelMixin, DestroyModelMixin
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet

from external_connections.notification_tasks import send_notification_email

from promo.models import PromoModel
from promo.serializer import PromoSerializer


class PromoView(CreateModelMixin, ListModelMixin, GenericViewSet, RetrieveModelMixin, DestroyModelMixin):
    queryset = PromoModel.objects.all()
    lookup_field = 'id'
    serializer_class = PromoSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]

    @action(methods=['post'], url_path="send_promo_notification", detail=False,
            serializer_class=PromoSerializer)
    def send_promo_notification(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        send_notification_email.delay(request.data)
        return Response(response(message="Promo enviada con exito!", status=status.HTTP_200_OK))

    @action(methods=['patch'], url_path="activate_send_promo_notification", detail=True,
            serializer_class=PromoSerializer)
    def activate_send_promo_notification(self, request, id):
        promo = get_object_or_404(PromoModel, id=id)
        serializer = self.get_serializer(instance=promo, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        message = "Promo enviada con exito!"
        if request.data['status'] and request.data['schedule'] == timezone.now():
            send_notification_email.delay(request.data)
            message = "Promo actualizada con exito!"
        return Response(response(message=message, status=status.HTTP_200_OK))
