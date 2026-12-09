# MEC204 Open-Book Exam Review

An independently prepared, Chinese-language mechanical engineering design exam review. It organizes key concepts, equations, problem-solving steps, and exam lookup notes across force analysis, stress, material properties, failure criteria, fatigue, shafts, bearings, gears, belts, springs, and screws.

[Download the compiled review PDF](MEC204-Exam-Review.pdf)

## What's included

- The compiled review PDF and its editable XeLaTeX source.
- Fifteen topical review chapters and the shared typesetting preamble.
- The review's lecture-slide illustrations under `figures/`. The PDF preserves all 64 image placements from the original review, backed by 63 selected image files.

The release excludes the complete original lecture decks, past exam papers and solutions, unrelated PDFs, local environment files, and intermediate build products. Only images referenced by the review are included.

## Build the PDF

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

## Scope and attribution

This is a student-created study aid. It is not affiliated with or endorsed by the University of Liverpool or Xi'an Jiaotong-Liverpool University. The selected lecture-slide images remain subject to the rights of their respective owners and are not covered by this repository's CC BY 4.0 license.

The original notes and source files in this repository are offered under [CC BY 4.0](LICENSE). This license does not cover third-party course materials.

---

# MEC204 开卷考试复习资料

这是一份独立整理的中文机械工程设计复习资料，归纳了受力分析、应力、材料性质、失效准则、疲劳、轴、轴承、齿轮、带传动、弹簧和螺纹紧固件等主题。

仓库提供 PDF 成品、XeLaTeX 源文件和复习稿使用的讲义配图。PDF 保留原复习资料中的 64 处图片展示，对应 63 张独立图片；仅包含实际引用的图片，不包含完整课件、往年试卷及答案。

本资料由学生独立整理，与西交利物浦大学及课程授课方无官方关联。仓库作者原创的笔记和源文件采用 CC BY 4.0 许可；讲义配图仍受各自权利方许可约束，不包含在本仓库许可内。
