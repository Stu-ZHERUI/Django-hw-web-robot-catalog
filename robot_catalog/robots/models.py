from django.db import models


class Manufacturer(models.Model):
    name = models.CharField(max_length=120)
    country = models.CharField(max_length=60)
    founded_year = models.IntegerField(null=True, blank=True)
    website = models.URLField(max_length=200, null=True, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Application(models.Model):
    name = models.CharField(max_length=80)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name


class Robot(models.Model):
    ROBOT_TYPES = [
        ('industrial', 'Industrial'),
        ('service', 'Service'),
        ('humanoid', 'Humanoid'),
        ('military', 'Military'),
        ('educational', 'Educational'),
        ('medical', 'Medical'),
    ]
    model_name = models.CharField(max_length=120)
    robot_type = models.CharField(max_length=20, choices=ROBOT_TYPES)
    year_released = models.IntegerField(null=True, blank=True)
    weight_kg = models.FloatField(null=True, blank=True)
    price = models.FloatField(null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    is_autonomous = models.BooleanField(default=False)
    manufacturer = models.ForeignKey(Manufacturer, on_delete=models.CASCADE, related_name='robots')
    applications = models.ManyToManyField(Application, blank=True, related_name='robots')

    def __str__(self):
        return self.model_name


class Certification(models.Model):
    cert_number = models.CharField(max_length=80, unique=True)
    issue_date = models.DateField()
    expiry_date = models.DateField(null=True, blank=True)
    robot = models.OneToOneField(Robot, on_delete=models.CASCADE, related_name='certification')

    def __str__(self):
        return self.cert_number
