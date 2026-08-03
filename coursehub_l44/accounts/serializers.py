from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import InstructorProfile

User = get_user_model()


class InstructorProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = InstructorProfile
        fields = ['bio', 'avatar']
        read_only_fields = ['user']


class UserSerializer(serializers.ModelSerializer):
    confirm_password = serializers.CharField(write_only=True)
    instructor_profile = InstructorProfileSerializer(read_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name',
                  'password', 'confirm_password', 'instructor_profile']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def validate(self, data):
        if data['password'] != data.get('confirm_password'):
            raise serializers.ValidationError({"confirm_password": "Passwords do not match."})
        return data

    def create(self, validated_data):
        password = validated_data.pop('password')
        validated_data.pop('confirm_password')  # validaciistvis mჭირდებოდა, bazashi ar mchirdeba

        user = User.objects.create_user(**validated_data)
        user.set_password(password)
        user.save()

        InstructorProfile.objects.create(user=user)

        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()
