# A279609 单调性与黎曼猜想

**Chen Yanxi** · [英文论文](paper/A279609.pdf) · [Lean 主定理](lean/Equivalence.lean) · [核验记录](lean/Verification.txt) · [English](README.md)

[OEIS A279609](https://oeis.org/A279609) 按从小到大的顺序取所有 colossally abundant numbers（下称 CA 数），计算调和数表达式与约数和的差，再向下取整。这里以英文论文的定义为准。整数 $n>1$ 是 CA 数，当且仅当存在 $\varepsilon>0$ 使得 $\sigma(n)/n^{1+\varepsilon}$ 在所有大于 1 的整数中取得最大值。若有并列，全部计入。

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

## 两个定量估计

**命题 5。** 如果黎曼猜想不成立，则存在 $`0<\beta<1/2`$，使得无穷多个 CA 数满足

$$
D(n)<-\frac{n\log\log n}{(\log n)^\beta}.
$$

Lean 证明在论文的命题中取 $`b=1`$。第 8 节解释了如何选择指数。[命题 5 的 Lean 证明](lean/Oscillation.lean)

**式（12）。** 设 $`m<n`$ 是相邻的两个 CA 数，且 $`\log m\ge 100`$、$`\log n\ge 65\,536`$。只需 Robin 不等式在这两个端点成立，就有

$$
D(n)-D(m)>\frac{e^\gamma(n-m)}{100\log n}.
$$

这里 $`\gamma`$ 是欧拉常数。证明先比较实数差值的增量，再取整得到单调性。[式（12）的 Lean 证明](lean/Growth.lean)

## 如何核验

在仓库根目录运行以下命令，需要 Python 3.10 或更高版本。

```sh
python -I verification/check.py
```

程序会复算论文中的 6,663 步整数比较，并在临时目录里重新生成延长证书。额外的 857 步让有限计算与解析定理的适用范围衔接起来。

定理 1、命题 5 和式（12）的公理审计都只列出 `propext`、`Classical.choice` 和 `Quot.sound`。完整构建和十个模块的内核重放命令见[英文说明](README.md#check-the-proof-in-lean)。

论文采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。投稿时尚未经过人工数学核查。论文写作和证明开发使用了 OpenAI Codex，来源及署名见 [NOTICE](NOTICE.md)。
