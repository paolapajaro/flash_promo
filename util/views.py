from rest_framework.viewsets import ModelViewSet

from util.models import UtilModel
from util.serializer import UtilSerializer


class UtilView(ModelViewSet):
    queryset = UtilModel.objects.all()
    serializer_class = UtilSerializer
