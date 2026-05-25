from django.urls import path
from . import views

urlpatterns = [
    path('vote/', views.vote, name='vote'),   # ✅ simple vote URL
    path('results/', views.results, name='results'),
    path('login/', views.user_login, name='login'),
    path('verify-otp/', views.verify_otp, name='verify_otp'),
    path('logout/', views.user_logout, name='logout'),
    path('blockchain-status/', views.blockchain_status, name='blockchain_status'),
    <a href="{% url 'vote' %}" class="back-btn">Back to Vote</a>
]

