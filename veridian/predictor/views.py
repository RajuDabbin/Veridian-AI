from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render
import os
import uuid
from django.conf import settings
from predictor.full_pipeline import get_prediction_json

@csrf_exempt
def predict_plant(request):
    if request.method == 'POST':
        image_file = request.FILES.get('image')  # Get uploaded image

        if not image_file:
            return JsonResponse({"error": "No image file uploaded"}, status=400)

        # Save image temporarily
        upload_dir = os.path.join(settings.BASE_DIR, 'temp_uploads')
        os.makedirs(upload_dir, exist_ok=True)

        temp_filename = f"{uuid.uuid4().hex}_{image_file.name}"
        temp_image_path = os.path.join(upload_dir, temp_filename)

        with open(temp_image_path, 'wb+') as f:
            for chunk in image_file.chunks():
                f.write(chunk)

        try:
            result = get_prediction_json(temp_image_path)
            return JsonResponse(result, json_dumps_params={'indent': 2})
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)
        finally:
            # Clean up temp file
            if os.path.exists(temp_image_path):
                os.remove(temp_image_path)

    return JsonResponse({"error": "Only POST allowed"}, status=405)

def chatbot(request):
    return render(request, 'chatbot.html')
