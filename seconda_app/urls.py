from django.urls import path
from seconda_app.views import esempio_if, esempio_if_else_elif, esempio_for, index

app_name = "seconda_app"
urlpatterns = [
    path('if', esempio_if, name='if'),
    path('if_else_elif', esempio_if_else_elif, name='if_else_elif'),
    path('for', esempio_for, name='for'),
    path('index', index, name='index')
]