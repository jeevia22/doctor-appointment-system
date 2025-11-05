from django.urls import path
from myapp import views
urlpatterns=[
    path('',views.index,name='index'),
    path('signup/',views.signup_page,name='sign_up'),
    path('login/',views.login_page,name='log_in'),
    path('main/',views.main_page,name='main'),
    path('register/',views.register_page,name='register'),
    path('appoint/<int:id>',views.appointment,name='appoint')

]