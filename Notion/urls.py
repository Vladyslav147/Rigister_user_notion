from django.urls import path
from . import views
# Импортируем готовую "выходилку" от Django, чтобы не писать её вручную
from django.contrib.auth.views import LogoutView

app_name = 'Notion' # Это пространство имен (чтобы писать 'users:register')

urlpatterns = [
    # 1. Регистрация (вызывает нашу функцию register)
    path('register/', views.register, name='register'),
    
    # 2. Вход (вызывает нашу функцию login_view)
    path('login/', views.login_view, name='login'),
    
    # 3. Профиль (вызывает нашу функцию profile)
    path('profile/', views.profile, name='profile'),
    
    # 4. Выход (Logout)
    # Мы используем встроенный класс LogoutView.
    # next_page='users:login' означает: "После выхода кинь меня на страницу входа"

    path('logout/', views.logout_view, name='logout'),

    # <int:note_id> — это переменная. Сюда подставится ID заметки (1, 2, 55...)
    path('delete_note/<int:note_id>/', views.delete_note, name='delete_note'),

    # Редактирование заметок
    path('edit_note/<int:note_id>/', views.edit_note, name='edit_note'),
]