# -*- coding: utf-8 -*-
"""Genome 模块：基因组信息表 + 食性/ORco标注表（对应文档表 4-3、4-4）"""
from django.db import models

LINEAGE_RANKS = ["cellularroot", "superkingdom", "kingdom", "phylum", "subphylum",
                 "class", "subclass", "order", "suborder", "infraorder",
                 "family", "subfamily", "tribe", "subtribe", "genus", "species"]


class GenomeInfo(models.Model):
    """基因组信息表：assembly_id 与物种表对齐"""
    assembly_id = models.CharField("基因组装配ID", max_length=64, unique=True)
    name = models.CharField("基因组名称", max_length=255)
    genome_size = models.BigIntegerField("基因组大小(bp)", null=True, blank=True)
    total_ungapped_length = models.BigIntegerField("去gap总长度", null=True, blank=True)
    number_of_chromosomes = models.IntegerField("染色体数量", null=True, blank=True)
    number_of_organelles = models.IntegerField("细胞器基因组数", null=True, blank=True)
    number_of_scaffolds = models.IntegerField("scaffold数量", null=True, blank=True)
    scaffold_n50 = models.BigIntegerField("scaffold N50", null=True, blank=True)
    scaffold_l50 = models.IntegerField("scaffold L50", null=True, blank=True)
    number_of_contigs = models.IntegerField("contig数量", null=True, blank=True)
    contig_n50 = models.BigIntegerField("contig N50", null=True, blank=True)
    contig_l50 = models.IntegerField("contig L50", null=True, blank=True)
    gc_percent = models.FloatField("GC含量(%)", null=True, blank=True)
    genome_coverage = models.CharField("基因组覆盖度", max_length=64, blank=True)
    assembly_level = models.CharField("组装水平", max_length=32, blank=True)
    view_sequences = models.TextField("可视化序列信息", blank=True)
    ncbi_taxonomy_id = models.IntegerField("NCBI分类ID", null=True, blank=True)
    current_name = models.CharField("当前名称", max_length=255, blank=True)
    genome_date = models.DateField("基因组发布日期", null=True, blank=True)

    class Meta:
        db_table = "GenomeInfo"
        verbose_name = verbose_name_plural = "基因组信息"

    def __str__(self):
        return f"{self.name} ({self.assembly_id})"


# 动态添加 lineage_cellularroot ~ lineage_species 共 16 个分类阶元字段
for _rank in LINEAGE_RANKS:
    GenomeInfo.add_to_class(
        f"lineage_{_rank}",
        models.CharField(f"分类阶元-{_rank}", max_length=255, blank=True),
    )


class FoodLabelAnnotation(models.Model):
    """食性/ORco标注表：与基因组信息一对一，标注不完整时主体数据仍可展示"""
    genome = models.OneToOneField(GenomeInfo, on_delete=models.CASCADE,
                                  related_name="food_label", verbose_name="对应基因组")
    name = models.CharField("食物名称", max_length=255)
    abbr = models.CharField("缩写", max_length=32, blank=True)
    complete_normal_count = models.IntegerField("InsectOR注释OR数量", null=True, blank=True)
    tmvec_or = models.IntegerField("TMvec筛选后OR数量", null=True, blank=True)
    larval = models.CharField("幼虫食性", max_length=255, blank=True)
    adult = models.CharField("成虫食性", max_length=255, blank=True)
    orco = models.CharField("Orco标注", max_length=255, blank=True)
    updated_at = models.DateTimeField("更新时间", auto_now=True)

    class Meta:
        db_table = "FoodLabelAnnotation"
        verbose_name = verbose_name_plural = "食性/ORco标注"

    def __str__(self):
        return f"{self.genome.assembly_id} - {self.name}"
