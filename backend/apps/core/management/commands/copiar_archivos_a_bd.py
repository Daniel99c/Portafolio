from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand

from apps.core.models import Certificate, Profile, Project, StoredFile

# (modelo, campo, carpeta local, privado)
FIELDS = [
    (Profile, 'photo', 'MEDIA_ROOT', False),
    (Profile, 'cv', 'PRIVATE_MEDIA_ROOT', True),
    (Project, 'image', 'MEDIA_ROOT', False),
    (Certificate, 'file', 'PRIVATE_MEDIA_ROOT', True),
]


class Command(BaseCommand):
    help = 'Copia la hoja de vida, los certificados y las imágenes de este computador a la base de datos.'

    def handle(self, *args, **options):
        copied = missing = 0
        for model, field, root_setting, private in FIELDS:
            root = Path(getattr(settings, root_setting))
            for obj in model.objects.exclude(**{field: ''}):
                name = getattr(obj, field).name
                path = root / name
                if not path.is_file():
                    self.stderr.write(f'No se encontró {path}')
                    missing += 1
                    continue
                data = path.read_bytes()
                StoredFile.objects.update_or_create(
                    name=name,
                    defaults={'content': data, 'size': len(data), 'private': private},
                )
                self.stdout.write(f'Copiado: {name}')
                copied += 1
        self.stdout.write(self.style.SUCCESS(f'{copied} archivos copiados, {missing} sin encontrar.'))
