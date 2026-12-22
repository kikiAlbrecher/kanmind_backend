from django.contrib.auth.models import User
from rest_framework import viewsets, status, generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from ..models import Board, Task
from .permissions import IsBoardOwnerOrReadOnly
from .serializers import BoardSerializer, EmailCheckSerializer, TaskSerializer


class BoardViewSet(viewsets.ModelViewSet):
    serializer_class = BoardSerializer
    permission_classes = [IsAuthenticated, IsBoardOwnerOrReadOnly]

    def get_queryset(self):
        return Board.objects.filter(members=self.request.user)

    def perform_create(self, serializer):
        board = serializer.save(owner=self.request.user)
        board.members.add(self.request.user)

    def perform_update(self, serializer):
        board = serializer.save()
        board.members.add(board.owner)


class EmailCheckView(generics.GenericAPIView):
    serializer_class = EmailCheckSerializer
    permission_classes = [IsAuthenticated]

    def get(self, request):
        email = request.query_params.get('email', '').strip()
        user = User.objects.filter(email__iexact=email).first()

        if not user:
            return Response({'error': 'This email does not exist.'}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.get_serializer(user)

        return Response(serializer.data, status=status.HTTP_200_OK) 


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Task.objects.filter(board__members=self.request.user)