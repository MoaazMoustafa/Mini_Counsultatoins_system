from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from apps.consultation.models import Consultation
from apps.consultation.serializers import ConsultationSerializer
from apps.consultation.services import generate_ai_summary


class ConsultationViewSet(viewsets.ModelViewSet):
    queryset = Consultation.objects.select_related("patient").all()
    serializer_class = ConsultationSerializer
    permission_classes = [IsAuthenticated]
    http_method_names = ["get", "post", "head", "options"]
    filterset_fields = ["patient"]

    @action(detail=True, methods=["post"], url_path="generate-summary")
    def generate_summary(self, request, pk=None):
        consultation = self.get_object()
        summary = generate_ai_summary(
            consultation.symptoms,
            consultation.diagnosis,
        )
        consultation.ai_summary = summary
        consultation.save(update_fields=["ai_summary"])
        serializer = self.get_serializer(consultation)
        return Response(serializer.data, status=status.HTTP_200_OK)
