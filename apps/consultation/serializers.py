from rest_framework import serializers

from apps.consultation.models import Consultation
from apps.patient.serializers import PatientSerializer


class ConsultationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Consultation
        fields = [
            "id",
            "patient",
            "symptoms",
            "diagnosis",
            "created_at",
            "ai_summary",
        ]
        read_only_fields = ["created_at", "ai_summary"]

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data["patient"] = PatientSerializer(instance.patient).data
        return data
