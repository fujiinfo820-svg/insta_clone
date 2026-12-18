import uuid
from pathlib import Path
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.db import models
from PIL import Image, UnidentifiedImageError

ALLOWED_IMAGE_FORMATS = {"JPEG", "PNG", "WEBP"}
MAX_AVATAR_BYTES = 5 * 1024 * 1024  # 5MB


def validate_avatar_image(file_obj) -> None:
    """アップロードされたアバター画像が安全な画像形式かつサイズ上限内か検証する。"""
    if file_obj.size > MAX_AVATAR_BYTES:
        raise ValidationError("アイコン画像は5MB以下にしてください。")

    try:
        file_obj.seek(0)
        with Image.open(file_obj) as img:
            img.verify()
            image_format = (img.format or "").upper()
    except (UnidentifiedImageError, OSError) as exc:
        raise ValidationError("有効な画像ファイル（JPEG / PNG / WEBP）をアップロードしてください。") from exc
    finally:
        file_obj.seek(0)

    if image_format not in ALLOWED_IMAGE_FORMATS:
        raise ValidationError("JPEG、PNG、WEBP形式の画像のみアップロードできます。")


def avatar_upload_to(instance, filename: str) -> str:
    """元のファイル名を捨て、UUIDベースの安全なパスを返す。"""
    ext = Path(filename).suffix.lower()
    if ext not in {".jpg", ".jpeg", ".png", ".webp"}:
        ext = ".jpg"
    return f"avatars/{uuid.uuid4().hex}{ext}"


class User(AbstractUser):
    """Instagram風アプリ用のカスタムユーザーモデル。"""

    bio = models.TextField("自己紹介", max_length=150, blank=True)
    website = models.URLField("Webサイト", max_length=200, blank=True)
    avatar = models.ImageField(
        "プロフィール画像",
        upload_to=avatar_upload_to,
        validators=[validate_avatar_image],
        blank=True,
        null=True,
    )
    is_private = models.BooleanField("非公開アカウント", default=False)

    class Meta:
        verbose_name = "ユーザー"
        verbose_name_plural = "ユーザー"
        ordering = ["-date_joined"]

    def __str__(self) -> str:
        return self.username