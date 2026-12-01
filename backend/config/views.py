from django.http import JsonResponse

from config import __version__


def health(request):
    return JsonResponse({"status": "ok"})


def version(request):
    return JsonResponse({"version": __version__})
