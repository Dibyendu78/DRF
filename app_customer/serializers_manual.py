from rest_framework import serializers

from app_customer.models import Customer

class CustomerSerializer_Manual(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=50)
    address = serializers.CharField(max_length=50)
    created_at = serializers.DateTimeField(
        format="%d %b %Y, %I:%M %p",
        read_only=True
    )

    def create(self, validated_data):
        return Customer.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.address = validated_data.get('address', instance.address)
        instance.department = validated_data.get('department', instance.department)
        instance.save()
        return instance
