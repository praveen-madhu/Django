from rest_framework.response import Response
from rest_framework import status


def get_object_or_404_custom(model, pk):
    """
    Custom utility to fetch an object by pk.
    Returns (instance, None) on success.
    Returns (None, Response) with 404 error on failure.
    """
    try:
        instance = model.objects.get(pk=pk)
        return instance, None
    except model.DoesNotExist:
        error_response = Response(
            {"error": f"{model.__name__} with id {pk} not found."},
            status=status.HTTP_404_NOT_FOUND
        )
        return None, error_response


def success_response(data, status_code=status.HTTP_200_OK):
    return Response({"success": True, "data": data}, status=status_code)


def error_response(errors, status_code=status.HTTP_400_BAD_REQUEST):
    return Response({"success": False, "errors": errors}, status=status_code)
