from django.contrib.auth.models import User
from rest_framework import serializers
from ..models import Board, Task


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
    ticket_count = serializers.SerializerMethodField()
    tasks_to_do_count = serializers.SerializerMethodField()
    tasks_high_prio_count = serializers.SerializerMethodField()

    class Meta:
        model = Board
        fields = ['id', 'title', 'owner_id', 'members', 'member_count', 'ticket_count', 'tasks_to_do_count', 'tasks_high_prio_count']
        read_only_fields = ['id', 'owner_id']

    def get_member_count(self, obj):
        return obj.members.count()

    def get_ticket_count(self, obj):
        return obj.task.count()

    def get_tasks_to_do_count(self, obj):
        return obj.task.filter(status='to-do').count()

    def get_tasks_high_prio_count(self, obj):
        return obj.task.filter(priority='high').count()
    

class EmailCheckSerializer(serializers.ModelSerializer):
    fullname = serializers.CharField(source='username', read_only=True)

    class Meta:
        model = User
        fields = ['id', 'fullname', 'email']


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['id', 'board', 'title', 'description', 'assignee', 'reviewer', 'due_date', 'priority', 'status']
