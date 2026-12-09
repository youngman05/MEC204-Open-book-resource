# MEC204 Open-Book Exam Review

An independently prepared, Chinese-language mechanical engineering design exam review. It organizes key concepts, equations, problem-solving steps, and exam lookup notes across force analysis, stress, material properties, failure criteria, fatigue, shafts, bearings, gears, belts, springs, and screws.

[Download the compiled review PDF](MEC204-Exam-Review.pdf)

## What's included

- The compiled review PDF and its editable XeLaTeX source.
- Fifteen topical review chapters and the shared typesetting preamble.
- Text placeholders where full-page lecture-slide images were removed from the public release. Consult the official course handouts for those diagrams.

The release excludes original lecture decks, past exam papers and solutions, extracted slide/page images, unrelated PDFs, local environment files, and intermediate build products.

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

This is a student-created study aid. It is not affiliated with or endorsed by the University of Liverpool or Xi'an Jiaotong-Liverpool University. Course handouts and other third-party materials remain the property of their respective rights holders; they are not distributed here.

The original notes and source files in this repository are offered under [CC BY 4.0](LICENSE). This license does not cover third-party course materials.

---

# MEC204 开卷考试复习资料

这是一份独立整理的中文机械工程设计复习资料，归纳了受力分析、应力、材料性质、失效准则、疲劳、轴、轴承、齿轮、带传动、弹簧和螺纹紧固件等主题。

仓库提供 PDF 成品和 XeLaTeX 源文件。出于课程资料授权范围考虑，公开版本不包含课程讲义原页截图、原始课件、往年试卷及答案；PDF 中的占位说明提示读者对照课程官方讲义查看相关图示。

本资料由学生独立整理，与西交利物浦大学及课程授课方无官方关联。仓库作者原创的笔记和源文件采用 CC BY 4.0 许可；该许可不涵盖第三方课程资料。
