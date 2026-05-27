from django.contrib import admin
from django.utils.html import format_html
from .models import Album, Photo, Story

# Mengubah Header & Judul Dashboard Utama Django Admin agar lebih personal
admin.site.site_header = "Administrasi MemoriKita"
admin.site.site_title = "MemoriKita Admin Portal"
admin.site.index_title = "Selamat Datang di Panel Kontrol Galeri"


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    # Field yang muncul di tabel utama
    list_display = ("show_cover", "name", "user", "get_photo_count", "created_at")

    # Field yang bisa diklik untuk masuk ke halaman edit
    list_display_links = ("show_cover", "name")

    # Fitur pencarian berdasarkan nama album dan username pemilik
    search_fields = ("name", "user__username", "description")

    # Filter di bilah kanan untuk mempermudah pengelompokan data
    list_filter = ("created_at", "user")

    # Mengatur urutan field di dalam form input detail
    fields = ("user", "name", "description", "cover_image")

    # Fungsi keren untuk menampilkan pratinjau lingkaran (avatar) cover album
    def show_cover(self, obj):
        if obj.cover_image:
            return format_html(
                '<img src="{}" style="width: 45px; height: 45px; object-fit: cover; border-radius: 12px; border: 2px solid #e2e8f0;" />',
                obj.cover_image.url,
            )
        return format_html(
            '<div style="width: 45px; height: 45px; border-radius: 12px; background-color: #f1f5f9; display: flex; align-items: center; justify-content: center; color: #94a3b8; font-size: 10px; font-weight: bold;">No Cover</div>'
        )

    show_cover.short_description = "Cover"

    # Fungsi menghitung jumlah foto dalam album secara real-time di tabel
    def get_photo_count(self, obj):
        return obj.photos.count()

    get_photo_count.short_description = "Total Foto"


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    # Menampilkan thumbnail foto, judul, album, status favorit, dan tanggal
    list_display = (
        "preview_image",
        "title",
        "album",
        "user",
        "is_favorite",
        "created_at",
    )
    list_display_links = ("preview_image", "title")

    # Membuat status 'is_favorite' bisa dicentang/diubah langsung dari tabel utama tanpa masuk ke dalam form!
    list_editable = ("is_favorite", "album")

    search_fields = ("title", "caption", "user__username", "album__name")
    list_filter = ("is_favorite", "created_at", "album", "user")

    # Form layout yang rapi menggunakan fieldsets (pembagian kategori)
    fieldsets = (
        ("Informasi Kepemilikan", {"fields": ("user", "album")}),
        ("Konten Foto", {"fields": ("image", "title", "caption", "is_favorite")}),
    )

    # Fungsi menampilkan pratinjau foto persegi panjang melengkung yang estetik
    def preview_image(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width: 75px; height: 50px; object-fit: cover; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.05);" />',
                obj.image.url,
            )
        return "No Image"

    preview_image.short_description = "Pratinjau"


@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "user",
        "date_of_event",
        "get_attached_photos_count",
        "created_at",
    )
    search_fields = ("title", "content", "user__username")
    list_filter = ("date_of_event", "created_at", "user")

    # Mempermudah pemilihan relasi Many-to-Many (Foto) dengan UI pencarian geser (Filter Horizontal)
    filter_horizontal = ("photos",)

    # Menyesuaikan tinggi baris input text area agar pas di layar
    def formfield_for_dbfield(self, db_field, **kwargs):
        formfield = super().formfield_for_dbfield(db_field, **kwargs)
        if db_field.name == "content":
            formfield.widget.attrs["rows"] = 5
            formfield.widget.attrs["style"] = "width: 100%; max-width: 720px;"
        return formfield

    def get_attached_photos_count(self, obj):
        return obj.photos.count()

    get_attached_photos_count.short_description = "Foto Terlampir"
