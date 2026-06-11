import os
import uuid
from werkzeug.utils import secure_filename


ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}


def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def save_uploaded_file(file_storage, upload_dir: str) -> str:
    filename = secure_filename(file_storage.filename or "")
    if not filename:
        raise ValueError("Image filename is required")
    if not allowed_file(filename):
        raise ValueError("Unsupported image format")

    ext = filename.rsplit(".", 1)[1].lower()
    stored_name = f"{uuid.uuid4().hex}.{ext}"
    abs_path = os.path.join(upload_dir, stored_name)
    file_storage.save(abs_path)
    return abs_path
