from django.http import HttpResponse

from .models import Area

def index(request):
    areas = Area.objects.all()
    output = "</br>\n ".join([a.name for a in areas])
    return HttpResponse(output)

def area(request, area_id):
    return HttpResponse("You're looking at area %s." % area_id)