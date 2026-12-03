from django.contrib import admin
from .models import VocInfo


@admin.register(VocInfo)
class VocInfoAdmin(admin.ModelAdmin):
    list_display = ("cid", "compound_name", "label", "molecular_formula",
                    "molecular_weight", "pubchem_cid")
    search_fields = ("cid", "compound_name", "label", "synonyms_name1",
                     "synonyms_name2", "cas_num1")
    list_filter = ("label",)
