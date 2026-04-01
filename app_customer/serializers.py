from rest_framework import serializers
from .models import Customer

# Serializer converts complex Django objects into Python-native data types so that they can be rendered as JSON (and vice versa).
class CustomerSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(
        format="%d %B %Y, %I:%M %p",                 # %b or %B → Month name, short form
        read_only=True
        # format="%d-%m-%Y %I:%M %p"                # %H for 24 hour format
    )
    
    class Meta:
        model = Customer
        fields = ('id', 'name', 'address', 'created_at')
