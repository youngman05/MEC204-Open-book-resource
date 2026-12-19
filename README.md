<div align="center">

# 📘 MEC204 Open-Book Exam Review

**XJTLU Mechanical Engineering Design · 开卷考试复习资料与课件合集**

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](./LICENSE)
[![Typeset](https://img.shields.io/badge/LaTeX-XeLaTeX-008080?logo=latex&logoColor=white)](./main.tex)
[![Topics](https://img.shields.io/badge/Topics-1%E2%80%9311_(918_Slides)-blue.svg)](./slides/README.md)
[![PDF](https://img.shields.io/badge/Download-Exam_Review_PDF-red.svg?logo=adobeacrobatreader&logoColor=white)](./MEC204-Exam-Review.pdf)

[English](#-mec204-open-book-exam-review) | [简体中文](#-mec204-开卷考试复习资料)

</div>

An independently prepared, Chinese-language mechanical engineering design exam review. It organizes key concepts, equations, problem-solving steps, and exam lookup notes across force analysis, stress, material properties, failure criteria, fatigue, shafts, bearings, gears, belts, springs, and screws.

[Download the compiled review PDF](MEC204-Exam-Review.pdf)

[Download the companion lecture-slide booklet](MEC204-Lecture-Slides.pdf) · [Slide page lookup and booklet build instructions](slides/README.md)

## 📦 What's included

- The compiled review PDF and its editable XeLaTeX source.
- Fifteen topical review chapters and the shared typesetting preamble.
- The review's lecture-slide illustrations under `figures/`. The PDF preserves all 64 image placements from the original review, backed by 63 selected image files.
- The original 247-page, landscape A4 lecture-slide booklet covering Topic 1–11: 918 slides, four per content page, with contents, topic separators, and numbered footers.
- The booklet's Python generation scripts, input manifest, and topic/slide-to-booklet page guide. The booklet is generated with PyMuPDF; it has no separate LaTeX source.

Use both PDFs together. References such as `Topic 6 p.51` in the review refer to the original topic's slide page, which is on page 134 of the companion booklet. The booklet is copied unchanged from the final local handout, preserving its original order and page numbers. See the [lookup guide](slides/README.md) for every topic.

Individual source-deck PDFs, past exam papers and solutions, unrelated PDFs, local environment files, old booklet exports, and intermediate build products are excluded. The complete Topic 1–11 slide content is available in the companion booklet.

## 🛠️ Build the PDF

Install a TeX distribution with XeLaTeX, `latexmk`, `makeindex`, `ctex`, and the packages used in `preamble.tex`.

On Windows (MiKTeX or TeX Live):

```powershell
New-Item -ItemType Directory -Force build | Out-Null
latexmk -pdfxe -outdir=build -interaction=nonstopmode -file-line-error main.tex
Copy-Item build/main.pdf MEC204-Exam-Review.pdf
```

On macOS or Linux:

```sh
mkdir -p build
latexmk -xelatex -outdir=build -interaction=nonstopmode -file-line-error main.tex
cp build/main.pdf MEC204-Exam-Review.pdf
```

## ⚖️ Scope and attribution

This is a student-created study aid. It is not affiliated with or endorsed by the University of Liverpool or Xi'an Jiaotong-Liverpool University. The lecture-slide booklet and selected lecture-slide images remain subject to the rights of their respective owners and are not covered by this repository's CC BY 4.0 license.

The original notes and source files in this repository are offered under [CC BY 4.0](LICENSE). This license does not cover third-party course materials.

---

# 📚 MEC204 开卷考试复习资料

这是一份独立整理的中文机械工程设计复习资料，归纳了受力分析、应力、材料性质、失效准则、疲劳、轴、轴承、齿轮、带传动、弹簧和螺纹紧固件等主题。

仓库提供两份配套 PDF：自制复习笔记和原版 247 页 PPT 合集。复习笔记保留全部 64 处图片展示（63 张独立图片），并提供 XeLaTeX 源文件。PPT 合集包含 Topic 1–11 的 918 页幻灯片，每张 A4 横向纸排四页，保留原目录、分隔页和页脚页码。

笔记中的“Topic X p.Y”指该主题课件的原始页码，不是合集的总页码。例如“Topic 6 p.51”对应合集第 134 页。可通过[页码对照说明](slides/README.md)直接查找。合集沿用原文件，未重新排版；其实际生成源码为 Python 脚本，没有独立的 `.tex` 文件。原始单个课件、往年试卷及答案、旧导出版本和编译缓存未提交。

本资料由学生独立整理，与西交利物浦大学及课程授课方无官方关联。仓库作者原创的笔记和源文件采用 CC BY 4.0 许可；PPT 合集和讲义配图仍受各自权利方许可约束，不包含在本仓库许可内。
