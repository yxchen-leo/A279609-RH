# A279609 单调性与黎曼猜想

**Chen Yanxi** · [英文论文](paper/A279609.pdf) · [Lean 主定理](lean/Equivalence.lean) · [核验记录](lean/Verification.txt) · [English](README.md) · [Hexagon](https://hexagonmath.org/2612.01228)

[论文和配套源文件](paper/) 只在 `main` 维护。这里的 TeX 正文和配图与提交给 [Hexagon](https://hexagonmath.org/2612.01228) 的文件一致。平台公开页展示的是最近获批的版本，正在审核的修订可能尚未显示。

任选一个分支即可独立核验论文的三个等价式和配套结论。两个分支分别使用各自的 Lean 工具链和编译缓存。

| 分支 | Lean 版本 | 按论文顺序核验 | 额外核验 |
| --- | --- | --- | --- |
| [main](https://github.com/yxchen-leo/A279609-RH/tree/main) | 4.35.0 | [Paper.lean](lean/Paper.lean) | [Palomar 对照检查](lean/PORTING.md) |
| [lean4.33.1](https://github.com/yxchen-leo/A279609-RH/tree/lean4.33.1) | 4.33.1 | [Paper.lean](https://github.com/yxchen-leo/A279609-RH/blob/lean4.33.1/lean/Paper.lean) | [Prove2.me 适配版](https://github.com/yxchen-leo/A279609-RH/tree/lean4.33.1/prove2me) |

[OEIS A279609](https://oeis.org/A279609) 按从小到大的顺序取所有 colossally abundant numbers（下称 CA 数），计算调和数表达式与约数和的差，再向下取整。前六项是 0、0、0、2、6、34。整数 $n\gt 1$ 是 CA 数，当且仅当存在 $\varepsilon\gt 0$ 使得 $\sigma(n)/n^{1+\varepsilon}$ 在所有大于 1 的整数中取得最大值。若有并列，全部计入。

用 $H_n$ 表示第 $n$ 个调和数，用 $\sigma(n)$ 表示 $n$ 的所有正约数之和。定义

$$
D(n)=H_n+e^{H_n}\log H_n-\sigma(n),\qquad F(n)=\lfloor D(n)\rfloor.
$$

**定理 1 证明以下四个命题等价。**

1. 黎曼猜想成立。
2. 函数 $F$ 在从小到大排列的 CA 数上单调不减。
3. 函数 $F$ 在同一序列上从某一项起单调不减。
4. 函数 $D$ 在全部 CA 数上有下界。

等价性本身没有确定黎曼猜想的真值。反方向的证明只需第 4 条。它先将 CA 数上的估计推广到所有充分大的整数，再利用黎曼猜想不成立时的振荡结论推出矛盾。

## 引理 10 和唯一的下降步

[引理 10](lean/Finite.lean) 证明从 2 到终点 $v$ 恰有 6,664 个 CA 数，之后的每个 CA 数都是 $v$ 的倍数。[枚举证明](lean/Enumeration.lean) 排除了相邻两项之间还有其他 CA 数的可能。6,663 次相邻比较中，取整前有 6,662 次严格增长。唯一的下降发生在 6 到 12 之间，两者取整都为 0。假设黎曼猜想成立，这也是整个序列唯一的下降步。

[完整证明入口](lean/Paper.lean) 按论文顺序列出定理陈述和公理依赖。下表列出各部分的源文件。

| 论文内容 | Lean 证明 |
| --- | --- |
| 定理 1 和 Lagarias 判据 | [论文顺序的证明](lean/Paper.lean)、[原等价性证明](lean/Equivalence.lean)、[背景结论](lean/Background.lean)、[小整数检验](lean/LagariasFinite.lean) |
| 引理 2 至 4、推论 7 和引理 8 | [支撑线、上界转移和导数估计](lean/PaperLemmas.lean)、[计算细节](lean/Details.lean) |
| 式（4）和（5） | [Robin 上界与振荡估计](lean/RobinProof.lean)、[初始区间](lean/Startup.lean)、[有限 CA 数的上界](lean/RobinRows.lean) |
| 素数幂分层和引理 6 | [分层公式及并列规则](lean/Layers.lean)、[大素数幂估计](lean/A279609.lean) |
| 式（13）至（15） | [终点与前六项](lean/Numbers.lean)、[截断参数](lean/Cutoff.lean)、[各参数下的极大元](lean/SupportPath.lean) |
| 级数余项、区间运算和数值表 | [余项](lean/Intervals.lean)、[定向舍入](lean/Rounding.lean)、[素数个数](lean/PrimeCount.lean)、[整数表](lean/NumericalTable.lean) |

## 两个定量估计

**命题 5** 说明，如果黎曼猜想不成立，则存在 $b\gt 0$ 和 $0 \lt \beta \lt 1/2$，使得无穷多个 CA 数满足

$$
D(n) \lt -b\frac{n\log\log n}{(\log n)^\beta}.
$$

[独立的振荡证明](lean/Oscillation.lean) 允许取 $b=1$。[论文第 3 节的证明](lean/Analytic.lean) 保留式（5）的指数，并取 $b=c/4$。第 8 节说明了两条证明之间的关系。

**式（12）** 设 $m \lt n$ 是相邻的两个 CA 数，且满足 $\log m\ge 100$ 和 $\log n\ge 65536$ 两个条件。只需 Robin 不等式在这两个端点成立，就有

$$
D(n)-D(m) \gt \frac{e^\gamma(n-m)}{100\log n}.
$$

这里 $\gamma$ 是欧拉常数。[Lean 证明](lean/Growth.lean) 先证明端点估计，再由适用于所有大于 5,040 的整数的 Robin 上界推出 `A279609Growth.equation12`。

## Palomar 形式化证明

本分支包含从 Robin1984 和 PrimeNumberTheoremAnd 移植的解析数论源码。其余依赖见 [Lake 清单](lean/lake-manifest.json)。核验论文不需要下载另一个分支，也无需登录任何证明平台。

[独立题面](lean/Challenge.lean) 只导入 Mathlib，列出定理 1 的三个等价条件。题面保留的唯一待证位置供 Comparator 对照使用。[证明入口](lean/Solution.lean) 导入论文的 Lean 证明，利用取整公式将数列的两种写法对应起来。证明不导入题面。

[Palomar 核验记录](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/48951771758) 涵盖定理 1 的三个等价式。核验范围和依赖见[迁移说明](lean/PORTING.md)。

## 如何核验

使用 [Elan](https://github.com/leanprover/elan) 安装对应的 Lean 工具链。在仓库根目录执行以下命令。`lake exe cache get` 用于下载 Mathlib 缓存，可以省略。

```sh
cd lean
lake exe cache get
lake build +Challenge:olean +Solution:olean
lake env lean Paper.lean
lake env lean Solution.lean
```

在仓库根目录运行以下命令。需要 Python 3.10 或更高版本。

```sh
python -I verification/check.py
```

程序会复算论文中的 6,663 步整数比较，并在临时目录里重新生成延长证书。额外的 857 步让有限计算与解析定理的适用范围衔接起来。

[核验记录](lean/Verification.txt) 列出了 10 个编号结论、式（1）至（17）及有关计算的 Lean 陈述和公理依赖。两份主定理证明都只依赖 `propext`、`Classical.choice` 和 `Quot.sound`。构建证明后还可重放全部 29 个论文模块，命令见 [Lean 复现说明](lean/README.txt)。

Lean 分 14 块核算前三个乘积之后的数值表，两项最小裕量均出现在最后一步。引理 10 的证明还使用了独立的严格增长证书。Python 程序、堆实现和 SHA-256 哈希由复现脚本另行核对，未对程序本身作形式化验证。

Lean 证明代码采用 [Apache-2.0](LICENSE) 许可。论文采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。投稿时尚未经过人工数学核查。论文写作和证明开发使用了 OpenAI Codex，来源及署名见 [NOTICE](NOTICE.md)。
