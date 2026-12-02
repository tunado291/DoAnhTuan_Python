from django.urls import path
from notes import views

urlpatterns = [
    path("", views.index, name="index"),
    path("delete/<int:note_id>/", views.delete_note, name="delete_note"),
]
