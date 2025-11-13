from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from .models import CustomUser


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)
    
    class Meta:
        model = CustomUser
        fields = ["username", "email", "password", "confirm_password"]
    
    def validate(self, data):
        print("before", data)
        confirm = data.pop("confirm_password")
        password = data.get("password")
        if confirm != password:
            raise serializers.ValidationError("passwords do not match")
        data["password"] = make_password(password)
        print("after", data)
        return data

class LoginSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = "__all__"