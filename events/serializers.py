from .models import Event, Registration
from django.utils import timezone
from rest_framework import serializers
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token

class EventSerializers(serializers.ModelSerializer):
  organizer = serializers.ReadOnlyField(source='organizer.username')
  class Meta:
    model = Event
    fields = ['name', 'description', 'start_date', 'end_date', 'capacity', 'organizer']

class EventDetailSerializer(serializers.ModelSerializer):
  class Meta:
    model = Event
    fields = '__all__'    

class RegisterEventSerializers(serializers.ModelSerializer):
  event = serializers.PrimaryKeyRelatedField(
    queryset=Event.objects.all()
  )

  class Meta:
    model = Registration
    fields = ['event', 'registered_at']
    read_only_fields = ['registered_at']

  def validate(self, data):
    user = self.context['request'].user
    event = data.get('event')

    if Registration.objects.filter(user=user, event=event).exists():
        raise serializers.ValidationError("You have already registered for this event.")
    
    if not event:
        raise serializers.ValidationError({'event': 'This field is required.'})

    if event.eventregister.count() >= event.capacity:
      raise serializers.ValidationError("The capacity for this event has been exceeded.")

    if event.end_date < timezone.now():
      raise serializers.ValidationError("You cannot register for an event that has already ended.")

    return data    
  
  def create(self, validated_data):
    user = self.context['request'].user
    validated_data['user'] = user
    return super().create(validated_data)

class RegisterUserSerializers(serializers.ModelSerializer):
  class Meta:
    model = User
    fields = ['username', 'email', 'password']
    extra_kwargs = {
      'password': {'write_only': True}
    }

  def create(self, validated_data):
    user = User.objects.create_user(
      username= validated_data['username'],
      email= validated_data['email'],
      password= validated_data['password']
    )
    return user
  
class LoginSerializer(serializers.Serializer):
  email = serializers.EmailField()
  password = serializers.CharField(write_only =  True)

  def validate(self, data):
    email = data.get('email')
    password = data.get('password')

    try:
      user = User.objects.get(email=email)
    except User.DoesNotExist:
      raise serializers.ValidationError("User with this email does not exist")

    user = authenticate(username=user.username, password=password)
    if not user:
      raise serializers.ValidationError("Invalid credentials")

    token = Token.objects.get_or_create(user=user)[0]
    return {'token': token.key}