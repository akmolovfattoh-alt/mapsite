import uuid
from io import BytesIO

from django.core.files.base import ContentFile
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET, require_POST
from PIL import Image, ImageOps, UnidentifiedImageError

from .models import Review

MAX_PHOTO = 8 * 1024 * 1024


def index(request):
    return render(request, "maps/index.html")


def _dto(r):
    return {
        "author": r.author,
        "rating": r.rating,
        "text": r.text,
        "photo": r.photo.url if r.photo else None,
        "created": r.created.isoformat(),
    }


@require_GET
def reviews_list(request):
    key = request.GET.get("key", "")[:64]
    items = Review.objects.filter(place_key=key)[:200]
    return JsonResponse({"reviews": [_dto(r) for r in items]})


def _prepare_photo(f):
    """Уменьшаем фото до 1200px и сохраняем как JPEG."""
    img = Image.open(f)
    img = ImageOps.exif_transpose(img).convert("RGB")
    img.thumbnail((1200, 1200))
    buf = BytesIO()
    img.save(buf, "JPEG", quality=80)
    return ContentFile(buf.getvalue(), name=f"{uuid.uuid4().hex}.jpg")


@require_POST
def review_add(request):
    key = request.POST.get("key", "").strip()[:64]
    author = request.POST.get("author", "").strip()[:40]
    text = request.POST.get("text", "").strip()[:1000]
    name = request.POST.get("name", "").strip()[:255]
    try:
        rating = int(request.POST.get("rating", "0"))
    except ValueError:
        rating = 0

    if not key or not author or not 1 <= rating <= 5:
        return JsonResponse({"error": "Укажите имя и оценку от 1 до 5"}, status=400)

    photo = None
    f = request.FILES.get("photo")
    if f:
        if f.size > MAX_PHOTO:
            return JsonResponse({"error": "Фото больше 8 МБ"}, status=400)
        try:
            photo = _prepare_photo(f)
        except (UnidentifiedImageError, OSError):
            return JsonResponse({"error": "Файл не похож на изображение"}, status=400)

    r = Review.objects.create(place_key=key, place_name=name, author=author,
                              rating=rating, text=text, photo=photo)
    return JsonResponse({"review": _dto(r)}, status=201)
