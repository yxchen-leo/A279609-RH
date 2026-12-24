# OEIS A279609 的单调不减性与黎曼猜想

**Chen Yanxi** · [英文论文](output/A279609.pdf) · [Lean 证明](lean/Paper.lean) · [Hexagon v7](https://hexagonmath.org/2612.01228v7) · [Palomar v2](https://palomar-registry.org/entry?id=PALOMAR-2026-12-14-000023&version=2) · [发行版](https://github.com/yxchen-leo/A279609-RH/releases) · [English](README.md)

[OEIS A279609](https://oeis.org/A279609) 是否单调不减？论文证明，这个命题与黎曼猜想等价，两者的真值仍然未知。Gene Ward Smith 还提出一个更强的问题，将第 $j$ 项除以 $2^j$ 后，数列是否仍然单调不减？**这个加强版有反例，第一次下降发生在第 24 项到第 25 项。** 原数列在这里仍然增长。

仓库修订版 v1.1.2（2026 年 12 月 24 日）包含[17 页论文](output/A279609.pdf)、[分章源码](paper/)、[可独立编译的 TeX 源码](output/A279609-source.zip) 和 Lean 4.35.0 证明。[GitHub v1.1.1](https://github.com/yxchen-leo/A279609-RH/releases/tag/v1.1.1) 和 [Hexagon v7](https://hexagonmath.org/2612.01228v7) 收录 12 月 22 日稿，其中[命题 6.2](docs/priority-queue.md) 证明了枚举前 6,664 个 CA 数的优先队列算法正确。

| 阅读目的 | 相关材料 |
| --- | --- |
| 理解数学论证 | [证明思路](docs/proof-outline.md) · [论文结论与 Lean 定理对照表](docs/theorem-map.md) |
| 核查优先队列 | [可执行算法](lean/QueueRun.lean) · [正确性定理](lean/QueueCorrect.lean#L158) · [与 Python 逐项比对](verification/queue.log) |
| 查看形式化 | [Lean 工程](lean/README.md) · [声明索引](docs/statement-index.yaml) · [登记元数据](formalization.yaml) · [独立题面](lean/Challenge.lean) |
| 复查结果 | [复现指南](docs/reproducibility.md) · [独立计算](computations/) · [核验记录](verification/) |
| 引用和了解贡献 | [BibTeX](citation.bib) · [引用信息](CITATION.cff) · [修订历史](HISTORY.md) · [贡献与 AI 使用说明](docs/contributions.md) |

[Paper.lean](lean/Paper.lean) 按论文顺序证明定理 1.1。[Scaled.lean](lean/Scaled.lean) 证明加强版的首个反例和两条新推论。[独立题面](lean/Challenge.lean) 中的 13 项声明都能在 [Solution.lean](lean/Solution.lean) 中找到证明。

[OEIS A279609](https://oeis.org/A279609) 按从小到大的顺序取所有 colossally abundant numbers（下称 CA 数），计算调和数表达式与约数和的差，再向下取整。前六项是 0、0、0、2、6、34。整数 $n\gt 1$ 是 CA 数，当且仅当存在 $\varepsilon\gt 0$ 使得函数 $k\mapsto \sigma(k)/k^{1+\varepsilon}$ 在所有整数 $k\gt 1$ 中于 $k=n$ 处取得最大值。若有并列，全部计入。

论文按公式和 CA 数的出现次序计算，输入 2 对应第 1 项。[OEIS 数表](https://oeis.org/A279609/b279609.txt) 从下标 2 开始编号。2026 年 12 月 21 日复查时，第 14 至 22 项的展示值均偏小。第 14 项（OEIS 下标 15）的输入为 367,567,200，公式给出 81,053,642，表中为 81,053,635。Lean 先[按公式证明前 22 项](lean/OEISAudit.lean)，再[逐行证明与固定数据的差值](lean/HistoricalRows.lean#L36)。[复算说明](computations/README.md) 给出了[对照表](computations/data/positions.csv)的来源和原文件核对方法。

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

**推论 1.2 和推论 3.3** 又给出两个分别与黎曼猜想等价的条件。一个条件是每一项都非负，另一个条件是对每个整数 $k\gt 5040$ 都有 $\sigma(k)/k\le e^\gamma\log\log k$。后者就是 [Left to Solve 归约](https://github.com/lefttosolve2/open-math-agents/pull/227278) 中的 H3。证明等价关系后，H3 仍然需要无条件证明。

## 定理 7.1 和加强版的首个反例

按从小到大的顺序记 $c_1=2,c_2=6,\ldots$，令 $a_j=F(c_j)$。将第 $j$ 项除以 $2^j$ 后，相邻两项不下降当且仅当 $a_{j+1}\ge 2a_j$。[定理 7.1](paper/sections/07-intervals.tex) 验证了 $1\le j\le 23$ 的全部比较，并给出了第一次失败的精确数值。

| 项次 | CA 数 | 取整值 |
|---:|---:|---:|
| 23 | 9200527969062830400 | 1712740195139495761 |
| 24 | 395622702669701707200 | 70751447496390094448 |
| 25 | 791245405339403414400 | 140784258857100994253 |

这里 $a_{25}\gt a_{24}$，但 $2a_{24}-a_{25}=718636135679194643$。[Lean 证明](lean/Scaled.lean) 核验了项次、取整值和首次下降的位置。[独立计算程序](computations/scaled.py) 可以复算前 25 项。Lean 的下标 23 对应论文的第 24 项。若延续 OEIS 数表的行号，这一对会标作 25 和 26，均在原表 22 行之外。统一平移分母的指数不会改变比较结果。

## 引理 6.1 和取整前的唯一下降步

[引理 6.1](lean/Finite.lean) 证明从 2 到终点 $v$ 恰有 6,664 个 CA 数，之后的每个 CA 数都是 $v$ 的倍数。[枚举证明](lean/Enumeration.lean) 排除了相邻两项之间还有其他 CA 数的可能。6,663 次相邻比较中，取整前有 6,662 次严格增长。唯一的下降发生在 6 到 12 之间，两者取整都为 0。假设黎曼猜想成立，这也是整个序列唯一的下降步。

## 命题 6.2 和优先队列

[可执行程序](lean/QueueRun.lean) 从 1 出发，为不超过 65,536 的 6,542 个素数各保留一个候选项。每次取出上界最大的候选项后，用其下界与其余候选项的最大上界及截断值的上界比较。只有严格胜出时才更新。Lean 还证明了所有更大素数都达不到截断值。

[正确性定理](lean/QueueCorrect.lean#L158) 覆盖全部 6,664 步。每次更新后的乘积恰好是相应项次的 CA 数，保存的约数和正确。允许的选取次数少于 6,664 时，程序用尽步数并返回空结果。上限足够时，它总会返回相同的素因子列表、终点、约数和及最小间隔分子 987584540354195445。详见[证明说明](docs/priority-queue.md)。

[Paper.lean](lean/Paper.lean) 按论文顺序列出首批 83 条声明的陈述和公理依赖。下表列出各部分的源文件。

| 论文内容 | Lean 证明 |
| --- | --- |
| 定理 1.1 和 Lagarias 判据 | [论文顺序的证明](lean/Paper.lean)、[原等价性证明](lean/Equivalence.lean)、[背景结论](lean/Background.lean)、[小整数检验](lean/LagariasFinite.lean) |
| 引理 2.1、2.2、3.1、推论 4.2 和引理 5.1 | [支撑线、上界转移和导数估计](lean/PaperLemmas.lean)、[计算细节](lean/Details.lean) |
| 式（3.1）和（3.2） | [Robin 上界与振荡估计](lean/RobinProof.lean)、[初始区间](lean/Startup.lean)、[有限 CA 数的上界](lean/RobinRows.lean) |
| 素数幂分层和引理 4.1 | [分层公式及并列规则](lean/Layers.lean)、[大素数幂估计](lean/A279609.lean) |
| 图 1 的支撑线 | [在所有不小于 2 的整数中，只有 12 和 60 是接触点](lean/FigureSupport.lean#L25) |
| 命题 6.2 | [堆不变量](lean/QueueInvariant.lean)、[区间界及选择的正确性](lean/QueueRates.lean)、[分块核验](lean/QueueOrder.lean)、[执行结果](lean/QueueCorrect.lean) |
| 式（6.1）至（6.3） | [终点与前六项](lean/Numbers.lean)、[截断参数](lean/Cutoff.lean)、[各参数下的极大元](lean/SupportPath.lean) |
| 级数余项、区间运算和数值表 | [余项](lean/Intervals.lean)、[定向舍入](lean/Rounding.lean)、[素数个数](lean/PrimeCount.lean)、[整数表](lean/NumericalTable.lean) |
| 推论 1.2、推论 3.3 和定理 7.1 | [下标与次序](lean/Indexed.lean)、[前 22 项](lean/OEISAudit.lean)、[加强版的反例与等价判据](lean/Scaled.lean) |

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

[独立题面](lean/Challenge.lean) 只导入 Mathlib，每项声明留一处待证位置供 Comparator 核对。[证明入口](lean/Solution.lean) 导入论文和数值计算的 Lean 证明，不导入题面。加强版的反例超出了原平台题面的范围。

[Palomar v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-14-000023&version=1) 登记了[提交 `0d578ed`](https://github.com/yxchen-leo/A279609-RH/tree/0d578ed0f8abbd0e4b092d33cd9597bcd878ac56/lean) 中的 `A279609Registry.criteria`。这一条声明包含定理 1.1（原定理 1）的全部三个等价式。GitHub v1.0.2 沿用了相同的 Lean 证明源码、对照目标和固定依赖。自 v1.1.0 起，13 项对照目标包括加强版的反例。Palomar v1 的记录仍只对应原声明。详见[迁移说明](lean/PORTING.md)。

[Palomar v2](https://palomar-registry.org/entry?id=PALOMAR-2026-12-14-000023&version=2) 登记了提交 [`1470cb02`](https://github.com/yxchen-leo/A279609-RH/tree/1470cb02f60207e90b4cd53a7900bd949346e756/lean) 的全部 [13 项对照目标](lean/comparator.json)，包括 RH 等价式、缩放加强式的反例和首次下降位置。队列正确性及图中两个精确接触点的证明也在该提交中，属于配套证明，未单列为登记目标。第 8 节说明了为什么这 13 项都不依赖[历史表格的逐行核对](lean/HistoricalRows.lean)。论文、历史数据和外部复算程序留在完整仓库，分别遵循[各自的许可与署名说明](NOTICE.md)。

## 如何核验

在仓库根目录运行以下命令。快速核验使用 Python 3.10 或更高版本的标准库。在 Git 工作区内，脚本通过 Git 列出受版本控制的 Lean 文件。下载源码压缩包后解压运行则无需 Git。

```sh
python -I scripts/verify_all.py --quick
```

v1.1.1 之后的版本还会检查全仓库 Lean 文件的模块头和行数，包括 `scripts/` 中的独立脚本。新增脚本时，可用 `python -I scripts/test_sources.py` 运行回归测试。

快速核验会读取已保存的 Lean 记录，无需调用 Lean 编译器。它会比对文件哈希、论文与 Lean 对照表及已保存的核验记录，并重新计算 6,663 步整数比较、前 25 项的取整值、22 行历史数表和图 1。[另一种复算](computations/order.py) 以 $2^{192}$ 为尺度，直接排序所有合格的素数幂层，再逐步扫描其余候选项，无需调用堆。脚本还会在临时目录中重新生成后续 857 步的证明数据，使有限计算与另一条证明所用的解析估计衔接。

完整核验需要 [Elan](https://github.com/leanprover/elan) 和 pdfLaTeX 或 Tectonic。下列命令还会使用 Poppler 测量页边距。若未安装 Poppler，可以去掉 `--measure`。

```sh
python -I scripts/verify_all.py --measure
```

如只核查 Lean，可运行 `python -I scripts/verify_all.py --lean-only`。该命令先让 Lean 解析文件头，然后用 Lake 构建工程，再用 Lean 内核重放证明所需的 205 个本地模块，检查 176 条声明的公理依赖，逐项核对 13 条题面，用临时模块的 7 条证明对照 25 项数据，再运行 Lean 和 Python 两个队列并逐项比对。具体步骤见 [Lean 工程说明](lean/README.md) 和[完整复现指南](docs/reproducibility.md)。

如果 Windows 在核对数据时提示无法写入 `ComparePositions.olean`，可按[临时目录说明](docs/reproducibility.md)指定可写目录。主工程已经构建完成时，可以单独重跑 `python -I scripts/check_positions.py`。

[核验记录](lean/Verification.txt) 列出了 176 条声明的公理依赖。[定理对照表](docs/theorem-map.md) 将论文的 14 个编号结论和 17 个编号公式逐一对应到 Lean 源码。两份主定理证明都只依赖 `propext`、`Classical.choice` 和 `Quot.sound`。

Lean 分 14 块核算前三个乘积之后的数值表，两项最小裕量均出现在最后一步。引理 6.1 另有一组用于证明严格增长的整数数据。Lean 内核验证了配对堆及其枚举算法。Python 的二叉堆实现、历史文件的来源、图中坐标和 SHA-256 摘要通过复现脚本另行核对。

## 论文与许可

论文修订于 2026 年 12 月 24 日。[LaTeX 主文件](paper/main.tex) 按章节载入正文、矢量图和参考文献。[编译与打包说明](paper/README.md) 介绍了如何从同一份源码生成 PDF 和投稿包。

本版论文正文、TeX 源文件和 PDF 的版权归 Chen Yanxi（陈彦熹）所有，保留所有权利。旧版已授予的 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 权利继续有效。Lean 形式化证明、计算程序、核验与构建脚本及工作流采用 [Apache-2.0](LICENSE) 许可。第三方材料保留各自的许可与署名，详见 [NOTICE](NOTICE.md)。

OpenAI Codex（本次修订使用 `gpt-6.3-astra`）参与了证明开发、代码生成和测试，并撰写了大部分英文稿。陈彦熹已核查并理解论文的部分内容，其余部分尚未经过人工数学核查。详见[第 8 节](paper/sections/08-formalization.tex)和[新旧编号对照表](docs/theorem-map.md)。
