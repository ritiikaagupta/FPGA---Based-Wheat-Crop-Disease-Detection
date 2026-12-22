
from PIL import Image, UnidentifiedImageError
from werkzeug.datastructures import FileStorage
import warnings

ALLOWED_FORMATS = {"JPEG", "PNG"}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB
MIN_DIMENSION = 32
MAX_PIXELS = 25_000_000


def validate_image(file: FileStorage):
    if not file or not file.filename:
        return False, "No image file was provided."

    # Check file extension
    extension = file.filename.rsplit(".", 1)[-1].lower()
    if extension not in {"jpg", "jpeg", "png"}:
        return False, "Only JPG, JPEG and PNG files are allowed."

    # Check file size
    file.stream.seek(0, 2)
    file_size = file.stream.tell()
    file.stream.seek(0)

    if file_size == 0:
        return False, "The uploaded file is empty."

    if file_size > MAX_FILE_SIZE:
        return False, "Image size must not exceed 5 MB."

    try:
        # Verify image format and integrity
        with warnings.catch_warnings():
            warnings.simplefilter("error", Image.DecompressionBombWarning)

            image = Image.open(file.stream)

            if image.format not in ALLOWED_FORMATS:
                return False, "Invalid image format."

            expected_format = "JPEG" if extension in {"jpg", "jpeg"} else "PNG"
            if image.format != expected_format:
                return False, "File extension does not match image format."

            width, height = image.size

            if width < MIN_DIMENSION or height < MIN_DIMENSION:
                return False, "Image dimensions must be at least 32 × 32 pixels."

            if width * height > MAX_PIXELS:
                return False, "Image dimensions are too large."

            image.verify()

            # Reopen and fully decode the image
            file.stream.seek(0)
            image = Image.open(file.stream)
            image.load()

        file.stream.seek(0)
        return True, "Image validation successful."

    except (UnidentifiedImageError, OSError, ValueError, SyntaxError,
            Image.DecompressionBombError, Image.DecompressionBombWarning):
        return False, "The image is corrupted or cannot be read."

    except Exception:
        return False, "Unable to validate the uploaded image."
