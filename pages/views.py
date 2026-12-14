from django.shortcuts import render

def home_page_view(request):
    # Creamos un diccionario con los textos
    contexto = {
        'titulo_principal': "Welcome to RELIABLE ELECTRICAL SERVICES",
        'descripcion': "Experts in electrical solutions",
    }
    return render(request, 'home.html', contexto)

