from django.contrib.auth.models import User
from rest_framework import serializers
from ..models import Board, Task, Comment


class MemberFieldSerializer(serializers.PrimaryKeyRelatedField):
    def use_pk_only_optimization(self):
        return False

    def to_representation(self, value):
        return {
            'id': value.id,
            'fullname': value.username,
            'email': value.email
        }


class CommentSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source='author.username', read_only=True)
    created_at = serializers.DateTimeField(read_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'task', 'author', 'created_at', 'content']
        read_only_fields = ['id', 'task', 'author', 'created_at']


class TaskSerializer(serializers.ModelSerializer):
    assignee = MemberFieldSerializer(read_only=True)
    reviewer = MemberFieldSerializer(read_only=True)
    assignee_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        source='assignee',
        write_only=True,
        allow_null=True,
        required=False
    )
    reviewer_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        source='reviewer',
        write_only=True,
        allow_null=True,
        required=False
    )
    comments = CommentSerializer(many=True, read_only=True)
    comments_count = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = ['id', 'board', 'title', 'description', 'assignee', 'assignee_id',
                  'reviewer', 'reviewer_id', 'due_date', 'priority', 'status', 'comments', 'comments_count']

    def validate(self, data):
        board = data.get(
            'board', self.instance.board if self.instance else None)
        assignee = data.get(
            'assignee', self.instance.assignee if self.instance else None)
        reviewer = data.get(
            'reviewer', self.instance.reviewer if self.instance else None)
        request = self.context.get('request')

        if board:
            if request and not board.members.filter(id=request.user.id).exists():
                raise serializers.ValidationError(
                    {'board': 'You are not a member of this board.'})

            if assignee and not board.members.filter(id=assignee.id).exists():
                raise serializers.ValidationError(
                    {'assignee_id': 'Assignee must be a member of this board.'})

            if reviewer and not board.members.filter(id=reviewer.id).exists():
                raise serializers.ValidationError(
                    {'reviewer_id': 'Reviewer must be a member of this board.'})

        return data

    def get_comments_count(self, obj):
        return obj.comments.count()


class BoardSerializer(serializers.ModelSerializer):
    owner_id = serializers.IntegerField(read_only=True)
    members = MemberFieldSerializer(queryset=User.objects.all(), many=True)
    tasks = TaskSerializer(many=True, read_only=True)
    member_count = serializers.SerializerMethodField()
    ticket_count = serializers.SerializerMethodField()
    tasks_to_do_count = serializers.SerializerMethodField()
    tasks_high_prio_count = serializers.SerializerMethodField()

    class Meta:
        model = Board
        fields = ['id', 'title', 'owner_id', 'member_count', 'members',
                  'ticket_count', 'tasks', 'tasks_to_do_count', 'tasks_high_prio_count']
        read_only_fields = ['id', 'owner_id']

    def get_member_count(self, obj):
        return obj.members.count()

    def get_ticket_count(self, obj):
        return obj.tasks.count()

    def get_tasks_to_do_count(self, obj):
        return obj.tasks.filter(status='to-do').count()

    def get_tasks_high_prio_count(self, obj):
        return obj.tasks.filter(priority='high').count()


class EmailCheckSerializer(serializers.ModelSerializer):
    fullname = serializers.CharField(source='username', read_only=True)

    class Meta:
        model = User
        fields = ['id', 'fullname', 'email']
