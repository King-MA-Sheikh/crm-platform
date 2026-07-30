from rest_framework import serializers

from .models import EmployeeProfile


class EmployeeProfileSerializer(serializers.ModelSerializer):
    name = serializers.CharField(source="user.first_name")
    email = serializers.CharField(source="user.email")

    class Meta:
        model = EmployeeProfile
        fields = ["name", "email", "role", "authorized_products"]
