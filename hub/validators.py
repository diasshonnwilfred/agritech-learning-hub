import os
from django.core.exceptions import ValidationError
from PIL import Image, UnidentifiedImageError

ALLOWED_IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png'}
ALLOWED_IMAGE_FORMATS = {'JPEG', 'PNG'}
MAX_PROFILE_IMAGE_SIZE_BYTES = 2 * 1024 * 1024  # 2 MB


def validate_profile_image(uploaded_file):
    """Validate uploaded profile avatar: non-empty, <=2MB, JPG/JPEG/PNG, genuine image via Pillow."""
    if uploaded_file is None:
        return

    if getattr(uploaded_file, 'size', 0) <= 0:
        raise ValidationError('The uploaded file is empty. Please choose a valid JPG or PNG image.')

    if uploaded_file.size > MAX_PROFILE_IMAGE_SIZE_BYTES:
        max_mb = MAX_PROFILE_IMAGE_SIZE_BYTES // (1024 * 1024)
        raise ValidationError(f'Image file size must not exceed {max_mb} MB.')

    ext = os.path.splitext(uploaded_file.name or '')[1].lower()
    if ext not in ALLOWED_IMAGE_EXTENSIONS:
        raise ValidationError('Unsupported file format. Only JPG, JPEG, and PNG images are allowed.')

    # Verify actual binary image integrity with Pillow
    current_pos = uploaded_file.tell() if hasattr(uploaded_file, 'tell') else None
    try:
        img = Image.open(uploaded_file)
        img.verify()
        if img.format not in ALLOWED_IMAGE_FORMATS:
            raise ValidationError('Invalid image content. Only authentic JPEG or PNG files are accepted.')
    except (UnidentifiedImageError, OSError, ValueError) as exc:
        raise ValidationError('The selected file is not a valid or readable image.') from exc
    finally:
        if current_pos is not None and hasattr(uploaded_file, 'seek'):
            uploaded_file.seek(current_pos)
