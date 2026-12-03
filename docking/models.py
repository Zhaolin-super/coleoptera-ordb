# -*- coding: utf-8 -*-
"""Docking 模块：对接评分表 + 配体mol2资源表（对应文档表 4-6、4-7）"""
from django.db import models


class DockScore(models.Model):
    """DOCK38评分表：protein_name + cid 联合唯一"""
    protein_name = models.CharField("蛋白名称", max_length=128)
    cid = models.CharField("化合物编号", max_length=64)
    score = models.FloatField("对接打分值")

    class Meta:
        db_table = "DOCK38_DOCK_SCORE"
        verbose_name = verbose_name_plural = "对接评分"
        constraints = [
            models.UniqueConstraint(fields=["protein_name", "cid"],
                                    name="uniq_dockscore_protein_cid"),
        ]
        indexes = [
            models.Index(fields=["protein_name", "cid"], name="idx_dockscore_query"),
        ]

    def __str__(self):
        return f"{self.protein_name} × {self.cid} = {self.score}"


class VocMol2(models.Model):
    """DOCK38配体mol2资源表"""
    protein_name = models.CharField("蛋白名称", max_length=128)
    cid = models.CharField("化合物编号", max_length=64)
    mol2_file = models.CharField("mol2文件路径", max_length=255)

    class Meta:
        db_table = "DOCK38_VOC_MOL2"
        verbose_name = verbose_name_plural = "对接mol2文件"
        constraints = [
            models.UniqueConstraint(fields=["protein_name", "cid"],
                                    name="uniq_mol2_protein_cid"),
        ]

    def __str__(self):
        return f"{self.protein_name} × {self.cid}"
