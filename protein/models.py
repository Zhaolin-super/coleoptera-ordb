# -*- coding: utf-8 -*-
"""Protein 模块：物种表 + 蛋白序列表（对应文档表 4-1、4-2）"""
from django.db import models


class SpeciesInfo(models.Model):
    """物种表：assembly_id 是串联所有模块的“物种钥匙”"""
    assembly_id = models.CharField("基因组装配ID", max_length=64, unique=True)
    name = models.CharField("物种学名", max_length=255)
    abbr = models.CharField("物种缩写", max_length=32, blank=True)

    class Meta:
        db_table = "SpeciesInfo"
        verbose_name = verbose_name_plural = "物种"

    def __str__(self):
        return f"{self.name} ({self.assembly_id})"


class SequenceInfo(models.Model):
    """蛋白序列表：seq_name 全库唯一，是对接模块的“蛋白钥匙”"""
    species = models.ForeignKey(SpeciesInfo, on_delete=models.CASCADE,
                                related_name="sequences", verbose_name="所属物种")
    seq_name = models.CharField("蛋白名称", max_length=128, unique=True)
    cds_sequence = models.TextField("CDS序列")
    protein_sequence = models.TextField("蛋白序列")
    pdb_file = models.CharField("PDB结构文件路径", max_length=255, blank=True)

    class Meta:
        db_table = "SequenceInfo"
        verbose_name = verbose_name_plural = "蛋白序列"

    def __str__(self):
        return self.seq_name
