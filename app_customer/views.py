from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework.decorators import api_view
from rest_framework import status

from .serializers import CustomerSerializer
from .serializers_manual import CustomerSerializer_Manual
from .models import Customer

from django.db.models.query import QuerySet

@api_view(['POST'])
def register_customer(request: Request):
    name = request.data.get('name')
    address = request.data.get('address')
    department = request.data.get('department')
    
    # Perform validation or any other logic you need
    if not all([name, address, department]):
        return Response({"error": "All fields are required."}, status=status.HTTP_400_BAD_REQUEST)
    else:
        # Save the input to the UserProfile model
        customer_created = Customer(name=name, address=address, department=department)
        customer_created.save()
    
    # Example response data
    response_data = {
        "message": "Customer registered successfully!",
        "customer": {
            "name": name,
            "department": department
        }
    }
    
    return Response(response_data, status=status.HTTP_201_CREATED)

@api_view(['GET'])
def display_customer(request):
    if request.method == 'GET':
        customers: QuerySet = Customer.objects.all()
        serializer = CustomerSerializer_Manual(customers, many=True)
        # serializer: CustomerSerializer = CustomerSerializer(customers, many=True)
        return Response(serializer.data, status=201)

# What happens internally?
# Queryset fetched from DB
# Serializer loops over each object
# Converts each object → dictionary
# Returns list of dictionaries as JSON

@api_view(['PATCH'])
def update_patch_api(request: Request, pk=None):
    try:
        # Fetch the customer instance based on the primary key (id)
        customer: Customer = Customer.objects.get(pk=pk)
    except Customer.DoesNotExist:
        return Response({'error': 'Customer not found'}, status=status.HTTP_404_NOT_FOUND)

    # Use partial=True to allow partial updates (only updating the 'name' field)
    serializer: CustomerSerializer = CustomerSerializer(customer, data=request.data, partial=True)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    else:
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
def update_put_api(request: Request):
    pk = request.data.get('id')
    if not pk:
        return Response({'error': 'ID not provided'}, status=status.HTTP_400_BAD_REQUEST)

    try:
        customer = Customer.objects.get(pk=pk)
    except Customer.DoesNotExist:
        return Response({'error': 'Customer not found'}, status=status.HTTP_404_NOT_FOUND)

    # Deserialize the incoming data
    serializer = CustomerSerializer(customer, data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    else:
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

@api_view(['DELETE'])
def delete_api(request):
    pk = request.data.get('id')
    if not pk:
        return Response({'error': 'ID not provided'}, status=400)
    try:
        customer: Customer = Customer.objects.get(pk=pk)
        customer.delete()
        return Response({'message': 'Customer deleted successfully'}, status=200)
    except Customer.DoesNotExist:
        return Response({'error': 'Customer not found'}, status=200)