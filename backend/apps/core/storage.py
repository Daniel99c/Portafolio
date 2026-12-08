"""Almacenamiento de archivos dentro de la base de datos.

En servicios como Vercel el disco se borra en cada despliegue: los archivos
subidos desde el admin (hoja de vida, certificados, imágenes) se guardan en
PostgreSQL para que no se pierdan. Se activa con FILES_IN_DATABASE=True.
"""
from django.conf import settings
from django.core.files.base import ContentFile
from django.core.files.storage import Storage
from django.utils.deconstruct import deconstructible
from django.utils.encoding import filepath_to_uri


@deconstructible
class DatabaseStorage(Storage):
    def __init__(self, private=False):
        # Los archivos privados nunca se entregan por /media/: solo la API decide
        self.private = private

    @staticmethod
    def _model():
        from .models import StoredFile

        return StoredFile

    def _open(self, name, mode='rb'):
        stored = self._model().objects.filter(name=name).first()
        if stored is None:
            raise FileNotFoundError(name)
        return ContentFile(bytes(stored.content), name=name)

    def _save(self, name, content):
        data = b''.join(content.chunks())
        self._model().objects.update_or_create(
            name=name,
            defaults={'content': data, 'size': len(data), 'private': self.private},
        )
        return name

    def exists(self, name):
        return self._model().objects.filter(name=name).exists()

    def delete(self, name):
        self._model().objects.filter(name=name).delete()

    def size(self, name):
        stored = self._model().objects.filter(name=name).only('size').first()
        if stored is None:
            raise FileNotFoundError(name)
        return stored.size

    def url(self, name):
        return settings.MEDIA_URL + filepath_to_uri(name)
