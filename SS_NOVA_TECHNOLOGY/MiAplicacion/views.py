from django.shortcuts import render,HttpResponse

# Create your views here.

def hola_mundo(request):
    return HttpResponse("""
                            <h1> Hola Mundo </h1>
                            """)

def pagina(request):
    return HttpResponse("""
                            <h1> Sitio Web SS NOVA TECHNOLOGY</h1>
                            <h3> Lo mejor para tu casa</h3>
                            """)
