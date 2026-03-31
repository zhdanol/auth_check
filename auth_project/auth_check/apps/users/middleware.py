from django.utils.deprecation import MiddlewareMixin
from django.contrib.auth.models import AnonymousUser
from .models import Session

class AuthenticationMiddleware(MiddlewareMixin):
    def process_request(self, request):
        # Не трогаем user для админки
        if request.path.startswith('/admin/'):
            return
            
        # Для API устанавливаем пользователя
        request.user = AnonymousUser()
        
        auth_header = request.headers.get('Authorization', '')
        if auth_header and auth_header.startswith('Bearer '):
            token = auth_header[7:]
            try:
                session = Session.objects.filter(token=token, is_active=True).first()
                if session and session.is_valid():
                    request.user = session.user
                    request.session_obj = session
            except Exception:
                pass
