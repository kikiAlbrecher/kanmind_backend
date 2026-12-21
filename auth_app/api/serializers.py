from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework import serializers
from rest_framework.authtoken.serializers import AuthTokenSerializer


class RegistrationSerializer(serializers.ModelSerializer):
    fullname = serializers.CharField(max_length=150, write_only=True)
    repeated_password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ['id', 'fullname', 'email', 'password', 'repeated_password']
        extra_kwargs = {
            'password': {
                'write_only': True,
                'min_length': 8
            }
        }

    def validate_fullname(self, value):
        value = value.strip()

        if not value or ' ' not in value:
            raise serializers.ValidationError(
                {'error': 'Please enter your first and your last name.'})
        return value

    def validate_email(self, value):
        value = value.strip()

        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(
                {'error': 'Email already exists.'}
            )
        return value

    def validate(self, data):
        if data['password'] != data['repeated_password']:
            raise serializers.ValidationError(
                {'repeated_password': 'Passwords do not match.'}
            )
        return data

    def create(self, validated_data):
        validated_data.pop('repeated_password')

        account = User(
            username=validated_data['fullname'], email=validated_data['email'])
        account.set_password(validated_data['password'])
        account.save()

        return account


class CustomLoginSerializer(AuthTokenSerializer):
    username = None
    email = serializers.EmailField(write_only=True)

    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')

        try:
            user = User.objects.get(email__iexact=email)
        except User.DoesNotExist:
            raise serializers.ValidationError('Unable to log in with provided credentials.')

        user = authenticate(request=self.context.get('request'), username=user.username, password=password)

        if not user:
            raise serializers.ValidationError('Unable to log in with provided credentials.')

        attrs['user'] = user
        return attrs
