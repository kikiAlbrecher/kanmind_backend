from django.contrib.auth.models import User
from rest_framework import serializers
from ..models import Board


class MemberFieldSerializer(serializers.PrimaryKeyRelatedField):
    def to_representation(self, value):
        return {
            'id': value.id,
            'fullname': value.username,
            'email': value.email
        }


class BoardSerializer(serializers.ModelSerializer):
    owner_id = serializers.IntegerField(read_only=True)
    members = MemberFieldSerializer(queryset=User.objects.all(), many=True)
    member_count = serializers.SerializerMethodField()

    class Meta:
        model = Board
        fields = ['id', 'title', 'owner_id', 'members', 'member_count']
        read_only_fields = ['id', 'owner_id']

    def get_member_count(self, obj):
        return obj.members.count()


class EmailCheckSerializer(serializers.ModelSerializer):
    fullname = serializers.CharField(source='username', read_only=True)

    class Meta:
        model = User
        fields = ['id', 'fullname', 'email']
