from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
# def basic(request):
    
#     return HttpResponse("Hello World")

# views.py
import jwt
from django.conf import settings
from django.contrib.auth import authenticate
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from datetime import datetime, timedelta


class LoginView(APIView):

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(username=username, password=password)

        if not user:
            return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

        # Create JWT token
        payload = {
            "user_id": user.id,
            "username": user.username,
            "exp": datetime.utcnow() + settings.JWT_EXP_DELTA,
            "iat": datetime.utcnow(),
        }

        token = jwt.encode(payload, settings.JWT_SECRET, algorithm=settings.JWT_ALGORITHM)

        return Response({
            "token": token,
            "user": {
                "id": user.id,
                "username": user.username
            }
        }, status=status.HTTP_200_OK)

