import json
import urllib.request
import urllib.error
from django.http import JsonResponse
from django.contrib.auth import authenticate
from django.contrib.auth.models import User

from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny

from .serializers import EnrollmentSerializer, JobApplicationSerializer


# ✅ API test
def api_home(request):
    return JsonResponse({"message": "API working"})


# ✅ ENROLL
@api_view(['POST'])
def enroll_course(request):
    serializer = EnrollmentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user_id=1)
        return Response({"message": "Enrolled successfully!"}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ✅ APPLY JOB  (IMPORTANT FIX)
@api_view(['POST'])
def apply_job(request):
    serializer = JobApplicationSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user_id=1)
        return Response({"message": "Application submitted!"}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ✅ REGISTER
@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    username = request.data.get('username')
    password = request.data.get('password')

    if User.objects.filter(username=username).exists():
        return Response({"error": "Username already exists"}, status=status.HTTP_400_BAD_REQUEST)

    User.objects.create_user(username=username, password=password)
    return Response({"message": "User registered successfully"}, status=status.HTTP_201_CREATED)


# ✅ LOGIN
@api_view(['POST'])
@permission_classes([AllowAny])
def login_user(request):
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(username=username, password=password)
    if user:
        return Response({"message": "Login successful", "user_id": user.id})
    
    return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

# CONNECTDOT AI CHATBOT
@api_view(['POST'])
@permission_classes([AllowAny])
def ai_chat(request):
    message = request.data.get('message', '').strip()

    if not message:
        return Response(
            {"error": "Please enter a message."},
            status=status.HTTP_400_BAD_REQUEST
        )

    if len(message) > 5000:
        return Response(
            {"error": "Message is too long. Please keep it under 5000 characters."},
            status=status.HTTP_400_BAD_REQUEST
        )

    prompt = f"""You are ConnectDot AI, an intelligent student project assistant.

Help college students with:
- Project ideas and planning
- Programming and debugging
- Technology recommendations
- Step-by-step project development
- Project documentation
- Computer science and technical doubts

Give clear, accurate, beginner-friendly explanations.
Use examples and code when helpful.
Stay focused on the student's question.

Student's question: {message}

Your answer:"""

    payload = {
    "model": "qwen2.5:3b",
    "prompt": prompt,
    "stream": False,
    "options": {
        "num_predict": 500
    }
}

    try:
        data = json.dumps(payload).encode("utf-8")

        req = urllib.request.Request(
            "http://127.0.0.1:11434/api/generate",
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        with urllib.request.urlopen(req, timeout=300) as response:
            result = json.loads(response.read().decode("utf-8"))

        return Response({
            "reply": result.get("response", "").strip()
        })

    except Exception as e:
        print("OLLAMA ERROR:", repr(e))
        return Response(
            {"error": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )