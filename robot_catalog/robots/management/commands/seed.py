from django.core.management.base import BaseCommand
from robots.models import Manufacturer, Robot, Application, Certification
from datetime import date


class Command(BaseCommand):
    help = 'Seed the database with sample robot data'

    def handle(self, *args, **kwargs):
        if Robot.objects.exists():
            self.stdout.write('Database already seeded.')
            return

        m1 = Manufacturer.objects.create(name='Boston Dynamics', country='USA',
            founded_year=1992, website='https://bostondynamics.com', is_active=True)
        m2 = Manufacturer.objects.create(name='ABB Robotics', country='Switzerland',
            founded_year=1988, website='https://abb.com/robotics', is_active=True)
        m3 = Manufacturer.objects.create(name='FANUC', country='Japan',
            founded_year=1956, website='https://fanuc.com', is_active=True)
        m4 = Manufacturer.objects.create(name='Unitree', country='China',
            founded_year=2016, website='https://unitree.com', is_active=True)
        m5 = Manufacturer.objects.create(name='KUKA', country='Germany',
            founded_year=1898, website='https://kuka.com', is_active=True)

        a1 = Application.objects.create(name='Manufacturing', description='Assembly lines, welding, material handling')
        a2 = Application.objects.create(name='Healthcare', description='Surgery, rehabilitation, patient care')
        a3 = Application.objects.create(name='Logistics', description='Warehouse automation, sorting, delivery')
        a4 = Application.objects.create(name='Education', description='STEM education, research, training')
        a5 = Application.objects.create(name='Defense', description='Surveillance, bomb disposal, combat support')
        a6 = Application.objects.create(name='Agriculture', description='Crop monitoring, harvesting, spraying')
        a7 = Application.objects.create(name='Entertainment', description='Theme parks, performances, consumer')

        r1 = Robot.objects.create(model_name='Spot', robot_type='industrial', year_released=2019,
            weight_kg=32.5, price=74500, description='Agile mobile robot for industrial inspection, data collection, and remote operation in hazardous environments.',
            is_autonomous=True, manufacturer=m1)
        r2 = Robot.objects.create(model_name='Atlas', robot_type='humanoid', year_released=2013,
            weight_kg=89.0, price=150000, description='Advanced humanoid robot designed for research, search-and-rescue, and emergency response scenarios.',
            is_autonomous=True, manufacturer=m1)
        r3 = Robot.objects.create(model_name='IRB 6700', robot_type='industrial', year_released=2015,
            weight_kg=1250, price=85000, description='Heavy-duty 6-axis industrial robot arm optimized for spot welding and material handling.',
            is_autonomous=False, manufacturer=m2)
        r4 = Robot.objects.create(model_name='Go2', robot_type='educational', year_released=2023,
            weight_kg=15.0, price=1600, description='Compact quadruped robot for education, research, and entertainment. Features AI-powered interaction.',
            is_autonomous=True, manufacturer=m4)
        r5 = Robot.objects.create(model_name='CRX-25iA', robot_type='service', year_released=2022,
            weight_kg=28.0, price=42000, description='Collaborative robot for assembly, packaging, inspection, and laboratory automation tasks.',
            is_autonomous=False, manufacturer=m3)
        r6 = Robot.objects.create(model_name='Da Vinci Xi', robot_type='medical', year_released=2014,
            weight_kg=880, price=2500000, description='Robotic surgical system enabling minimally invasive procedures with 3D high-definition vision.',
            is_autonomous=False, manufacturer=m2)
        r7 = Robot.objects.create(model_name='KR 1000 Titan', robot_type='industrial', year_released=2009,
            weight_kg=4950, price=120000, description='Heavy payload 6-axis robot capable of handling up to 1000 kg, ideal for foundry and construction.',
            is_autonomous=False, manufacturer=m5)
        r8 = Robot.objects.create(model_name='H1', robot_type='humanoid', year_released=2024,
            weight_kg=47.0, price=90000, description='General-purpose humanoid robot with advanced locomotion and manipulation capabilities.',
            is_autonomous=True, manufacturer=m4)

        Certification.objects.create(cert_number='CERT-SPOT-001', issue_date=date(2019,6,15),
            expiry_date=date(2027,6,15), robot=r1)
        Certification.objects.create(cert_number='CERT-ATLAS-20', issue_date=date(2020,3,1),
            expiry_date=date(2028,3,1), robot=r2)
        Certification.objects.create(cert_number='CERT-IRB6700', issue_date=date(2015,9,10),
            expiry_date=date(2026,9,10), robot=r3)
        Certification.objects.create(cert_number='CERT-GO2-23', issue_date=date(2023,11,20),
            expiry_date=date(2028,11,20), robot=r4)
        Certification.objects.create(cert_number='CERT-CRX25', issue_date=date(2022,1,15),
            expiry_date=date(2027,1,15), robot=r5)
        Certification.objects.create(cert_number='CERT-DVXI-14', issue_date=date(2014,7,1),
            expiry_date=date(2027,7,1), robot=r6)
        Certification.objects.create(cert_number='CERT-KR1000', issue_date=date(2010,2,20),
            expiry_date=date(2026,2,20), robot=r7)
        Certification.objects.create(cert_number='CERT-H1-24', issue_date=date(2024,1,10),
            expiry_date=date(2029,1,10), robot=r8)

        r1.applications.add(a3, a5)
        r2.applications.add(a5, a4)
        r3.applications.add(a1)
        r4.applications.add(a4, a7)
        r5.applications.add(a1, a2)
        r6.applications.add(a2)
        r7.applications.add(a1, a6)
        r8.applications.add(a4, a5, a3)

        self.stdout.write(self.style.SUCCESS('Seeded 8 robots, 5 manufacturers, 7 applications.'))
