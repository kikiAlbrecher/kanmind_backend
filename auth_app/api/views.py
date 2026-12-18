from rest_framework.views import APIView
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegistrationSerializer, CustomLoginSerializer


class RegistrationView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegistrationSerializer(data=request.data)
        data = {}

        if serializer.is_valid():
            saved_account = serializer.save()
            token, created = Token.objects.get_or_create(user=saved_account)
            data = {
                'user_id': saved_account.id,
                'fullname': saved_account.username,
                'email': saved_account.email,
                'token': token.key
            }

            return Response(data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CustomLoginView(ObtainAuthToken):
    serializer_class = CustomLoginSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        token, created = Token.objects.get_or_create(user=user)

        return Response({
            'token': token.key,
            'user_id': user.id,
            'fullname': user.username,
            'email': user.email
        })


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        token = Token.objects.filter(user=request.user).first()

        if not token:
            return Response({'error': 'Logout failed. No token found.'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            token.delete()
        except Exception:
            return Response(
                {'error': 'Logout failed. Token could not be deleted.'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        return Response({'detail': 'You are logged out. Your token was deleted.'}, status=status.HTTP_200_OK)
