from rest_framework.views import APIView
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import VendorProductMapping
from .serializers import VendorProductMappingSerializer
from core.utils import get_object_or_404_custom, success_response, error_response


class VendorProductMappingListCreateView(APIView):
    """
    get: List all vendor-product mappings. Filter by vendor_id, product_id, is_active.
    post: Create a new vendor-product mapping.
    """

    @swagger_auto_schema(
        operation_summary="List vendor-product mappings",
        manual_parameters=[
            openapi.Parameter('vendor_id', openapi.IN_QUERY, type=openapi.TYPE_INTEGER),
            openapi.Parameter('product_id', openapi.IN_QUERY, type=openapi.TYPE_INTEGER),
            openapi.Parameter('is_active', openapi.IN_QUERY, type=openapi.TYPE_BOOLEAN),
            openapi.Parameter('primary_mapping', openapi.IN_QUERY, type=openapi.TYPE_BOOLEAN),
        ],
        responses={200: VendorProductMappingSerializer(many=True)}
    )
    def get(self, request):
        queryset = VendorProductMapping.objects.select_related('vendor', 'product').all()

        vendor_id = request.query_params.get('vendor_id')
        if vendor_id:
            queryset = queryset.filter(vendor_id=vendor_id)

        product_id = request.query_params.get('product_id')
        if product_id:
            queryset = queryset.filter(product_id=product_id)

        is_active = request.query_params.get('is_active')
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')

        primary = request.query_params.get('primary_mapping')
        if primary is not None:
            queryset = queryset.filter(primary_mapping=primary.lower() == 'true')

        serializer = VendorProductMappingSerializer(queryset, many=True)
        return success_response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create a vendor-product mapping",
        request_body=VendorProductMappingSerializer,
        responses={201: VendorProductMappingSerializer, 400: "Validation error"}
    )
    def post(self, request):
        serializer = VendorProductMappingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return success_response(serializer.data, status.HTTP_201_CREATED)
        return error_response(serializer.errors)


class VendorProductMappingDetailView(APIView):
    """
    get: Retrieve a mapping by ID.
    put: Fully update a mapping.
    patch: Partially update a mapping.
    delete: Soft-delete a mapping.
    """

    @swagger_auto_schema(operation_summary="Retrieve a vendor-product mapping", responses={200: VendorProductMappingSerializer, 404: "Not found"})
    def get(self, request, pk):
        instance, err = get_object_or_404_custom(VendorProductMapping, pk)
        if err:
            return err
        return success_response(VendorProductMappingSerializer(instance).data)

    @swagger_auto_schema(operation_summary="Fully update a vendor-product mapping", request_body=VendorProductMappingSerializer, responses={200: VendorProductMappingSerializer, 400: "Validation error", 404: "Not found"})
    def put(self, request, pk):
        instance, err = get_object_or_404_custom(VendorProductMapping, pk)
        if err:
            return err
        serializer = VendorProductMappingSerializer(instance, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return success_response(serializer.data)
        return error_response(serializer.errors)

    @swagger_auto_schema(operation_summary="Partially update a vendor-product mapping", request_body=VendorProductMappingSerializer, responses={200: VendorProductMappingSerializer, 400: "Validation error", 404: "Not found"})
    def patch(self, request, pk):
        instance, err = get_object_or_404_custom(VendorProductMapping, pk)
        if err:
            return err
        serializer = VendorProductMappingSerializer(instance, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return success_response(serializer.data)
        return error_response(serializer.errors)

    @swagger_auto_schema(operation_summary="Soft-delete a vendor-product mapping", responses={200: "Deleted", 404: "Not found"})
    def delete(self, request, pk):
        instance, err = get_object_or_404_custom(VendorProductMapping, pk)
        if err:
            return err
        instance.is_active = False
        instance.save()
        return success_response({"message": f"Mapping ID {pk} has been deactivated."})
