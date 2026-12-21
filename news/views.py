from django.shortcuts import render, get_object_or_404
from .models import Articolo, Giornalista
from django.http import HttpResponse
from django.db.models import Q
import datetime

""" def home(request):
    return HttpResponse("<h1>Homepage News!</h1>") """

""" def home(request):
    a = ""
    g = ""

    for art in Articolo.objects.all():
        a += (art.titolo + "<br>")

    for gio in Giornalista.objects.all():
        g += (gio.nome + "<br>")
    response = "Articoli:<br>" + a + "<br>Giornalisti:<br>" + g

    return HttpResponse("<h1>" + response + "</h1>") """ 

""" def home(request):
    a = []
    g = []
    
    for art in Articolo.objects.all():
        a.append(art.titolo)

    for gio in Giornalista.objects.all():
        g.append(gio.nome)

    response = str(a) + "<br>" + str(g)
    print(response)

    return HttpResponse("<h1>" + response + "</h1>") """

def home(request):
    articoli = Articolo.objects.all()
    giornalisti = Giornalista.objects.all()

    context = {"articoli": articoli, "giornalisti": giornalisti}

    return render(request, "homepage_news.html", context)
    
def listaGiornalisti(request):
    giornalisti = Giornalista.objects.all()
    context = {"giornalisti": giornalisti}
    return render(request, "lista_giornalisti.html", context)
    
def articoloDetailView(request, pk):
    # articolo = Articolo.objects.get(pk=pk)
    articolo = get_object_or_404(Articolo, pk=pk)
    context = {"articolo": articolo}
    return render(request, "articolo_detail.html", context)

def listaArticoli(request, pk=None):
    if pk is None:
        articoli = Articolo.objects.all()
        tutti_gli_articoli = True
    else:
        articoli = Articolo.objects.filter(giornalista_id=pk)
        tutti_gli_articoli = False

    context = {
        "articoli": articoli,
        "tutti_gli_articoli": tutti_gli_articoli,
    }
    return render(request, "lista_articoli.html", context)

def giornalistaDetailView(request, pk):
    giornalista = get_object_or_404(Giornalista, pk=pk)
    articoli = Articolo.objects.filter(giornalista=giornalista)
    context = {"giornalista": giornalista, "articoli": articoli}
    return render(request, "giornalista_detail.html", context)

def indexNews(request):
    return render(request, "index_news.html")

def queryBase(request):
    # 1. Tutti gli articoli scritti da giornalisti di un certo cognome
    articoli_cognome = Articolo.objects.filter(giornalista__cognome="Rossi")

    # 2. Totale degli articoli presenti nel database
    numero_totale_articoli = Articolo.objects.count()

    # 3. Contare il numero di articoli scritti da un giornalista specifico (id=1)
    giornalista_1 = Giornalista.objects.filter(id=1).first()
    numero_articoli_giornalista_1 = Articolo.objects.filter(giornalista=giornalista_1).count()

    # 4. Ordinare gli articoli per numero di visualizzazioni in ordine decrescente
    articoli_ordinati = Articolo.objects.order_by("-visualizzazioni")

    # 5. Tutti gli articoli che non hanno visualizzazioni (0)
    articoli_senza_visualizzazioni = Articolo.objects.filter(visualizzazioni=0)

    # 6. Articolo più visualizzato (primo elemento dopo l'ordinamento decrescente)
    articolo_piu_visualizzato = Articolo.objects.order_by("-visualizzazioni").first()

    # 7. Tutti i giornalisti nati dopo una certa data (1 gennaio 1990)
    giornalisti_data = Giornalista.objects.filter(anno_di_nascita__gt=datetime.date(1990, 1, 1))

    # 8. Tutti gli articoli pubblicati in una data specifica (1 gennaio 2023)
    articoli_del_giorno = Articolo.objects.filter(data=datetime.date(2023, 1, 1))

    # 9. Tutti gli articoli pubblicati in un intervallo di date (anno 2023)
    articoli_periodo = Articolo.objects.filter(
        data__range=(datetime.date(2023, 1, 1), datetime.date(2023, 12, 31))
    )

    # 10. Articoli scritti da giornalisti nati prima del 1980
    giornalisti_nati = Giornalista.objects.filter(anno_di_nascita__lt=datetime.date(1980, 1, 1))
    articoli_giornalisti = Articolo.objects.filter(giornalista__in=giornalisti_nati)

    # 11. Il giornalista più giovane (data di nascita più recente -> ordinamento crescente)
    giornalista_giovane = Giornalista.objects.order_by("anno_di_nascita").first()

    # 12. Il giornalista più anziano (data di nascita più remota -> ordinamento decrescente)
    giornalista_anziano = Giornalista.objects.order_by("-anno_di_nascita").first()

    # 13. Gli ultimi 5 articoli pubblicati (ordinati per data decrescente, slice [:5])
    ultimi = Articolo.objects.order_by("-data")[:5]

    # 14. Tutti gli articoli con almeno 100 visualizzazioni
    articoli_minime_visualizzazioni = Articolo.objects.filter(visualizzazioni__gte=100)

    # 15. Tutti gli articoli che contengono una parola nel titolo (case-insensitive)
    articoli_parola = Articolo.objects.filter(titolo__icontains="importante")

    # #16 Articoli pubblicati in un certo mese di un anno specifico (gennaio 2023)
    # Nota: se il campo 'data' ha auto_now=True, per modificare manualmente la data
    # va rimosso auto_now=True da models.py, eseguito makemigrations e migrate
    articoli_mese_anno = Articolo.objects.filter(data__month=1, data__year=2023)

    # #17 Giornalisti con almeno un articolo con almeno 100 visualizzazioni
    # Usa la relazione inversa 'articoli' (related_name="articoli") e .distinct() per evitare duplicati
    giornalisti_con_articoli_popolari = Giornalista.objects.filter(
        articoli__visualizzazioni__gte=100
    ).distinct()

    # Variabili di supporto per le condizioni composte (#18, #19, #20)
    data = datetime.date(1990, 1, 1)
    visualizzazioni = 50

    # #18 AND: articoli scritti da giornalisti nati dopo il 01/01/1990
    # E che hanno almeno 50 visualizzazioni (entrambe le condizioni devono essere vere)
    articoli_con_and = Articolo.objects.filter(
        giornalista__anno_di_nascita__gt=data,
        visualizzazioni__gte=visualizzazioni,
    )

    # #19 OR: articoli scritti da giornalisti nati dopo il 01/01/1990
    # OPPURE che hanno al massimo 50 visualizzazioni (basta che sia vera almeno una condizione)
    articoli_con_or = Articolo.objects.filter(
        Q(giornalista__anno_di_nascita__gt=data)
        | Q(visualizzazioni__lte=visualizzazioni)
    )

    # #20 NOT (~): esclude gli articoli scritti da giornalisti nati prima del 01/01/1990
    # (seleziona quindi quelli scritti da giornalisti nati dal 01/01/1990 in poi, o senza data)
    articoli_con_not = Articolo.objects.filter(~Q(giornalista__anno_di_nascita__lt=data))
    # Alternativa equivalente con .exclude(): esclude direttamente i record con giornalista nato prima del 01/01/1990
    # articoli_con_not = Articolo.objects.exclude(giornalista__anno_di_nascita__lt=data)

    context = {
        "articoli_cognome": articoli_cognome,
        "numero_totale_articoli": numero_totale_articoli,
        "giornalista_1": giornalista_1,
        "numero_articoli_giornalista_1": numero_articoli_giornalista_1,
        "articoli_ordinati": articoli_ordinati,
        "articoli_senza_visualizzazioni": articoli_senza_visualizzazioni,
        "articolo_piu_visualizzato": articolo_piu_visualizzato,
        "giornalisti_data": giornalisti_data,
        "articoli_del_giorno": articoli_del_giorno,
        "articoli_periodo": articoli_periodo,
        "giornalisti_nati": giornalisti_nati,
        "articoli_giornalisti": articoli_giornalisti,
        "giornalista_giovane": giornalista_giovane,
        "giornalista_anziano": giornalista_anziano,
        "ultimi": ultimi,
        "articoli_minime_visualizzazioni": articoli_minime_visualizzazioni,
        "articoli_parola": articoli_parola,
        "articoli_mese_anno": articoli_mese_anno,
        "giornalisti_con_articoli_popolari": giornalisti_con_articoli_popolari,
        "data_rif": data,
        "visualizzazioni_rif": visualizzazioni,
        "articoli_con_and": articoli_con_and,
        "articoli_con_or": articoli_con_or,
        "articoli_con_not": articoli_con_not,
    }
    return render(request, "query.html", context)