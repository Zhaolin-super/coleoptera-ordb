from django.contrib import admin
from .models import SpeciesInfo, SequenceInfo


@admin.register(SpeciesInfo)
class SpeciesInfoAdmin(admin.ModelAdmin):
    list_display = ("assembly_id", "name", "abbr")
    search_fields = ("assembly_id", "name", "abbr")


@admin.register(SequenceInfo)
class SequenceInfoAdmin(admin.ModelAdmin):
    list_display = ("seq_name", "species", "has_pdb")
    search_fields = ("seq_name", "species__name", "species__assembly_id")
    list_filter = ("species",)

    @admin.display(boolean=True, description="有结构文件")
    def has_pdb(self, obj):
        return bool(obj.pdb_file)
