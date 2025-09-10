from django.urls import path, include
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)
from rest_framework.routers import DefaultRouter

from promo.views import PromoView
from user.views import UserView
from util.views import UtilView

router = DefaultRouter()
router.register(r'users', UserView, basename='users')
router.register(r'promos', PromoView)
router.register(r'utils', UtilView)

urlpatterns = [
    path('', include(router.urls)),

    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),

    path('api/docs/swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/docs/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]
