from rest_framework.routers import DefaultRouter

from apps.consultation.views import ConsultationViewSet

router = DefaultRouter()
router.register("consultations", ConsultationViewSet)

urlpatterns = router.urls
