from rest_framework import serializers
from apps.permissions.models import Resource


class ResourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resource
        fields = ('id', 'name', 'description', 'created_at')
        read_only_fields = ('id', 'created_at')
