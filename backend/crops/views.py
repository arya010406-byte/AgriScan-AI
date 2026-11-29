from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Crop


@api_view(['GET'])
def crop_list(request):
    crops = Crop.objects.all()

    data = []

    for crop in crops:
        data.append({
            "id": crop.id,
            "name": crop.name,
            "scientific_name": crop.scientific_name,
            "description": crop.description,
            "image": request.build_absolute_uri(crop.image.url) if crop.image else None,
        })

    return Response(data)
@api_view(['GET'])
def disease_list(request):
    from .models import Disease

    diseases = Disease.objects.select_related('crop').all()

    data = []

    for disease in diseases:
        data.append({
            "id": disease.id,
            "crop": disease.crop.name,
            "crop_image": request.build_absolute_uri(disease.crop.image.url) if disease.crop.image else None,
            "name": disease.name,
            "symptoms": disease.symptoms,
            "description": disease.description,
        })

    return Response(data)