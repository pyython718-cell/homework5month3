from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Developer
from .serializers import DeveloperSerializer


def get_developer_or_none(pk):
    try:
        return Developer.objects.get(pk=pk)
    except Developer.DoesNotExist:
        return None


class DeveloperListView(APIView):
    def get(self, request):
        developers = Developer.objects.all().order_by("id")
        serializer = DeveloperSerializer(developers, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = DeveloperSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class DeveloperDetailView(APIView):
    def get(self, request, pk):
        developer = get_developer_or_none(pk)
        if developer is None:
            return Response({"detail": "Разработчик не найден."}, status=status.HTTP_404_NOT_FOUND)
        return Response(DeveloperSerializer(developer).data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        developer = get_developer_or_none(pk)
        if developer is None:
            return Response({"detail": "Разработчик не найден."}, status=status.HTTP_404_NOT_FOUND)
        serializer = DeveloperSerializer(developer, data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    def patch(self, request, pk):
        developer = get_developer_or_none(pk)
        if developer is None:
            return Response({"detail": "Разработчик не найден."}, status=status.HTTP_404_NOT_FOUND)
        serializer = DeveloperSerializer(developer, data=request.data, partial=True)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, pk):
        developer = get_developer_or_none(pk)
        if developer is None:
            return Response({"detail": "Разработчик не найден."}, status=status.HTTP_404_NOT_FOUND)
        developer.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
