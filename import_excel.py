# -*- coding: utf-8 -*-
"""
Excel 数据一键导入脚本
用法：  python import_excel.py 数据文件.xlsx
规则：  按 sheet 名前缀识别 7 张表；空单元格 -> NULL/空字符串；
        以唯一键（assembly_id / seq_name / cid / protein_name+cid）做 update_or_create，
        重复执行不会产生重复数据。
"""
import sys
import os
from datetime import datetime, date

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ordb.settings")

import django
django.setup()

from django.apps import apps
from openpyxl import load_workbook

from genome.models import GenomeInfo, FoodLabelAnnotation
from protein.models import SpeciesInfo, SequenceInfo
from voc.models import VocInfo
from docking.models import DockScore, VocMol2


def norm_text(v):
    """文本字段：None -> ''；数字转干净字符串（8857.0 -> '8857'）"""
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v).strip()


def convert(model_field, value):
    """按模型字段类型转换 Excel 单元格值"""
    if value is None or (isinstance(value, str) and not value.strip()):
        return "" if model_field.get_internal_type() in ("CharField", "TextField") else None
    t = model_field.get_internal_type()
    if t in ("CharField", "TextField"):
        return norm_text(value)
    if t in ("IntegerField", "BigIntegerField"):
        return int(float(value))
    if t == "FloatField":
        return float(value)
    if t == "DateField":
        if isinstance(value, datetime):
            return value.date()
        if isinstance(value, date):
            return value
        return date.fromisoformat(str(value).strip()[:10])
    return value


def sheet_rows(wb, prefix):
    """找到指定前缀的 sheet，返回 (字段名列表, 数据行迭代器)，自动跳过空行"""
    name = next((n for n in wb.sheetnames if n.startswith(prefix)), None)
    if name is None:
        return None, []
    ws = wb[name]
    headers = [norm_text(c.value) for c in ws[1]]
    rows = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        if all(v is None or str(v).strip() == "" for v in row):
            continue
        rows.append(dict(zip(headers, row)))
    return name, rows


def import_simple(wb, prefix, model, unique_field):
    """直接映射型：列名与模型字段同名"""
    name, rows = sheet_rows(wb, prefix)
    if not rows:
        print(f"[跳过] {prefix}: 无数据")
        return
    fields = {f.name: f for f in model._meta.fields}
    ok = 0
    for r in rows:
        data = {k: convert(fields[k], v) for k, v in r.items() if k in fields}
        data.pop("id", None)
        if not data.get(unique_field):
            continue
        model.objects.update_or_create(**{unique_field: data.pop(unique_field)},
                                       defaults=data)
        ok += 1
    print(f"[完成] {name}: {ok} 行 -> {model._meta.db_table}")


def run(path):
    wb = load_workbook(path, data_only=True)

    import_simple(wb, "1_", SpeciesInfo, "assembly_id")
    import_simple(wb, "2_", GenomeInfo, "assembly_id")

    # 蛋白序列表：assembly_id -> 物种外键
    name, rows = sheet_rows(wb, "3_")
    ok = skip = 0
    for r in rows:
        sp = SpeciesInfo.objects.filter(assembly_id=norm_text(r.get("assembly_id"))).first()
        if sp is None or not norm_text(r.get("seq_name")):
            skip += 1
            continue
        SequenceInfo.objects.update_or_create(
            seq_name=norm_text(r["seq_name"]),
            defaults=dict(species=sp,
                          cds_sequence=norm_text(r.get("cds_sequence")),
                          protein_sequence=norm_text(r.get("protein_sequence")),
                          pdb_file=norm_text(r.get("pdb_file"))))
        ok += 1
    print(f"[完成] {name}: {ok} 行 -> SequenceInfo（跳过 {skip} 行：物种不存在或缺 seq_name）")

    # 食性标注表：assembly_id -> 基因组一对一
    name, rows = sheet_rows(wb, "4_")
    ok = skip = 0
    for r in rows:
        g = GenomeInfo.objects.filter(assembly_id=norm_text(r.get("assembly_id"))).first()
        if g is None or not norm_text(r.get("name")):
            skip += 1
            continue
        FoodLabelAnnotation.objects.update_or_create(
            genome=g,
            defaults=dict(name=norm_text(r.get("name")),
                          abbr=norm_text(r.get("abbr")),
                          complete_normal_count=(int(r["complete_normal_count"])
                                                 if r.get("complete_normal_count") is not None else None),
                          tmvec_or=(int(r["tmvec_or"])
                                    if r.get("tmvec_or") is not None else None),
                          larval=norm_text(r.get("larval")),
                          adult=norm_text(r.get("adult")),
                          orco=norm_text(r.get("orco"))))
        ok += 1
    print(f"[完成] {name}: {ok} 行 -> FoodLabelAnnotation（跳过 {skip} 行）")

    import_simple(wb, "5_", VocInfo, "cid")

    # 对接评分表：联合唯一键
    name, rows = sheet_rows(wb, "6_")
    ok = 0
    for r in rows:
        pn, cid = norm_text(r.get("protein_name")), norm_text(r.get("cid"))
        if not pn or not cid or r.get("score") is None:
            continue
        DockScore.objects.update_or_create(protein_name=pn, cid=cid,
                                           defaults=dict(score=float(r["score"])))
        ok += 1
    print(f"[完成] {name}: {ok} 行 -> DOCK38_DOCK_SCORE")

    # mol2 资源表
    name, rows = sheet_rows(wb, "7_")
    ok = 0
    for r in rows:
        pn, cid = norm_text(r.get("protein_name")), norm_text(r.get("cid"))
        if not pn or not cid:
            continue
        VocMol2.objects.update_or_create(protein_name=pn, cid=cid,
                                         defaults=dict(mol2_file=norm_text(r.get("mol2_file"))))
        ok += 1
    print(f"[完成] {name}: {ok} 行 -> DOCK38_VOC_MOL2")

    print("\n=== 当前数据库总量 ===")
    for m in (SpeciesInfo, GenomeInfo, SequenceInfo, FoodLabelAnnotation,
              VocInfo, DockScore, VocMol2):
        print(f"  {m._meta.db_table}: {m.objects.count()} 条")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("用法: python import_excel.py 数据文件.xlsx")
    run(sys.argv[1])
