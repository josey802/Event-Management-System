from .models import Event, Registration
from django.http import JsonResponse, HttpResponse
from .serializers import EventSerializers, RegisterEventSerializers, RegisterUserSerializers, LoginSerializer, EventDetailSerializer
from rest_framework import generics, permissions, status
from django.shortcuts import render, get_object_or_404, redirect
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.authtoken.models import Token
from .permissions import IsOrganizer
from django.contrib.auth.decorators import login_required

class EventListAPIView(APIView):
  def get(self, request):
    events = Event.objects.all()
    serializer = EventSerializers(events, many = True)
    return Response(serializer.data)

class RegisterEvent(generics.CreateAPIView):
  queryset = Registration.objects.all()
  serializer_class = RegisterEventSerializers
  permission_classes = [permissions.IsAuthenticated]

class EventDetailAPIView(APIView):
  permission_classes = [IsAuthenticated]
  def get(self, request, pk):
    try:
      event = Event.objects.get(pk=pk)
    except Event.DoesNotExist:
      return Response({"error": "Event not found"}, status=status.HTTP_404_NOT_FOUND)

    serializer = EventDetailSerializer(event)
    return Response(serializer.data, status=status.HTTP_200_OK)  

class MyRegistrations(APIView):
  permission_classes = [IsAuthenticated]
  def get(self, request):
    registrations = Registration.objects.filter(user=request.user)
    serializer = RegisterEventSerializers(registrations, many=True)
    return Response(serializer.data)

class DeleteRegistration(APIView):
  permission_classes = [IsAuthenticated]

  def delete(self, request, event_id):
    try:
      registration = get_object_or_404(
        Registration,
        event_id=event_id,
        user = request.user
        )
      registration.delete()
      return Response({"message": "Registration cancelled successfully."}, status= status.HTTP_204_NO_CONTENT)
    except Registration.DoesNotExist:
      return Response({"error":"Registration not found"}, status= status.HTTP_404_NOT_FOUND)

class SignupAPIView(APIView):
  def post(self, request):
    serializer = RegisterUserSerializers(data= request.data)
    if serializer.is_valid():
      user = serializer.save()
      token = Token.objects.get(user= user)
      return Response({
        "message": "user created successfully",
        "token": token.key
      }, status= status.HTTP_201_CREATED)
    return Response(serializer.errors, status= status.HTTP_400_BAD_REQUEST)
  
class LoginAPIView(APIView):
  def post(self, request):
    serializer = LoginSerializer(data= request.data)
    if serializer.is_valid():
      return Response(serializer.validated_data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status= status.HTTP_400_BAD_REQUEST)

class OrganizerCreateEventAPIView(generics.CreateAPIView):
    serializer_class = EventSerializers
    permission_classes = [IsAuthenticated, IsOrganizer]

    def perform_create(self, serializer):
      serializer.save(organizer=self.request.user)

class OrganizerEventListAPIView(generics.ListAPIView):
    serializer_class = EventSerializers
    permission_classes = [IsAuthenticated, IsOrganizer]

    def get_queryset(self):
        return Event.objects.filter(organizer=self.request.user)

class OrganizerUpdateEventAPIView(generics.RetrieveUpdateAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializers
    permission_classes = [IsAuthenticated, IsOrganizer]    

class OrganizerDeleteEventAPIView(generics.DestroyAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializers
    permission_classes = [IsAuthenticated, IsOrganizer]       

def index(request):
  return HttpResponse("Event Management System")
