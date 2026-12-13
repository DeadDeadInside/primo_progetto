from django.urls import path
from .views import home, articoloDetailView, listaArticoli, queryBase, giornalistaDetailView, indexNews

app_name = 'news'

urlpatterns = [
    path("", home, name="homepage_news"),
    path("articolo/<int:pk>/", articoloDetailView, name="articolo_detail"),
    path("lista_articoli/<int:pk>/", listaArticoli, name="lista_articoli_giornalista"),
    path("lista_articoli/", listaArticoli, name="lista_articoli"),
    path("query_base/", queryBase, name="query_base"),
    path("giornalista/<int:pk>/", giornalistaDetailView, name="giornalista_detail"),
    path("index_news/", indexNews, name="index_news"),
]