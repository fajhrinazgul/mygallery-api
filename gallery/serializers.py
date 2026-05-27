from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Album, Photo, Story
from rest_framework.validators import ValidationError


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email"]


class AlbumSerializer(serializers.ModelSerializer):
    photo_count = serializers.IntegerField(source="photos.count", read_only=True)

    class Meta:
        model = Album
        fields = [
            "id",
            "name",
            "description",
            "cover_image",
            "photo_count",
            "created_at",
        ]


class PhotoSerializer(serializers.ModelSerializer):
    # user = UserSerializer(read_only=True)
    user = serializers.PrimaryKeyRelatedField(read_only=True)
    width = serializers.SerializerMethodField()
    height = serializers.SerializerMethodField()

    class Meta:
        model = Photo
        fields = [
            "id",
            "user",
            "album",
            "image",
            "width",
            "height",
            "title",
            "caption",
            "is_favorite",
            "created_at",
        ]

    def get_width(self, obj):
        if obj.image:
            try:
                return obj.image.width
            except Exception:
                return None
        else:
            return None

    def get_height(self, obj):
        if obj.image:
            try:
                return obj.image.height
            except Exception:
                return None
        else:
            return None

    def validate_album(self, value):
        """
        'value' di sini adalah objek model Album yang dikirim oleh user lewat request.
        Kita akan mencocokkan pemilik album tersebut dengan user yang sedang login.
        """
        request = self.context.get("request")

        # Jika foto diunggah tanpa memilih album (berdiri sendiri di Beranda), loloskan validasi
        if value is None:
            return value

        # Periksa apakah user yang sedang login adalah pemilik dari album tersebut
        if request and hasattr(request, "user"):
            current_user = request.user

            # Jika pemilik album (value.user) TIDAK SAMA dengan user yang login (current_user)
            if value.user != current_user:
                raise ValidationError(
                    "Anda tidak memiliki izin untuk menambahkan foto ke dalam album milik orang lain."
                )

        return value


class StorySerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    photos = PhotoSerializer(many=True, read_only=True)
    photo_ids = serializers.PrimaryKeyRelatedField(
        many=True, write_only=True, queryset=Photo.objects.all(), source="photos"
    )

    class Meta:
        model = Story
        fields = [
            "id",
            "user",
            "title",
            "content",
            "date_of_event",
            "photos",
            "photo_ids",
            "created_at",
        ]

    def validate_photo_ids(self, value):
        """
        'value' di sini adalah daftar (list) objek model Photo hasil konversi dari 'photo_ids'.
        Kita akan menyisir setiap foto untuk memastikan tidak ada foto milik orang lain.
        """
        request = self.context.get("request")

        if request and hasattr(request, "user"):
            current_user = request.user

            # Periksa setiap objek foto yang dikirim dalam request
            for photo in value:
                # Jika ditemukan ada foto yang pemiliknya BUKAN user yang sedang login
                if photo.user != current_user:
                    raise ValidationError(
                        f"Foto dengan ID {photo.id} bukan milik Anda. Anda tidak bisa memasukkan foto orang lain ke dalam cerita Anda."
                    )

        return value


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "first_name", "last_name", "username", "email", "password"]
        extra_kwargs = {"password": {"write_only": True}}

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user
