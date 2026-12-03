# -*- coding: utf-8 -*-
"""VOC 模块：挥发性化合物信息表（对应文档表 4-5）"""
from django.db import models


class VocInfo(models.Model):
    """VOC化合物信息表：cid 全库唯一，是对接模块的“化合物钥匙”。
    按文档设计，部分数值字段用字符串存储以提高导入鲁棒性。"""
    cid = models.CharField("化合物编号", max_length=64, unique=True)
    compound_name = models.CharField("化合物名称", max_length=255)
    datas_create = models.DateField("创建日期", null=True, blank=True)
    datas_modify = models.DateField("修改日期", null=True, blank=True)
    label = models.CharField("标签信息", max_length=255, blank=True)
    molecular_formula = models.CharField("分子式", max_length=128, blank=True)
    molecular_weight = models.CharField("分子量", max_length=64, blank=True)
    pubchem_cid = models.IntegerField("PubChem编号", null=True, blank=True)
    smiles = models.TextField("SMILES", blank=True)
    smiles_pubchem = models.TextField("PubChem SMILES", blank=True)
    synonyms_name1 = models.CharField("同义名称1", max_length=255, blank=True)
    synonyms_name2 = models.CharField("同义名称2", max_length=255, blank=True)
    synonyms_name3 = models.CharField("同义名称3", max_length=255, blank=True)
    synonyms_name4 = models.CharField("同义名称4", max_length=255, blank=True)
    synonyms_name5 = models.CharField("同义名称5", max_length=255, blank=True)
    cas_num1 = models.CharField("CAS编号1", max_length=64, blank=True)
    cas_num2 = models.CharField("CAS编号2", max_length=64, blank=True)
    cas_num3 = models.CharField("CAS编号3", max_length=64, blank=True)
    db2_file = models.CharField("db2文件路径", max_length=255, blank=True)
    sdf_file = models.CharField("sdf文件路径", max_length=255, blank=True)
    pdbqt_file = models.CharField("pdbqt文件路径", max_length=255, blank=True)
    png_file = models.CharField("结构图路径", max_length=255, blank=True)

    class Meta:
        db_table = "VocInfo"
        verbose_name = verbose_name_plural = "VOC化合物"

    def __str__(self):
        return f"{self.compound_name} (CID {self.cid})"
