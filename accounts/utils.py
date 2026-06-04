from django.conf import settings
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect

from accounts.models import UserRoll


def login_required_custom(func):
    def inner(request, *args, **kwargs):
        if request.user.is_authenticated:
            print(request.user)
            return func(request, *args, **kwargs)
        else:
            return redirect(settings.LOGIN_REDIRECT_URL)
    return inner




def is_poster(func):
    def inner(request, *args, **kwargs):
        if request.user.is_authenticated and request.user.role==UserRoll.POSTER:
            print(request.user)
            return func(request, *args, **kwargs)
        else:
            raise PermissionDenied('Forbidden')

    return inner

def is_moderator(func):
    def inner(request, *args, **kwargs):
        if request.user.is_authenticated and request.user.role==UserRoll.MODERATOR:
            print(request.user)
            return func(request, *args, **kwargs)
        else:
            raise PermissionDenied('Forbidden')

    return inner