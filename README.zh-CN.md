# OEIS A279609 的单调不减性与黎曼猜想

**Chen Yanxi** · [英文论文](output/A279609.pdf) · [Lean 证明](lean/Paper.lean) · [Hexagon](https://hexagonmath.org/2612.01228) · [Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-12-14-000023&version=1) · [发行版](https://github.com/yxchen-leo/A279609-RH/releases) · [English](README.md)

[GitHub v1.0.2](https://github.com/yxchen-leo/A279609-RH/releases/tag/v1.0.2) 收录了 2026 年 12 月 18 日的[论文](paper/)及其 Lean 4.35.0 证明。[13 页 PDF](output/A279609.pdf) 和[独立编译的 TeX 投稿包](output/A279609-source.zip) 对应 [Hexagon v6](https://hexagonmath.org/2612.01228v6)。两份源码包的 `main.tex` 完全相同，Hexagon 的 PDF 在首页左侧带有版本标记。

| 阅读目的 | 相关材料 |
| --- | --- |
| 理解数学论证 | [证明思路](docs/proof-outline.md) · [论文结论与 Lean 定理对照表](docs/theorem-map.md) |
| 查看形式化 | [Lean 工程](lean/README.md) · [机器可读索引](formalization.yaml) · [独立题面](lean/Challenge.lean) |
| 复查结果 | [复现指南](docs/reproducibility.md) · [独立计算](computations/) · [核验记录](verification/) |
| 引用和了解贡献 | [BibTeX](citation.bib) · [引用信息](CITATION.cff) · [修订历史](HISTORY.md) · [贡献与 AI 使用说明](docs/contributions.md) |

[Paper.lean](lean/Paper.lean) 按论文顺序给出定理 1.1 的证明。[Palomar 题面](lean/Challenge.lean) 列出了其中的三个等价式。[前 22 项的取整结果](computations/README.md)另有独立的 Lean 核验。

[OEIS A279609](https://oeis.org/A279609) 按从小到大的顺序取所有 colossally abundant numbers（下称 CA 数），计算调和数表达式与约数和的差，再向下取整。前六项是 0、0、0、2、6、34。整数 $n\gt 1$ 是 CA 数，当且仅当存在 $\varepsilon\gt 0$ 使得函数 $k\mapsto \sigma(k)/k^{1+\varepsilon}$ 在所有整数 $k\gt 1$ 中于 $k=n$ 处取得最大值。若有并列，全部计入。

论文按公式和 CA 数的出现次序计算，输入 2 对应第 1 项。[OEIS 数表](https://oeis.org/A279609/b279609.txt) 从下标 2 开始编号。2026 年 12 月 15 日核对时，第 14 至 22 项的展示值均偏小。第 14 项（OEIS 下标 15）的输入为 367,567,200，公式给出 81,053,642，表中为 81,053,635。详见[前 22 项复算结果](computations/data/positions.csv)和[相应的 Lean 证明](computations/lean/OEISAudit.lean)。

用 $H_n$ 表示第 $n$ 个调和数，用 $\sigma(n)$ 表示 $n$ 的所有正约数之和。定义

$$
D(n)=H_n+e^{H_n}\log H_n-\sigma(n),\qquad F(n)=\lfloor D(n)\rfloor.
$$

**定理 1.1 证明以下四个命题等价。**

1. 黎曼猜想成立。
2. 函数 $F$ 在从小到大排列的 CA 数上单调不减。
3. 函数 $F$ 在同一序列上从某一项起单调不减。
4. 函数 $D$ 在全部 CA 数上有下界。

等价性本身没有确定黎曼猜想的真值。反方向的证明只需第 4 条。它先将 CA 数上的估计推广到所有充分大的整数，再利用黎曼猜想不成立时的振荡结论推出矛盾。

## 引理 6.1 和唯一的下降步

[引理 6.1](lean/Finite.lean) 证明从 2 到终点 $v$ 恰有 6,664 个 CA 数，之后的每个 CA 数都是 $v$ 的倍数。[枚举证明](lean/Enumeration.lean) 排除了相邻两项之间还有其他 CA 数的可能。6,663 次相邻比较中，取整前有 6,662 次严格增长。唯一的下降发生在 6 到 12 之间，两者取整都为 0。假设黎曼猜想成立，这也是整个序列唯一的下降步。

[完整证明入口](lean/Paper.lean) 按论文顺序列出定理陈述和公理依赖。下表列出各部分的源文件。

| 论文内容 | Lean 证明 |
| --- | --- |
| 定理 1.1 和 Lagarias 判据 | [论文顺序的证明](lean/Paper.lean)、[原等价性证明](lean/Equivalence.lean)、[背景结论](lean/Background.lean)、[小整数检验](lean/LagariasFinite.lean) |
| 引理 2.1、2.2、3.1、推论 4.2 和引理 5.1 | [支撑线、上界转移和导数估计](lean/PaperLemmas.lean)、[计算细节](lean/Details.lean) |
| 式（3.1）和（3.2） | [Robin 上界与振荡估计](lean/RobinProof.lean)、[初始区间](lean/Startup.lean)、[有限 CA 数的上界](lean/RobinRows.lean) |
| 素数幂分层和引理 4.1 | [分层公式及并列规则](lean/Layers.lean)、[大素数幂估计](lean/A279609.lean) |
| 式（6.1）至（6.3） | [终点与前六项](lean/Numbers.lean)、[截断参数](lean/Cutoff.lean)、[各参数下的极大元](lean/SupportPath.lean) |
| 级数余项、区间运算和数值表 | [余项](lean/Intervals.lean)、[定向舍入](lean/Rounding.lean)、[素数个数](lean/PrimeCount.lean)、[整数表](lean/NumericalTable.lean) |

## 两个定量估计

**命题 3.2** 说明，如果黎曼猜想不成立，则存在 $b\gt 0$ 和 $0 \lt \beta \lt 1/2$，使得无穷多个 CA 数满足

$$
D(n) \lt -b\frac{n\log\log n}{(\log n)^\beta}.
$$

[独立的振荡证明](lean/Oscillation.lean) 允许取 $b=1$。[论文第 3 节的证明](lean/Analytic.lean) 保留式（3.2）的指数，并取 $b=c/4$。第 8 节说明了两条证明之间的关系。

**式（5.3）** 设 $m \lt n$ 是相邻的两个 CA 数，且满足 $\log m\ge 100$ 和 $\log n\ge 65536$ 两个条件。只需 Robin 不等式在这两个端点成立，就有

$$
D(n)-D(m) \gt \frac{e^\gamma(n-m)}{100\log n}.
$$

这里 $\gamma$ 是欧拉常数。[Lean 证明](lean/Growth.lean) 先证明端点估计，再由适用于所有大于 5,040 的整数的 Robin 上界推出 `A279609Growth.equation12`。

## Palomar 形式化证明

工程包含从 Robin1984 和 PrimeNumberTheoremAnd 移植的解析数论源码。其余依赖见 [Lake 清单](lean/lake-manifest.json)。在本地核验证明无需登录任何证明平台。

[独立题面](lean/Challenge.lean) 只导入 Mathlib，列出定理 1.1 的三个等价条件。题面保留的唯一待证位置供 Comparator 对照使用。[证明入口](lean/Solution.lean) 导入论文的 Lean 证明，利用取整公式将数列的两种写法对应起来。证明不导入题面。

[Palomar v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-14-000023&version=1) 登记了[提交 `0d578ed`](https://github.com/yxchen-leo/A279609-RH/tree/0d578ed0f8abbd0e4b092d33cd9597bcd878ac56/lean) 中的 `A279609Registry.criteria`。这一条声明包含定理 1.1（原定理 1）的全部三个等价式。GitHub v1.0.2 沿用了相同的 Lean 证明源码、对照目标和固定依赖。前 22 项的补充证明单独核验。详见[迁移说明](lean/PORTING.md)。

## 如何核验

在仓库根目录运行以下命令。快速核验只需要 Python 3.10 或更高版本的标准库。

```sh
python -I scripts/verify_all.py --quick
```

快速核验只读取已保存的 Lean 记录，不调用 Lean 编译器。它会比对文件哈希、论文与 Lean 对照表及已保存的核验记录，并重新计算 6,663 步整数比较、前 22 项的取整值和图 1。脚本还会在临时目录中重新生成后续 857 步的证明数据，使有限计算与另一条证明所用的解析估计衔接。

完整核验需要 [Elan](https://github.com/leanprover/elan) 和 pdfLaTeX 或 Tectonic。下列命令还会使用 Poppler 测量页边距。若未安装 Poppler，可以去掉 `--measure`。

```sh
python -I scripts/verify_all.py --measure
```

如只核查 Lean，可运行 `python -I scripts/verify_all.py --lean-only`。该命令先用 Lake 构建工程，再用 Lean 内核重放证明所需的 190 个本地模块，检查论文列出的 83 条声明及登记定理的公理依赖，在本地核对题面，再单独检查前 22 项的 Lean 证明。具体步骤见 [Lean 工程说明](lean/README.md) 和[完整复现指南](docs/reproducibility.md)。

如果 Windows 在编译补充证明时提示无法写入 `HarmonicAudit.olean`，可按[临时目录说明](docs/reproducibility.md)指定可写目录。主工程已经构建完成时，可以单独重跑 `python -I scripts/check_positions.py`。

[原始核验记录](lean/Verification.txt) 列出了 10 个编号结论、17 个编号公式及相关计算的 Lean 陈述和公理依赖。两份主定理证明都只依赖 `propext`、`Classical.choice` 和 `Quot.sound`。

Lean 分 14 块核算前三个乘积之后的数值表，两项最小裕量均出现在最后一步。引理 6.1 另有一组用于证明严格增长的整数数据。Python 程序、堆实现和 SHA-256 哈希由复现脚本另行核对，程序本身未作形式化验证。

## 论文与许可

论文修订于 2026 年 12 月 18 日。[LaTeX 主文件](paper/main.tex) 按章节载入正文、矢量图和参考文献。[编译与打包说明](paper/README.md) 介绍了如何从同一份源码生成 PDF 和投稿包。

本版论文正文、TeX 源文件和 PDF 的版权归 Chen Yanxi（陈彦熹）所有，保留所有权利。旧版已授予的 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 权利继续有效。Lean 形式化证明、计算程序、核验与构建脚本及工作流采用 [Apache-2.0](LICENSE) 许可。第三方材料保留各自的许可与署名，详见 [NOTICE](NOTICE.md)。

OpenAI Codex 参与了证明开发、代码生成和测试，并撰写了大部分英文稿。陈彦熹已核查并理解论文的部分内容，其余部分尚未经过人工数学核查。详见[第 8 节](paper/sections/08-formalization.tex)和[新旧编号对照表](docs/theorem-map.md)。
