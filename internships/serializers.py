from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import InternshipRequest


class StudentSerializer(serializers.ModelSerializer):
    role = serializers.SerializerMethodField()

    class Meta:
        model = get_user_model()
        fields = ['username', 'email', 'role']

    def get_role(self, user):
        groups = [group.name for group in user.groups.all()]
        return groups[0] if groups else None


class InternshipRequestSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)

    class Meta:
        model = InternshipRequest
        fields = ['id', 'student', 'company_name', 'position',
                  'start_date', 'end_date', 'status', 'created_at']
        # 'student' is read-only: the view sets it from request.user, so clients
        # do not have to (and cannot) send it in the JSON payload.
        read_only_fields = ['id', 'status', 'created_at']
