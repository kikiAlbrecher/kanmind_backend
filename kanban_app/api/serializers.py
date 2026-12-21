from rest_framework import serializers
from ..models import Board

class BoardSerializer(serializers.ModelSerializer):
    owner = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Board
        fields = ['id', 'title', 'owner', 'members']
        read_only_fields = ['id']
