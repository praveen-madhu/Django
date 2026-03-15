from rest_framework.views import APIView
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import Certification
from .serializers import CertificationSerializer
from core.utils import get_object_or_404_custom, success_response, error_response


class CertificationListCreateView(APIView):
    """
    get: List all certifications. Supports ?is_active, ?course_id filters.
    post: Create a new certification.
    """

    @swagger_auto_schema(
        operation_summary="List all certifications",
        manual_parameters=[
            openapi.Parameter('is_active', openapi.IN_QUERY, type=openapi.TYPE_BOOLEAN),
            openapi.Parameter('course_id', openapi.IN_QUERY, description="Filter certifications mapped to a course", type=openapi.TYPE_INTEGER),
        ],
        responses={200: CertificationSerializer(many=True)}
    )
    def get(self, request):
        queryset = Certification.objects.all()

        is_active = request.query_params.get('is_active')
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')

        course_id = request.query_params.get('course_id')
        if course_id:
            queryset = queryset.filter(
                coursecertificationmapping__course_id=course_id,
                coursecertificationmapping__is_active=True
            ).distinct()

        serializer = CertificationSerializer(queryset, many=True)
        return success_response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create a certification",
        request_body=CertificationSerializer,
        responses={201: CertificationSerializer, 400: "Validation error"}
    )
    def post(self, request):
        serializer = CertificationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return success_response(serializer.data, status.HTTP_201_CREATED)
        return error_response(serializer.errors)


class CertificationDetailView(APIView):
    """
    get: Retrieve a certification by ID.
    put: Fully update a certification.
    patch: Partially update a certification.
    delete: Soft-delete a certification.
    """

    @swagger_auto_schema(operation_summary="Retrieve a certification", responses={200: CertificationSerializer, 404: "Not found"})
    def get(self, request, pk):
        instance, err = get_object_or_404_custom(Certification, pk)
        if err:
            return err
        return success_response(CertificationSerializer(instance).data)

    @swagger_auto_schema(operation_summary="Fully update a certification", request_body=CertificationSerializer, responses={200: CertificationSerializer, 400: "Validation error", 404: "Not found"})
    def put(self, request, pk):
        instance, err = get_object_or_404_custom(Certification, pk)
        if err:
            return err
        serializer = CertificationSerializer(instance, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return success_response(serializer.data)
        return error_response(serializer.errors)

    @swagger_auto_schema(operation_summary="Partially update a certification", request_body=CertificationSerializer, responses={200: CertificationSerializer, 400: "Validation error", 404: "Not found"})
    def patch(self, request, pk):
        instance, err = get_object_or_404_custom(Certification, pk)
        if err:
            return err
        serializer = CertificationSerializer(instance, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return success_response(serializer.data)
        return error_response(serializer.errors)

    @swagger_auto_schema(operation_summary="Soft-delete a certification", responses={200: "Deleted", 404: "Not found"})
    def delete(self, request, pk):
        instance, err = get_object_or_404_custom(Certification, pk)
        if err:
            return err
        instance.is_active = False
        instance.save()
        return success_response({"message": f"Certification '{instance.name}' has been deactivated."})
