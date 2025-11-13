from rest_framework import serializers
from .models import  Post
from  accounts.models import CustomUser



class UserSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source = 'user.username')
    class Meta:
        model = CustomUser
        fields = ('id', 'username', 'email')

class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = '__all__'
        read_only_fields = ('id', 'created_at')

