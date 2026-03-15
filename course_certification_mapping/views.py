from rest_framework.views import APIView
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import CourseCertificationMapping
from .serializers import CourseCertificationMappingSerializer
from core.utils import get_object_or_404_custom, success_response, error_response


class CourseCertificationMappingListCreateView(APIView):
    """
    get: List all course-certification mappings. Filter by course_id, certification_id, is_active.
    post: Create a new course-certification mapping.
    """

    @swagger_auto_schema(
        operation_summary="List course-certification mappings",
        manual_parameters=[
            openapi.Parameter('course_id', openapi.IN_QUERY, type=openapi.TYPE_INTEGER),
            openapi.Parameter('certification_id', openapi.IN_QUERY, type=openapi.TYPE_INTEGER),
            openapi.Parameter('is_active', openapi.IN_QUERY, type=openapi.TYPE_BOOLEAN),
            openapi.Parameter('primary_mapping', openapi.IN_QUERY, type=openapi.TYPE_BOOLEAN),
        ],
        responses={200: CourseCertificationMappingSerializer(many=True)}
    )
    def get(self, request):
        queryset = CourseCertificationMapping.objects.select_related('course', 'certification').all()

        course_id = request.query_params.get('course_id')
        if course_id:
            queryset = queryset.filter(course_id=course_id)

        certification_id = request.query_params.get('certification_id')
        if certification_id:
            queryset = queryset.filter(certification_id=certification_id)

        is_active = request.query_params.get('is_active')
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')

        primary = request.query_params.get('primary_mapping')
        if primary is not None:
            queryset = queryset.filter(primary_mapping=primary.lower() == 'true')

        serializer = CourseCertificationMappingSerializer(queryset, many=True)
        return success_response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create a course-certification mapping",
        request_body=CourseCertificationMappingSerializer,
        responses={201: CourseCertificationMappingSerializer, 400: "Validation error"}
    )
    def post(self, request):
        serializer = CourseCertificationMappingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return success_response(serializer.data, status.HTTP_201_CREATED)
        return error_response(serializer.errors)


class CourseCertificationMappingDetailView(APIView):
    """
    get: Retrieve a mapping by ID.
    put: Fully update a mapping.
    patch: Partially update a mapping.
    delete: Soft-delete a mapping.
    """

    @swagger_auto_schema(operation_summary="Retrieve a course-certification mapping", responses={200: CourseCertificationMappingSerializer, 404: "Not found"})
    def get(self, request, pk):
        instance, err = get_object_or_404_custom(CourseCertificationMapping, pk)
        if err:
            return err
        return success_response(CourseCertificationMappingSerializer(instance).data)

    @swagger_auto_schema(operation_summary="Fully update a course-certification mapping", request_body=CourseCertificationMappingSerializer, responses={200: CourseCertificationMappingSerializer, 400: "Validation error", 404: "Not found"})
    def put(self, request, pk):
        instance, err = get_object_or_404_custom(CourseCertificationMapping, pk)
        if err:
            return err
        serializer = CourseCertificationMappingSerializer(instance, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return success_response(serializer.data)
        return error_response(serializer.errors)

    @swagger_auto_schema(operation_summary="Partially update a course-certification mapping", request_body=CourseCertificationMappingSerializer, responses={200: CourseCertificationMappingSerializer, 400: "Validation error", 404: "Not found"})
    def patch(self, request, pk):
        instance, err = get_object_or_404_custom(CourseCertificationMapping, pk)
        if err:
            return err
        serializer = CourseCertificationMappingSerializer(instance, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return success_response(serializer.data)
        return error_response(serializer.errors)

    @swagger_auto_schema(operation_summary="Soft-delete a course-certification mapping", responses={200: "Deleted", 404: "Not found"})
    def delete(self, request, pk):
        instance, err = get_object_or_404_custom(CourseCertificationMapping, pk)
        if err:
            return err
        instance.is_active = False
        instance.save()
        return success_response({"message": f"Mapping ID {pk} has been deactivated."})
