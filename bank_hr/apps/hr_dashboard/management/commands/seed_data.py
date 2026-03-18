from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from apps.jobs.models import Department, JobPosting
from apps.applications.models import Application

User = get_user_model()


class Command(BaseCommand):
    help = 'Veritabanına örnek veri yükler'

    def handle(self, *args, **kwargs):
        self.stdout.write('Örnek veriler yükleniyor...')

        # Departments
        departments = [
            ('Bireysel Bankacılık', 'BB'),
            ('Kurumsal Bankacılık', 'KB'),
            ('Bilgi Teknolojileri', 'BT'),
            ('Risk Yönetimi', 'RY'),
            ('İnsan Kaynakları', 'IK'),
            ('Hazine', 'HZ'),
            ('Dijital Bankacılık', 'DB'),
        ]
        dept_objs = {}
        for name, code in departments:
            dept, _ = Department.objects.get_or_create(code=code, defaults={'name': name})
            dept_objs[code] = dept
        self.stdout.write(self.style.SUCCESS(f'  {len(departments)} departman oluşturuldu'))

        # HR User
        hr_user, created = User.objects.get_or_create(
            username='hr_admin',
            defaults={
                'first_name': 'Ayşe',
                'last_name': 'Yılmaz',
                'email': 'ayse.yilmaz@finansbank.com',
                'role': 'hr',
                'department': 'İnsan Kaynakları',
                'is_staff': True,
            }
        )
        if created:
            hr_user.set_password('hr123456')
            hr_user.save()
            self.stdout.write(self.style.SUCCESS('  İK kullanıcısı: hr_admin / hr123456'))

        # Manager User
        manager, created = User.objects.get_or_create(
            username='manager',
            defaults={
                'first_name': 'Mehmet',
                'last_name': 'Kaya',
                'email': 'mehmet.kaya@finansbank.com',
                'role': 'manager',
                'is_staff': True,
            }
        )
        if created:
            manager.set_password('manager123')
            manager.save()
            self.stdout.write(self.style.SUCCESS('  Yönetici: manager / manager123'))

        # Test Applicant
        applicant, created = User.objects.get_or_create(
            username='test_aday',
            defaults={
                'first_name': 'Can',
                'last_name': 'Demir',
                'email': 'can.demir@email.com',
                'role': 'applicant',
                'phone': '0532 123 45 67',
            }
        )
        if created:
            applicant.set_password('aday123456')
            applicant.save()
            self.stdout.write(self.style.SUCCESS('  Test aday: test_aday / aday123456'))

        # Job Postings
        postings_data = [
            {
                'title': 'Kıdemli Python Geliştirici',
                'department': dept_objs['BT'],
                'location': 'İstanbul (Hibrit)',
                'employment_type': 'full_time',
                'experience_required': '3-5',
                'description': 'Dijital bankacılık platformumuzun backend altyapısını geliştirmek ve modernize etmek için deneyimli bir Python geliştirici arıyoruz.',
                'requirements': '- Python (Django/FastAPI) 3+ yıl deneyim\n- PostgreSQL veya benzeri ilişkisel veritabanı deneyimi\n- REST API tasarımı ve geliştirme\n- Git versiyon kontrol sistemi\n- Tercihen fintech deneyimi',
                'responsibilities': '- Mevcut mikro-servis mimarisine yeni modüller eklemek\n- API entegrasyonları geliştirmek\n- Kod incelemesi ve teknik dokümantasyon\n- Çevik takım süreçlerine katılım',
                'salary_min': 45000,
                'salary_max': 65000,
                'status': 'active',
            },
            {
                'title': 'Bireysel Bankacılık Uzmanı',
                'department': dept_objs['BB'],
                'location': 'İstanbul',
                'employment_type': 'full_time',
                'experience_required': '1-3',
                'description': 'Bireysel müşterilerimize yüksek kaliteli bankacılık hizmetleri sunmak ve portföy yönetimi gerçekleştirmek üzere uzman arıyoruz.',
                'requirements': '- Bankacılık veya finans alanında lisans mezunu\n- 1-3 yıl bireysel bankacılık deneyimi\n- Güçlü iletişim ve ikna becerileri\n- CRM sistemleri deneyimi',
                'responsibilities': '- Müşteri portföyünü büyütmek ve yönetmek\n- Mevduat, kredi ve yatırım ürünlerini tanıtmak\n- Müşteri memnuniyetini sağlamak',
                'salary_min': 28000,
                'salary_max': 38000,
                'status': 'active',
            },
            {
                'title': 'Risk Analisti',
                'department': dept_objs['RY'],
                'location': 'İstanbul',
                'employment_type': 'full_time',
                'experience_required': '3-5',
                'description': 'Kredi riski modellerimizi geliştirmek ve portföy risk analizleri yürütmek için analitik düşünceye sahip uzman arıyoruz.',
                'requirements': '- İstatistik, matematik veya mühendislik lisans/yüksek lisans\n- Python veya R ile veri analizi\n- Basel III/IV regülasyon bilgisi tercih edilir\n- İleri Excel ve SQL',
                'responsibilities': '- Kredi riski modelleme ve validasyon\n- Portföy stres testleri\n- Düzenleyici kuruluşlara raporlama\n- Risk raporlarının hazırlanması',
                'salary_min': 40000,
                'salary_max': 58000,
                'status': 'active',
            },
            {
                'title': 'Mobil Uygulama Geliştirici (React Native)',
                'department': dept_objs['DB'],
                'location': 'İstanbul (Uzaktan)',
                'employment_type': 'full_time',
                'experience_required': '1-3',
                'description': 'Milyonlarca kullanıcıya hizmet veren mobil bankacılık uygulamamızı geliştirme ekibimize katılacak yetenekli bir geliştirici arıyoruz.',
                'requirements': '- React Native ile 2+ yıl deneyim\n- iOS ve Android platform bilgisi\n- REST API entegrasyonu\n- Güvenli kodlama pratiği\n- Jest veya benzer test araçları',
                'responsibilities': '- Mobil uygulama özelliklerini tasarlayıp geliştirmek\n- Performans optimizasyonu\n- Kullanıcı geri bildirimleri doğrultusunda iyileştirme\n- CI/CD süreçlerine katılım',
                'salary_min': 38000,
                'salary_max': 55000,
                'status': 'active',
            },
            {
                'title': 'Hazine Uzmanı',
                'department': dept_objs['HZ'],
                'location': 'İstanbul',
                'employment_type': 'full_time',
                'experience_required': '5-10',
                'description': 'Banka hazine operasyonlarını yürütmek ve likidite yönetimi konusunda deneyimli uzman arıyoruz.',
                'requirements': '- Finans veya ekonomi alanında lisans/yüksek lisans\n- Hazine veya sermaye piyasaları 5+ yıl deneyim\n- Bloomberg Terminal kullanımı\n- CFA veya benzeri sertifikasyon tercih edilir',
                'responsibilities': '- Günlük likidite takibi ve yönetimi\n- Döviz ve faiz riski yönetimi\n- Finansal enstrüman alım-satım operasyonları',
                'salary_min': 60000,
                'salary_max': 85000,
                'status': 'active',
            },
            {
                'title': 'Yazılım Geliştirme Stajyeri',
                'department': dept_objs['BT'],
                'location': 'İstanbul',
                'employment_type': 'internship',
                'experience_required': '0',
                'description': 'BT ekibimizde çalışmak ve gerçek dünya projelerinde deneyim kazanmak isteyen yetenekli öğrenciler arıyoruz.',
                'requirements': '- Bilgisayar mühendisliği veya ilgili bölümlerde öğrenci (3. veya 4. sınıf)\n- Python veya Java temel bilgisi\n- Öğrenmeye açık ve meraklı',
                'responsibilities': '- Mevcut projelerde destek\n- Test senaryoları yazma\n- Teknik dokümantasyon',
                'salary_min': 8500,
                'salary_max': 10000,
                'status': 'active',
            },
        ]

        for data in postings_data:
            JobPosting.objects.get_or_create(
                title=data['title'],
                department=data['department'],
                defaults={**data, 'created_by': hr_user}
            )
        self.stdout.write(self.style.SUCCESS(f'  {len(postings_data)} iş ilanı oluşturuldu'))

        self.stdout.write(self.style.SUCCESS('\n✓ Tüm örnek veriler başarıyla yüklendi!'))
        self.stdout.write('\nGiriş bilgileri:')
        self.stdout.write('  İK Uzmanı  → hr_admin / hr123456')
        self.stdout.write('  Yönetici   → manager / manager123')
        self.stdout.write('  Test Aday  → test_aday / aday123456')
