from rest_framework.views import APIView
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import Vendor
from .serializers import VendorSerializer
from core.utils import get_object_or_404_custom, success_response, error_response


class VendorListCreateView(APIView):
    """
    get: List all vendors. Supports ?is_active=true/false filter.
    post: Create a new vendor.
    """

    @swagger_auto_schema(
        operation_summary="List all vendors",
        operation_description="Returns a list of all vendors. Filter by is_active query param.",
        manual_parameters=[
            openapi.Parameter('is_active', openapi.IN_QUERY, description="Filter by active status", type=openapi.TYPE_BOOLEAN),
        ],
        responses={200: VendorSerializer(many=True)}
    )
    def get(self, request):
        queryset = Vendor.objects.all()
        is_active = request.query_params.get('is_active')
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')
        serializer = VendorSerializer(queryset, many=True)
        return success_response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create a vendor",
        operation_description="Creates a new vendor with unique code validation.",
        request_body=VendorSerializer,
        responses={
            201: VendorSerializer,
            400: "Validation error"
        }
    )
    def post(self, request):
        serializer = VendorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return success_response(serializer.data, status.HTTP_201_CREATED)
        return error_response(serializer.errors)


class VendorDetailView(APIView):
    """
    get: Retrieve a vendor by ID.
    put: Fully update a vendor.
    patch: Partially update a vendor.
    delete: Soft-delete a vendor (sets is_active=False).
    """

    @swagger_auto_schema(
        operation_summary="Retrieve a vendor",
        responses={200: VendorSerializer, 404: "Not found"}
    )
    def get(self, request, pk):
        instance, err = get_object_or_404_custom(Vendor, pk)
        if err:
            return err
        serializer = VendorSerializer(instance)
        return success_response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Fully update a vendor",
        request_body=VendorSerializer,
        responses={200: VendorSerializer, 400: "Validation error", 404: "Not found"}
    )
    def put(self, request, pk):
        instance, err = get_object_or_404_custom(Vendor, pk)
        if err:
            return err
        serializer = VendorSerializer(instance, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return success_response(serializer.data)
        return error_response(serializer.errors)

    @swagger_auto_schema(
        operation_summary="Partially update a vendor",
        request_body=VendorSerializer,
        responses={200: VendorSerializer, 400: "Validation error", 404: "Not found"}
    )
    def patch(self, request, pk):
        instance, err = get_object_or_404_custom(Vendor, pk)
        if err:
            return err
        serializer = VendorSerializer(instance, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return success_response(serializer.data)
        return error_response(serializer.errors)

    @swagger_auto_schema(
        operation_summary="Soft-delete a vendor",
        operation_description="Sets is_active=False instead of deleting from DB.",
        responses={200: "Deleted successfully", 404: "Not found"}
    )
    def delete(self, request, pk):
        instance, err = get_object_or_404_custom(Vendor, pk)
        if err:
            return err
        instance.is_active = False
        instance.save()
        return success_response({"message": f"Vendor '{instance.name}' has been deactivated."})
