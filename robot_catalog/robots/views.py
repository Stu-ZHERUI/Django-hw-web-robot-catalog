from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib import messages
from datetime import datetime
from .models import Robot, Manufacturer, Certification, Application

ROBOT_TYPES = Robot.ROBOT_TYPES


def index(request):
    robots = Robot.objects.select_related('manufacturer')\
        .prefetch_related('applications').order_by('-year_released')
    stats = {
        'robot_count': Robot.objects.count(),
        'manufacturer_count': Manufacturer.objects.count(),
        'app_count': Application.objects.count(),
    }
    return render(request, 'robots/index.html', {'robots': robots, 'stats': stats})


def robot_detail(request, robot_id):
    robot = get_object_or_404(
        Robot.objects.select_related('manufacturer', 'certification')
        .prefetch_related('applications'),
        pk=robot_id
    )
    return render(request, 'robots/detail.html', {'robot': robot})


def robot_add(request):
    ctx = {
        'robot_types': ROBOT_TYPES,
        'manufacturers': Manufacturer.objects.filter(is_active=True).order_by('name'),
        'applications': Application.objects.order_by('name'),
        'errors': [],
        'form_data': {},
    }
    if request.method == 'GET':
        return render(request, 'robots/add.html', ctx)

    data = {
        'model_name': request.POST.get('model_name', '').strip(),
        'robot_type': request.POST.get('robot_type', ''),
        'year_released': request.POST.get('year_released', '').strip(),
        'weight_kg': request.POST.get('weight_kg', '').strip(),
        'price': request.POST.get('price', '').strip(),
        'description': request.POST.get('description', '').strip(),
        'is_autonomous': request.POST.get('is_autonomous') == 'on',
        'manufacturer_id': request.POST.get('manufacturer_id', ''),
        'cert_number': request.POST.get('cert_number', '').strip(),
        'issue_date': request.POST.get('issue_date', '').strip(),
        'expiry_date': request.POST.get('expiry_date', '').strip(),
        'app_ids': request.POST.getlist('app_ids'),
    }
    ctx['form_data'] = data
    errors = ctx['errors']

    if not data['model_name']:
        errors.append('Model name is required.')
    if data['robot_type'] not in dict(ROBOT_TYPES):
        errors.append('Please select a valid robot type.')
    if data['year_released']:
        try:
            yr = int(data['year_released'])
            if yr < 1950 or yr > 2030:
                errors.append('Year must be 1950-2030.')
        except ValueError:
            errors.append('Year must be a valid number.')
    if data['weight_kg']:
        try:
            w = float(data['weight_kg'])
            if w <= 0 or w > 100000:
                errors.append('Weight must be 1-100000 kg.')
        except ValueError:
            errors.append('Weight must be a valid number.')
    if data['price']:
        try:
            p = float(data['price'])
            if p < 0:
                errors.append('Price cannot be negative.')
        except ValueError:
            errors.append('Price must be a valid number.')
    if not data['manufacturer_id'] or \
            not Manufacturer.objects.filter(pk=data['manufacturer_id']).exists():
        errors.append('Please select a valid manufacturer.')
    if not data['cert_number']:
        errors.append('Certification number is required.')
    if not data['issue_date']:
        errors.append('Certification issue date is required.')
    elif data['issue_date']:
        try:
            datetime.strptime(data['issue_date'], '%Y-%m-%d')
        except ValueError:
            errors.append('Issue date format is invalid.')

    if errors:
        return render(request, 'robots/add.html', ctx)

    robot = Robot.objects.create(
        model_name=data['model_name'],
        robot_type=data['robot_type'],
        year_released=int(data['year_released']) if data['year_released'] else None,
        weight_kg=float(data['weight_kg']) if data['weight_kg'] else None,
        price=float(data['price']) if data['price'] else None,
        description=data['description'] or None,
        is_autonomous=data['is_autonomous'],
        manufacturer_id=int(data['manufacturer_id']),
    )
    Certification.objects.create(
        cert_number=data['cert_number'],
        issue_date=datetime.strptime(data['issue_date'], '%Y-%m-%d').date(),
        expiry_date=datetime.strptime(data['expiry_date'], '%Y-%m-%d').date()
        if data['expiry_date'] else None,
        robot=robot,
    )
    if data['app_ids']:
        robot.applications.set(Application.objects.filter(pk__in=data['app_ids']))

    messages.success(request, f'Robot "{robot.model_name}" added!')
    return redirect('index')


@require_POST
def robot_delete(request, robot_id):
    robot = get_object_or_404(Robot, pk=robot_id)
    name = robot.model_name
    robot.delete()
    messages.success(request, f'Robot "{name}" deleted.')
    return redirect('index')
