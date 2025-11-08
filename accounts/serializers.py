from django.contrib.auth import get_user_model
from rest_framework import serializers

User = get_user_model()

class UserCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    class Meta:
        model = User
        fields = ["username", "email", "password"]

    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("This username is already taken.")
        return value

    def create(self, validated_data):
        # create_user hashes the password
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data.get("email") or None,
            password=validated_data["password"],
        )
        # If you added a role field to User (e.g., AbstractUser extension)
        if hasattr(user, "role") and not user.role:
            user.role = "patient"
            user.save(update_fields=["role"])
        return user
