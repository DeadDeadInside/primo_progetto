from django.urls import path
from .views import home, articoloDetailView, listaArticoli, listaGiornalisti, queryBase, giornalistaDetailView, indexNews

app_name = 'news'

urlpatterns = [
    path("home/", home, name="homepage_news"),
    path("articolo/<int:pk>/", articoloDetailView, name="articolo_detail"),
    path("lista_articoli/<int:pk>/", listaArticoli, name="lista_articoli_giornalista"),
    path("lista_articoli/", listaArticoli, name="lista_articoli"),
    path("lista_giornalisti/", listaGiornalisti, name="lista_giornalisti"),
    path("query_base/", queryBase, name="query_base"),
    path("giornalista/<int:pk>/", giornalistaDetailView, name="giornalista_detail"),
    path("", indexNews, name="index_news"),
]