from django.db import models
from django.contrib.auth.models import User

class Note(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notes') #on_delete=models.CASCADE = Удалять все заметки, если удалить пользователя, чтобы не осталось «висячих» записей related_name='notes'=Удобный способ получить все заметки пользователя через user.notes.all()

    title = models.CharField(max_length=100, verbose_name='Заголовок')
    text = models.TextField(verbose_name='Текст заметки')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    
    class Meta:
            verbose_name = 'Заметка'
            verbose_name_plural = 'Заметки'