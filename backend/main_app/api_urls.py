from django.urls import path
from django.views.decorators.csrf import csrf_exempt
from . import api_views

urlpatterns = [
    path('', api_views.api_home, name='api_home'),
    path('login/', csrf_exempt(api_views.api_user_login), name='api_login'),
    path('logout/', csrf_exempt(api_views.api_user_logout), name='api_logout'),
    path('signup/patient/', csrf_exempt(api_views.api_patient_signup), name='api_patient_signup'),
    path('predict/', csrf_exempt(api_views.api_predict_disease), name='api_predict'),
    path('symptoms/', api_views.api_symptoms_list, name='api_symptoms'),
]
