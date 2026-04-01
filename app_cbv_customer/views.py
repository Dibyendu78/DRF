from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from app_customer.models import Customer
from app_customer.serializers_manual import CustomerSerializer_Manual


class RegisterCustomerView(APIView):

    def post(self, request):
        name = request.data.get('name')
        address = request.data.get('address')
        department = request.data.get('department')

        # Validation
        if not all([name, address, department]):
            return Response(
                {"error": "All fields are required."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Save to database
        customer_created = Customer(
            name=name,
            address=address,
            department=department
        )
        customer_created.save()

        # Response
        response_data = {
            "message": "Customer registered successfully!",
            "customer": {
                "name": customer_created.name,
                "department": customer_created.department
            }
        }

        return Response(response_data, status=status.HTTP_201_CREATED)


class DisplayCustomerView(APIView):

    def get(self, request):
        customers = Customer.objects.all()
        serializer = CustomerSerializer_Manual(customers, many=True)
        print("Serialized Data:", serializer.data)
        return Response(serializer.data, status=status.HTTP_200_OK)
    

class UpdateCustomerPatchView(APIView):

    def patch(self, request, pk):
        try:
            customer = Customer.objects.get(pk=pk)
        except Customer.DoesNotExist:
            return Response(
                {'error': 'Customer not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = CustomerSerializer_Manual(
            customer,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class UpdateCustomerPutView(APIView):

    def put(self, request):
        pk = request.data.get('id')

        if not pk:
            return Response(
                {'error': 'ID not provided'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            customer = Customer.objects.get(pk=pk)
        except Customer.DoesNotExist:
            return Response(
                {'error': 'Customer not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = CustomerSerializer_Manual(customer, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class DeleteCustomerView(APIView):

    def delete(self, request):
        pk = request.data.get('id')

        if not pk:
            return Response(
                {'error': 'ID not provided'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            customer = Customer.objects.get(pk=pk)
            customer.delete()
            return Response(
                {'message': 'Customer deleted successfully'},
                status=status.HTTP_200_OK
            )

        except Customer.DoesNotExist:
            return Response(
                {'error': 'Customer not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )