import uuid
from pathlib import Path
from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from PIL import Image, UnidentifiedImageError

ALLOWED_IMAGE_FORMATS = {"JPEG", "PNG", "WEBP"}
MAX_POST_IMAGE_BYTES = 5 * 1024 * 1024  # 5MB


def validate_post_image(file_obj) -> None:
    """投稿画像が安全な形式かつサイズ上限内か Pillow で検証する。"""
    if file_obj.size > MAX_POST_IMAGE_BYTES:
        raise ValidationError("投稿画像は5MB以下にしてください。")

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


def post_image_upload_to(instance, filename: str) -> str:
    """元のファイル名を破棄し、UUIDベースの安全な保存パスを返す。"""
    ext = Path(filename).suffix.lower()
    if ext not in {".jpg", ".jpeg", ".png", ".webp"}:
        ext = ".jpg"
    return f"posts/{uuid.uuid4().hex}{ext}"


class Post(models.Model):
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="posts",
        verbose_name="投稿者",
    )
    image = models.ImageField(
        "投稿画像",
        upload_to=post_image_upload_to,
        validators=[validate_post_image],
    )
    caption = models.TextField("キャプション", max_length=2200, blank=True)
    created_at = models.DateTimeField("作成日時", auto_now_add=True)
    updated_at = models.DateTimeField("更新日時", auto_now=True)

    class Meta:
        verbose_name = "投稿"
        verbose_name_plural = "投稿"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["author", "-created_at"], name="post_author_created_idx"),
            models.Index(fields=["-created_at"], name="post_created_desc_idx"),
        ]

    def __str__(self) -> str:
        return f"Post({self.pk}) by {self.author}"


class Comment(models.Model):
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name="comments",
        verbose_name="投稿",
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="comments",
        verbose_name="投稿者",
    )
    body = models.CharField("コメント", max_length=500)
    created_at = models.DateTimeField("作成日時", auto_now_add=True)

    class Meta:
        verbose_name = "コメント"
        verbose_name_plural = "コメント"
        ordering = ["created_at"]
        indexes = [
            models.Index(fields=["post", "created_at"], name="comment_post_created_idx"),
        ]

    def __str__(self) -> str:
        return f"Comment({self.pk}) on Post({self.post_id})"