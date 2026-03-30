import os
import django
from django.utils import timezone

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from anketler.models import Soru, Secenek

def seed():
    # 1. Soru
    s1, created1 = Soru.objects.get_or_create(
        soru_metni="Şarkışla'da okumaktan mutlu musun?",
        defaults={'yayin_tarihi': timezone.now()}
    )
    if created1:
        Secenek.objects.create(soru=s1, secenek_metni="Evet")
        Secenek.objects.create(soru=s1, secenek_metni="Hayır")
        print("Soru 1 Eklendi")

    # 2. Soru
    s2, created2 = Soru.objects.get_or_create(
        soru_metni="Bu kuyuya sen mi indin atıldın mı?",
        defaults={'yayin_tarihi': timezone.now()}
    )
    if created2:
        Secenek.objects.create(soru=s2, secenek_metni="Kendim İndim")
        Secenek.objects.create(soru=s2, secenek_metni="Atıldım")
        print("Soru 2 Eklendi")

    # 3. Soru
    s3, created3 = Soru.objects.get_or_create(
        soru_metni="Şarkışla'dan gitmek istiyor musun?",
        defaults={'yayin_tarihi': timezone.now()}
    )
    if created3:
        Secenek.objects.create(soru=s3, secenek_metni="Evet")
        Secenek.objects.create(soru=s3, secenek_metni="Hayır")
        print("Soru 3 Eklendi")

if __name__ == '__main__':
    seed()
