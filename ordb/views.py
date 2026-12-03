# -*- coding: utf-8 -*-
"""首页：展示四大模块的数据量概况（后续迭代为全局搜索入口）"""
from django.shortcuts import render

from genome.models import GenomeInfo
from protein.models import SpeciesInfo, SequenceInfo
from voc.models import VocInfo
from docking.models import DockScore


def home(request):
    stats = [
        {"name": "Genome 基因组", "count": GenomeInfo.objects.count(),
         "desc": "物种、组装统计与分类学层级"},
        {"name": "Protein 蛋白", "count": SequenceInfo.objects.count(),
         "desc": f"覆盖 {SpeciesInfo.objects.count()} 个物种的 OR 序列与结构"},
        {"name": "VOC 气味分子", "count": VocInfo.objects.count(),
         "desc": "挥发性化合物的理化性质与结构资源"},
        {"name": "Docking 分子对接", "count": DockScore.objects.count(),
         "desc": "受体-配体对接评分与构象文件"},
    ]
    return render(request, "home.html", {"stats": stats})
