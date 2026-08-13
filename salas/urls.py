
from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import ShowViewSet, ReservationViewSet
from .reservation_types_views import reservation_types_list_create, reservation_types_detail
from .shows_services_views import show_services_list_create, show_services_detail

router = DefaultRouter()
router.register(r"marcas", ShowViewSet, basename="marcas")
router.register(r"vehiculos", ReservationViewSet, basename="vehiculos")

urlpatterns = [
    # Mongo
    path("reservation-types/", reservation_types_list_create),
    path("reservation-types/<str:id>/", reservation_types_detail),
    path("show-services/", show_services_list_create),
    path("show-services/<str:id>/", show_services_detail),
]

urlpatterns += router.urls