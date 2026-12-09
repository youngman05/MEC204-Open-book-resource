# 配套 PPT 合集与页码对照

[下载 247 页 PPT 合集](../MEC204-Lecture-Slides.pdf) · [下载复习笔记](../MEC204-Exam-Review.pdf)

这里的合集是本地最终印刷版的原样副本，保留原目录、主题分隔页、四合一排版、装订留白和页脚编号 1–247。它包含 Topic 1–11 的 12 份课件（Topic 7 分 Bearing 1 和 Bearing 2），共 918 页原始幻灯片。保持当时的范围，不追加 Topic 0 或 Final Review，以免改变配套页码。

## 从笔记定位到合集

复习笔记中的 `Topic X p.Y` 是该主题原课件 PDF 内的第 Y 页。合集的页脚数字等于合集 PDF 的实际页序；它与原课件页码是两套编号。

每个主题从题名分隔页开始，后一页开始四合一内容。设目录中的题名页为 T，原课件页码为 s，则：

```text
合集页码 = T + ceil(s / 4)
格子位置 = (s - 1) % 4
            0：左上，1：右上，2：左下，3：右下
```

| 笔记中的主题 | 原课件页数 | 合集题名页 T | 合集内容页范围 |
|---|---:|---:|---:|
| Topic 1 — Force Analysis | 91 | 2 | 3–25 |
| Topic 2 — Stress Analysis | 90 | 26 | 27–49 |
| Topic 3 — Material Properties | 57 | 50 | 51–65 |
| Topic 4 — Failure Criteria | 78 | 66 | 67–86 |
| Topic 5 — Fatigue Analysis | 131 | 87 | 88–120 |
| Topic 6 — Shafts | 87 | 121 | 122–143 |
| Topic 7 — Bearing 1 | 86 | 144 | 145–166 |
| Topic 7 — Bearing 2 / Lubrication | 29 | 167 | 168–175 |
| Topic 8 — Gears | 88 | 176 | 177–198 |
| Topic 9 — Belts | 51 | 199 | 200–212 |
| Topic 10 — Springs | 50 | 213 | 214–226 |
| Topic 11 — Screws | 80 | 227 | 228–247 |

例如：`Topic 6 p.51` → 合集第 134 页左下；`Topic 7 Bearing 1 p.80` → 第 164 页右下；`Topic 10 p.29` → 第 221 页左上；`Topic 11 p.65` → 第 244 页左上。

## 生成源码

合集由 PyMuPDF 直接拼版原课件 PDF，保留矢量文字和图线，没有独立的 LaTeX 文档。仓库收录实际生成程序：

- [make_pdf_4up.py](../scripts/make_pdf_4up.py)：目录、主题分隔页、四合一排版和装订留白。
- [add_pdf_page_numbers.py](../scripts/add_pdf_page_numbers.py)：居中的页脚编号。
- [build_slide_booklet.py](../scripts/build_slide_booklet.py)：读取[原始顺序与排版配置](booklet.json)，核对输入版本并调用上述程序。

重建需要 Python 3.11+，以及本地提供 `booklet.json` 列出的 12 份原始课件 PDF。原始单个 PDF 不重复收录，完整课件内容已包含在合集内。输入文件的 SHA-256 和页数用于检查是否与这套笔记、合集为同一版本。

在仓库根目录运行：

```sh
python -m pip install -r requirements-slides.txt
python scripts/build_slide_booklet.py --input-dir raw_pptx --output build/MEC204-Lecture-Slides.pdf
```

将原课件放在本地 `raw_pptx/`，文件名保持与 `booklet.json` 一致；也可用 `--input-dir` 指定其他目录。`raw_pptx/` 和 `build/` 均被 `.gitignore` 排除。

合集原文件 SHA-256：

```text
d29325dd678172bea2c9e4e874a32143e361919fd5cff519b26f398acbfc1ba2
```

PPT 合集属于课程资料，不包含在原创笔记的 CC BY 4.0 许可范围内。
