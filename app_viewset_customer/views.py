from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from rest_framework import status

from app_customer.models import Customer
from app_customer.serializers import CustomerSerializer
from app_customer.serializers_manual import CustomerSerializer_Manual

class CustomerViewSet(ViewSet):

    # POST /customers/
    def create(self, request):
        name = request.data.get('name')
        address = request.data.get('address')
        department = request.data.get('department')

        if not all([name, address, department]):
            return Response(
                {"error": "All fields are required."},
                status=status.HTTP_400_BAD_REQUEST
            )

        customer = Customer.objects.create(
            name=name,
            address=address,
            department=department
        )

        return Response(
            {
                "message": "Customer registered successfully!",
                "customer": {
                    "id": customer.id,
                    "name": customer.name,
                    "department": customer.department
                }
            },
            status=status.HTTP_201_CREATED
        )

    # GET /customers/
    def list(self, request):
        customers = Customer.objects.all()
        serializer = CustomerSerializer_Manual(customers, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    # GET /customers/{id}/
    def retrieve(self, request, pk=None):
        try:
            customer = Customer.objects.get(pk=pk)
        except Customer.DoesNotExist:
            return Response(
                {"error": "Customer not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = CustomerSerializer(customer)
        return Response(serializer.data, status=status.HTTP_200_OK)

    # PATCH /customers/{id}/
    def partial_update(self, request, pk=None):
        try:
            customer = Customer.objects.get(pk=pk)
        except Customer.DoesNotExist:
            return Response(
                {"error": "Customer not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = CustomerSerializer(
            customer,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # PUT /customers/{id}/
    def update(self, request, pk=None):
        try:
            customer = Customer.objects.get(pk=pk)
        except Customer.DoesNotExist:
            return Response(
                {"error": "Customer not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = CustomerSerializer(customer, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # DELETE /customers/{id}/
    def destroy(self, request, pk=None):
        try:
            customer = Customer.objects.get(pk=pk)
            customer.delete()
            return Response(
                {"message": "Customer deleted successfully"},
                status=status.HTTP_200_OK
            )
        except Customer.DoesNotExist:
            return Response(
                {"error": "Customer not found"},
                status=status.HTTP_404_NOT_FOUND
            )
