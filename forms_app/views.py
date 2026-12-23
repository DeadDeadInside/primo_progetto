from django.http import HttpResponse
from django.shortcuts import render
from .forms import FormContatto


def contatti(request):
    if request.method == "POST":
        form = FormContatto(request.POST)

        if form.is_valid():
            nuovo_contatto = form.save()
            print("Il Form è Valido!")
            print("NOME: ", nuovo_contatto.nome)
            print("COGNOME: ", nuovo_contatto.cognome)
            print("EMAIL: ", nuovo_contatto.email)
            print("CONTENUTO: ", nuovo_contatto.contenuto)

            return HttpResponse("<h1>Grazie per averci contattato!</h1>")
    else:
        form = FormContatto()

    context = {"form": form}
    return render(request, "contatto.html", context)