from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Server, LogEntry
from .serializers import LogEntrySerializer

class IngestLogView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        api_key = request.META.get('HTTP_X_SERVER_KEY')
        
        if not api_key:
            return Response(
                {"error": "Missing X-Server-Key header"}, 
                status=status.HTTP_401_UNAUTHORIZED
            )

        try:
            server = Server.objects.get(api_key=api_key, is_active=True)
        except Server.DoesNotExist:
            return Response(
                {"error": "Invalid or inactive API Key"}, 
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = LogEntrySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(server=server)
            return Response({"status": "indexed"}, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)