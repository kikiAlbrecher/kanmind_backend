from rest_framework import serializers
from django.contrib.auth.models import User


class RegistrationSerializer(serializers.ModelSerializer):
    fullname = serializers.CharField(max_length=150, write_only=True)
    repeated_password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ['fullname', 'email', 'password', 'repeated_password']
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
