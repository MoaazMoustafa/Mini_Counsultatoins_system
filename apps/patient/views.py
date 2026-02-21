from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from apps.patient.models import Patient
from apps.patient.serializers import PatientSerializer


class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    permission_classes = [IsAuthenticated]
    http_method_names = ["get", "post", "head", "options"]
