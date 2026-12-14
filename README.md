# med-ai-research-tools

Open-source tools and notes for AI-assisted medical research.

## 简介

面向医学科研日常流程的轻量工具集，零第三方依赖（Python 3.10+ 标准库），
方便在医院/实验室电脑上直接运行。

## 功能

- **文献去重** `med_ai_tools.dedup`：按 DOI（自动规范化 `doi.org` 前缀与大小写）
  和「规范化标题 + 年份」对 PubMed / Web of Science / CNKI 导出的记录去重，
  附 CSV 命令行工具。
- **文本脱敏** `med_ai_tools.deidentify`：分享科研记录前，先把手机号、邮箱、
  身份证号、日期等直接标识符掩码（初筛工具，不替代机构脱敏审查）。
- **基础统计** `med_ai_tools.stats`：描述性统计（n、均值、标准差、中位数、
  范围）与 Welch t 检验（t、自由度、双侧 p 值），无需 scipy。

## 快速开始

```bash
# 文献 CSV 去重（表头需含 title / doi / year，缺失列按空处理）
python -m med_ai_tools.cli dedup examples/literature.csv out.csv

# 运行测试
python -m unittest discover -s tests -v
```

```python
from med_ai_tools import deduplicate_records, mask_identifiers, welch_t_test

records = deduplicate_records([
    {"title": "AI in Medicine", "doi": "10.1000/abc", "year": "2025"},
    {"title": "AI in Medicine", "doi": "https://doi.org/10.1000/ABC", "year": "2025"},
])  # -> 1 条

print(mask_identifiers("联系 13800000000"))  # 联系 [PHONE]
print(welch_t_test([1, 2, 3, 4], [5, 6, 7, 8]))
```

## 路线图

- 医学影像数据整理（DICOM 元数据清单、批量重命名）
- 实验记录模板与结构化导出
- 更多统计方法（配对检验、卡方检验）

## 许可证

本项目采用 MIT License。
