from django.urls import path
from seconda_app.views import esempio_if, esempio_if_else_elif, esempio_for, index

app_name = "seconda_app"
urlpatterns = [
    path('seconda_app/if', esempio_if, name='if'),
    path('seconda_app/if_else_elif', esempio_if_else_elif, name='if_else_elif'),
    path('seconda_app/for', esempio_for, name='for'),
    path('seconda_app/index', index, name='index')
]