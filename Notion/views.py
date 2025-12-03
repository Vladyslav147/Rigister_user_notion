from django.shortcuts import render
# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404 
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm # Стандартная форма входа
from django.contrib.auth.decorators import login_required
from .forms import UserRegisterForm # Наша кастомная форма регистрации\

from .models import Note
from .forms import NoteForm
# --- 1. РЕГИСТРАЦИЯ ---
def register(request):
    # Если пользователь отправил данные (нажал кнопку Submit)
    if request.method == 'POST':
        form = UserRegisterForm(request.POST) # Заполняем форму данными
        if form.is_valid():
            # Сохраняем пользователя в базу (пароль шифруется сам)
            user = form.save()
            # Сразу же авторизуем его (чтобы не заставлять вводить пароль снова)
            login(request, user)
            # Перенаправляем в профиль
            return redirect('Notion:profile')
    else:
        # Если пользователь просто открыл страницу (GET запрос)
        form = UserRegisterForm() # Показываем пустую форму

    return render(request, 'users/register.html', {'form': form})


# --- 2. ВХОД (LOGIN) ---
def login_view(request):
    if request.method == 'POST':
        # Для входа используем стандартную форму Django
        # Важно: в AuthenticationForm данные передаются через data=...
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            # Если логин/пароль верны, достаем этого юзера
            user = form.get_user()
            # Авторизуем (создаем сессию)
            login(request, user)
            return redirect('Notion:profile')
    else:
        form = AuthenticationForm()
    
    return render(request, 'users/login.html', {'form': form})

#Выход из системы
def logout_view(request):
    logout(request) # Удаляет сессию (выгоняет пользователя)
    return redirect('Notion:login') # Перенаправляет на страницу входа



# --- 3. ПРОФИЛЬ ---
@login_required # Декоратор: не пускает сюда незарегистрированных
def profile(request):
    if request.method == 'POST': # Значит пользователь нажал кнопку и отправил запрос на добавление заметок
        form = NoteForm(request.POST) # Ты берёшь данные, которые отправил пользователь, и помещаешь их в форму NoteForm.
        if form.is_valid(): #заполнены ли обязательные поля, правильно ли введены данные,нет ли ошибок формата
            note = form.save(commit=False)
            note.user = request.user
            note.save()
            return redirect('Notion:profile')
    else:
        form = NoteForm()

    notes = Note.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'users/profile.html', {'notes': notes, 'form': form})


@login_required
def delete_note(request, note_id):
    note = get_object_or_404(Note, id=note_id, user=request.user)
    if request.method == 'POST':
        note.delete()
    return redirect('Notion:profile')

@login_required
def edit_note(request, note_id):
    note = get_object_or_404(Note, id = note_id, user = request.user) # достать из баз данных того кто нам нужен по ID, get_object_or_404 достать пользователя в случает отсуцтвия просто ошибку 
    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect('Notion:profile')
    else:
        # 2. Мы создали форму и сказали: "Заполни её данными из этого объекта note"
        form = NoteForm(instance=note)
    return render(request, 'users/edit_note.html', {'form': form, 'note': note})
