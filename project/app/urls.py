

from django.urls import path
from app.views import *
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('', home, name='home'),
    path('sign_uppage/', sign_uppage, name='sign_uppage'),
    path('log_inpage/', log_inpage, name='log_inpage'),
    path('cng_pass/', cng_pass, name='cng_pass'),
    path('log_out/', log_out, name='log_out'),
   
    path('profilelist/', profilelist, name='profilelist'),
    path('add_profile/', add_profile, name='add_profile'),
    path('edit_profile/<int:id>/', edit_profile, name='edit_profile'),
    path('delete_profile/<int:id>/', delete_profile, name='delete_profile'),
   
    path('Joblist/', Joblist, name='Joblist'),
    path('addjob/', addjob, name='addjob'),
    path('edit_job/<int:id>/', edit_job, name='edit_job'),
    path('delete_job/<int:id>/', delete_job, name='delete_job'),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
