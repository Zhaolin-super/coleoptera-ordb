from django.contrib import admin
from .models import GenomeInfo, FoodLabelAnnotation


class FoodLabelInline(admin.StackedInline):
    model = FoodLabelAnnotation
    extra = 0


@admin.register(GenomeInfo)
class GenomeInfoAdmin(admin.ModelAdmin):
    list_display = ("assembly_id", "name", "assembly_level", "gc_percent",
                    "number_of_scaffolds", "genome_date")
    search_fields = ("assembly_id", "name", "current_name", "ncbi_taxonomy_id")
    list_filter = ("assembly_level", "lineage_order", "lineage_family")
    inlines = [FoodLabelInline]


@admin.register(FoodLabelAnnotation)
class FoodLabelAnnotationAdmin(admin.ModelAdmin):
    list_display = ("genome", "name", "larval", "adult", "orco", "updated_at")
    search_fields = ("genome__assembly_id", "genome__name", "name")
