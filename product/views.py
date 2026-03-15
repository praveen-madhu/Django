from rest_framework.views import APIView
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import Product
from .serializers import ProductSerializer
from core.utils import get_object_or_404_custom, success_response, error_response


class ProductListCreateView(APIView):
    """
    get: List all products. Supports ?is_active=true/false filter.
    post: Create a new product.
    """

    @swagger_auto_schema(
        operation_summary="List all products",
        manual_parameters=[
            openapi.Parameter('is_active', openapi.IN_QUERY, type=openapi.TYPE_BOOLEAN),
            openapi.Parameter('vendor_id', openapi.IN_QUERY, description="Filter products mapped to a vendor", type=openapi.TYPE_INTEGER),
        ],
        responses={200: ProductSerializer(many=True)}
    )
    def get(self, request):
        queryset = Product.objects.all()

        is_active = request.query_params.get('is_active')
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')

        # Filter products by vendor via vendor_product_mapping
        vendor_id = request.query_params.get('vendor_id')
        if vendor_id:
            queryset = queryset.filter(
                vendorproductmapping__vendor_id=vendor_id,
                vendorproductmapping__is_active=True
            ).distinct()

        serializer = ProductSerializer(queryset, many=True)
        return success_response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create a product",
        request_body=ProductSerializer,
        responses={201: ProductSerializer, 400: "Validation error"}
    )
    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return success_response(serializer.data, status.HTTP_201_CREATED)
        return error_response(serializer.errors)


class ProductDetailView(APIView):
    """
    get: Retrieve a product by ID.
    put: Fully update a product.
    patch: Partially update a product.
    delete: Soft-delete a product.
    """

    @swagger_auto_schema(operation_summary="Retrieve a product", responses={200: ProductSerializer, 404: "Not found"})
    def get(self, request, pk):
        instance, err = get_object_or_404_custom(Product, pk)
        if err:
            return err
        return success_response(ProductSerializer(instance).data)

    @swagger_auto_schema(operation_summary="Fully update a product", request_body=ProductSerializer, responses={200: ProductSerializer, 400: "Validation error", 404: "Not found"})
    def put(self, request, pk):
        instance, err = get_object_or_404_custom(Product, pk)
        if err:
            return err
        serializer = ProductSerializer(instance, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return success_response(serializer.data)
        return error_response(serializer.errors)

    @swagger_auto_schema(operation_summary="Partially update a product", request_body=ProductSerializer, responses={200: ProductSerializer, 400: "Validation error", 404: "Not found"})
    def patch(self, request, pk):
        instance, err = get_object_or_404_custom(Product, pk)
        if err:
            return err
        serializer = ProductSerializer(instance, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return success_response(serializer.data)
        return error_response(serializer.errors)

    @swagger_auto_schema(operation_summary="Soft-delete a product", responses={200: "Deleted", 404: "Not found"})
    def delete(self, request, pk):
        instance, err = get_object_or_404_custom(Product, pk)
        if err:
            return err
        instance.is_active = False
        instance.save()
        return success_response({"message": f"Product '{instance.name}' has been deactivated."})
