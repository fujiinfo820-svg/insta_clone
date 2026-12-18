from django.conf import settings
from django.db import models
from django.db.models import F, Q


class Like(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="likes",
        verbose_name="ユーザー",
    )
    post = models.ForeignKey(
        "posts.Post",
        on_delete=models.CASCADE,
        related_name="likes",
        verbose_name="投稿",
    )
    created_at = models.DateTimeField("作成日時", auto_now_add=True)

    class Meta:
        verbose_name = "いいね"
        verbose_name_plural = "いいね"
        constraints = [
            models.UniqueConstraint(
                fields=["user", "post"],
                name="unique_like_user_post",
            ),
        ]
        indexes = [
            models.Index(fields=["post", "-created_at"], name="like_post_created_idx"),
        ]

    def __str__(self) -> str:
        return f"Like({self.user_id} -> {self.post_id})"


class Follow(models.Model):
    follower = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="following_relations",
        verbose_name="フォローする人",
    )
    following = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="follower_relations",
        verbose_name="フォローされる人",
    )
    created_at = models.DateTimeField("作成日時", auto_now_add=True)

    class Meta:
        verbose_name = "フォロー"
        verbose_name_plural = "フォロー"
        constraints = [
            models.UniqueConstraint(
                fields=["follower", "following"],
                name="unique_follow_pair",
            ),
            models.CheckConstraint(
                condition=~Q(follower=F("following")),
                name="prevent_self_follow",
            ),
        ]
        indexes = [
            models.Index(fields=["follower", "-created_at"], name="follow_follower_created_idx"),
            models.Index(fields=["following", "-created_at"], name="follow_following_created_idx"),
        ]

    def __str__(self) -> str:
        return f"Follow({self.follower_id} -> {self.following_id})"