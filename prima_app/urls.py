from django.urls import path
from prima_app.views import homepage, welcome, lista, variabili, index, chisiamo, welcome

app_name = "prima_app"
urlpatterns = [
    path('prima_app/homepage', homepage, name='homepage'),
    path('prima_app/welcome', welcome, name='welcome'),
    path('prima_app/lista', lista, name='lista'),
    path('prima_app/variabili', variabili, name='variabili'),
    path('prima_app/chisiamo', chisiamo, name='chisiamo'),
    path('prima_app/index', index, name='index'),
    path('prima_app/welcome', welcome, name='welcome')
]