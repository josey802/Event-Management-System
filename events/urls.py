from django.urls import path

from .views import EventListAPIView, RegisterEvent,  MyRegistrations, DeleteRegistration, SignupAPIView, LoginAPIView, EventDetailAPIView, OrganizerCreateEventAPIView, OrganizerEventListAPIView, OrganizerUpdateEventAPIView, OrganizerDeleteEventAPIView
urlpatterns = [
  path('events-list/', EventListAPIView.as_view(), name= 'event-list'),
  path('register/', RegisterEvent.as_view(), name= 'register-event'),
  path('my-registrations/',  MyRegistrations.as_view()),
  path('view-detail/<int:pk>/',  EventDetailAPIView.as_view(), name= 'view-detail'),
  path('unregister/<int:event_id>/', DeleteRegistration.as_view(), name= 'cancel-registration'),
  path('signup/',SignupAPIView.as_view(), name= 'signup'),
  path('login/', LoginAPIView.as_view(), name= 'login'),
  path('organizer/events/', OrganizerEventListAPIView.as_view(), name='organizer-events'),
  path('organizer/events/create/', OrganizerCreateEventAPIView.as_view(), name='organizer-create-event'),
  path('organizer/events/<int:pk>/update/', OrganizerUpdateEventAPIView.as_view(), name='organizer-update-event'),
  path('organizer/events/<int:pk>/delete/', OrganizerDeleteEventAPIView.as_view(), name='organizer-delete-event'),
]