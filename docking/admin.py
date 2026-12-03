from django.contrib import admin
from .models import DockScore, VocMol2


@admin.register(DockScore)
class DockScoreAdmin(admin.ModelAdmin):
    list_display = ("protein_name", "cid", "score")
    search_fields = ("protein_name", "cid")
    list_filter = ("protein_name",)
    ordering = ("score",)


@admin.register(VocMol2)
class VocMol2Admin(admin.ModelAdmin):
    list_display = ("protein_name", "cid", "mol2_file")
    search_fields = ("protein_name", "cid")
