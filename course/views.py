from rest_framework.views import APIView
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import Course
from .serializers import CourseSerializer
from core.utils import get_object_or_404_custom, success_response, error_response


class CourseListCreateView(APIView):
    """
    get: List all courses. Supports ?is_active, ?product_id filters.
    post: Create a new course.
    """

    @swagger_auto_schema(
        operation_summary="List all courses",
        manual_parameters=[
            openapi.Parameter('is_active', openapi.IN_QUERY, type=openapi.TYPE_BOOLEAN),
            openapi.Parameter('product_id', openapi.IN_QUERY, description="Filter courses mapped to a product", type=openapi.TYPE_INTEGER),
        ],
        responses={200: CourseSerializer(many=True)}
    )
    def get(self, request):
        queryset = Course.objects.all()

        is_active = request.query_params.get('is_active')
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')

        product_id = request.query_params.get('product_id')
        if product_id:
            queryset = queryset.filter(
                productcoursemapping__product_id=product_id,
                productcoursemapping__is_active=True
            ).distinct()

        serializer = CourseSerializer(queryset, many=True)
        return success_response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create a course",
        request_body=CourseSerializer,
        responses={201: CourseSerializer, 400: "Validation error"}
    )
    def post(self, request):
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return success_response(serializer.data, status.HTTP_201_CREATED)
        return error_response(serializer.errors)


class CourseDetailView(APIView):
    """
    get: Retrieve a course by ID.
    put: Fully update a course.
    patch: Partially update a course.
    delete: Soft-delete a course.
    """

    @swagger_auto_schema(operation_summary="Retrieve a course", responses={200: CourseSerializer, 404: "Not found"})
    def get(self, request, pk):
        instance, err = get_object_or_404_custom(Course, pk)
        if err:
            return err
        return success_response(CourseSerializer(instance).data)

    @swagger_auto_schema(operation_summary="Fully update a course", request_body=CourseSerializer, responses={200: CourseSerializer, 400: "Validation error", 404: "Not found"})
    def put(self, request, pk):
        instance, err = get_object_or_404_custom(Course, pk)
        if err:
            return err
        serializer = CourseSerializer(instance, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return success_response(serializer.data)
        return error_response(serializer.errors)

    @swagger_auto_schema(operation_summary="Partially update a course", request_body=CourseSerializer, responses={200: CourseSerializer, 400: "Validation error", 404: "Not found"})
    def patch(self, request, pk):
        instance, err = get_object_or_404_custom(Course, pk)
        if err:
            return err
        serializer = CourseSerializer(instance, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return success_response(serializer.data)
        return error_response(serializer.errors)

    @swagger_auto_schema(operation_summary="Soft-delete a course", responses={200: "Deleted", 404: "Not found"})
    def delete(self, request, pk):
        instance, err = get_object_or_404_custom(Course, pk)
        if err:
            return err
        instance.is_active = False
        instance.save()
        return success_response({"message": f"Course '{instance.name}' has been deactivated."})
