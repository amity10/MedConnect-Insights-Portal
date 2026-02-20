from django.http import JsonResponse, FileResponse
from django.views.decorators.csrf import csrf_exempt
from health.models import VisitRecord, VisitFile


@csrf_exempt
def upload_visit_files_api(request, visit_id):

    if not request.user.is_authenticated:
        return JsonResponse({"error": "Login required"}, status=401)

    try:
        visit = VisitRecord.objects.get(id=visit_id, user=request.user)
    except VisitRecord.DoesNotExist:
        return JsonResponse({"error": "Invalid visit ID"}, status=404)

    if request.method != "POST":
        return JsonResponse({"error": "Use POST request"}, status=405)

    if "file" not in request.FILES:
        return JsonResponse({"error": "No file uploaded"}, status=400)

    uploaded_file = request.FILES["file"]
    visit.prescription_file = uploaded_file
    visit.save()

    return JsonResponse({
        "ok": True,
        "message": "File uploaded successfully",
        "filename": uploaded_file.name
    })


@csrf_exempt
def download_visit_file_api(request, file_id):

    if not request.user.is_authenticated:
        return JsonResponse({"error": "Login required"}, status=401)

    try:
        vf = VisitFile.objects.get(id=file_id)
    except VisitFile.DoesNotExist:
        return JsonResponse({"error": "File not found"}, status=404)

    if vf.visit.user != request.user:
        return JsonResponse({"error": "Unauthorized"}, status=403)

    return FileResponse(vf.file.open("rb"), as_attachment=True)
