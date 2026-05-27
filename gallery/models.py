from django.db import models
from django.contrib.auth.models import User
import os.path
import uuid


def get_image_album(instance, filename):
    ext = os.path.splitext(filename)[1]
    return os.path.join(
        "album_covers",
        str(uuid.uuid5(uuid.NAMESPACE_DNS, instance.name)).replace("-", "") + ext,
    )


def get_image_photo(instance, filename):
    ext = os.path.splitext(filename)[1]
    return os.path.join(
        "gallery_photos",
        str(uuid.uuid5(uuid.NAMESPACE_DNS, instance.title)).replace("-", "") + ext,
    )


class Album(models.Model):
    """Model untuk halaman koleksi"""

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="albums")
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    cover_image = models.ImageField(upload_to=get_image_album, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.user.username}"


class Photo(models.Model):
    """Model untuk beranda, Fitur unggah dan isi dari album"""

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="photos")
    album = models.ForeignKey(
        Album, on_delete=models.SET_NULL, null=True, blank=True, related_name="photos"
    )
    image = models.ImageField(upload_to=get_image_photo)
    # image_width = models.IntegerField(null=True, blank=True, editable=False)
    # image_height = models.IntegerField(null=True, blank=True, editable=False)
    title = models.CharField(max_length=150, blank=True)
    caption = models.TextField(blank=True)
    is_favorite = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title if self.title else f"Photo {self.id} by {self.user.username}"


class Story(models.Model):
    """Model untuk halaman cerita Kita (Timeline/Jurnal)"""

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="stories")
    title = models.CharField(max_length=200)
    content = models.TextField()
    date_of_event = models.DateField()

    photos = models.ManyToManyField(Photo, related_name="stories")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date_of_event"]  # Mengurutkan secara kronologis (terbaru di atas)

    def __str__(self):
        return self.title
