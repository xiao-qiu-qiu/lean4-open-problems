<div align="center">

<img src="assets/banner_zh.svg" alt="Lean 4 公开数学问题" width="100%" />

<br />

[![Lean 4.36.0](https://img.shields.io/badge/Lean-4.36.0-3B82F6?style=for-the-badge)](https://github.com/leanprover/lean4/releases/tag/v4.36.0)
[![Repositories](https://img.shields.io/badge/无条件形式化仓库-57-10B981?style=for-the-badge)](#完整目录全部-57-个无条件形式化仓库)
[![Axioms](https://img.shields.io/badge/公理-propext_%7C_Classical.choice_%7C_Quot.sound-6366F1?style=for-the-badge)](#30-秒零依赖离线内核复验)
[![Zero Sorry](https://img.shields.io/badge/Sorry-0-059669?style=for-the-badge)](#30-秒零依赖离线内核复验)
[![License](https://img.shields.io/badge/License-Apache--2.0-64748B?style=for-the-badge)](LICENSE)

<p>
  <b>57 个经 Lean 4.36.0 机器内核无条件核验的独立数学仓库总索引</b>：涵盖解析数论、加性组合、极值与概率组合、几何刚性、球码、遍历论与调和分析领域的公开问题解答、显式反例与精确阈值。
</p>

<p>
  <a href="README.md"><b>English Portal (README.md)</b></a> ·
  <a href="#精选代表成果top-10"><b>Top 10 代表成果</b></a> ·
  <a href="#30-秒零依赖离线内核复验"><b>30 秒离线复验</b></a> ·
  <a href="#完整目录全部-57-个无条件形式化仓库"><b>全部 57 仓目录</b></a> ·
  <a href="#ai-贡献与学术规范声明"><b>AI 贡献声明</b></a>
</p>

</div>

---

## 精选代表成果（Top 10）

下表所有成果均在 **Lean 4.36.0** 中无条件通过编译：**零 `sorry`、零自定义公理**，且每个仓库的 GitHub Release 均提供**无二进制、跨平台的离线 `.jsonl` 内核包**，已通过空环境 `leanchecker --from-export` 独立复验。

| # | 仓库与 Release | 对应顶刊 / 公开问题 | 类型 | 核心形式化成果 |
|---:|---|---|---|---|
| 1 | **[jacobsthal-superlogarithmic-lean](https://github.com/xiao-qiu-qiu/jacobsthal-superlogarithmic-lean)** ([v2.0.0](https://github.com/xiao-qiu-qiu/jacobsthal-superlogarithmic-lean/releases/tag/v2.0.0)) | Jacobsthal 函数 $h(k)$（严格超越 OpenAI 原稿 Thm 1.1） | **突破 / 有效化** | 无条件证得超对数节省 $h(k) \ll k^2 \exp(-c(\log\log k)^2)$；`v2.0.0` 彻底去除非有效 Siegel 定理并给出显式指数 |
| 2 | **[root-sieve-lean](https://github.com/xiao-qiu-qiu/root-sieve-lean)** ([v1.0.0](https://github.com/xiao-qiu-qiu/root-sieve-lean/releases/tag/v1.0.0)) | 一般不可约多项式根筛（含 $n^2+1$）与固定数域范数 | **超对数突破** | 488 份输入全链打通（含数域素理想定理与 Perron 移线）：任意不可约多项式根筛及数域范数覆盖均具超对数节省 $Ck^2\exp(-c(\log\log k)^2)$ |
| 3 | **[chan-squarefull-variance-lean](https://github.com/xiao-qiu-qiu/chan-squarefull-variance-lean)** ([v1.0.0](https://github.com/xiao-qiu-qiu/chan-squarefull-variance-lean/releases/tag/v1.0.0)) | T. H. Chan, *Illinois J. Math.* (2023), Conj. 1（配 [临界曲线](https://github.com/xiao-qiu-qiu/squarefull-transition-lean) 与 [三满方差](https://github.com/xiao-qiu-qiu/cubefull-variance-lean) 三部曲） | **猜想闭合 / 三部曲** | 无条件证明完整范围 $X^\varepsilon \le H \le X^{1/4-\varepsilon}$ 的平方满数短区间方差（此前完整范围需 RH/LH）；配套机检临界驻相曲线（$O(P^{-1/40})$）与三满数 $H\le T^{7/16-\varepsilon}$ 方差及临界漂移 |
| 4 | **[large-dim-sieve-lean](https://github.com/xiao-qiu-qiu/large-dim-sieve-lean)** ([v1.0.0](https://github.com/xiao-qiu-qiu/large-dim-sieve-lean/releases/tag/v1.0.0)) | 标准单侧上维数与无权余项 $R_1$ 下的大维下界筛 | **筛法主定理** | 77 模块无条件将大维下界筛限推至 $2\kappa + O(1/\kappa)$，推出大维 $k$-禁类覆盖界 $O_k(N^{2k+(C+1)/k})$ |
| 5 | **[dimension-two-sieve-lean](https://github.com/xiao-qiu-qiu/dimension-two-sieve-lean)** ([v1.0.0](https://github.com/xiao-qiu-qiu/dimension-two-sieve-lean/releases/tag/v1.0.0)) | 维数二下界筛（配 [三维](https://github.com/xiao-qiu-qiu/dimension-three-sieve-lean) / [四维](https://github.com/xiao-qiu-qiu/dimension-four-sieve-lean) 纪录三连） | **纪录刷新** | 二维筛限严格 $< 4.210$（改进 DHR $4.266$ 与 Martin $4.27$）；配套三/四维分别刷新至 $< 6.390$、$< 8.391$ 并含域一致数域理想界 |
| 6 | **[signed-ising-tree-lean](https://github.com/xiao-qiu-qiu/signed-ising-tree-lean)** ([v1.0.0](https://github.com/xiao-qiu-qiu/signed-ising-tree-lean/releases/tag/v1.0.0)) | 有限图普覆树上带号 Ising 态的临界 IID 因子 | **完全刻画** | 219 模块 / 2,391 条定理：在非回溯谱半径 $\lambda_2 \le 1$ 临界点完全刻画弱逼近、逐输入等变 FIID 与确定性边成环障碍 |
| 7 | **[poisson-sharp-mppc-lean](https://github.com/xiao-qiu-qiu/poisson-sharp-mppc-lean)** ([v1.0.0](https://github.com/xiao-qiu-qiu/poisson-sharp-mppc-lean/releases/tag/v1.0.0)) | 度量 Poisson 配对相关（配 [高维相变](https://github.com/xiao-qiu-qiu/poisson-pair-correlations-lean) 与 [BCGW Q1.7 反例](https://github.com/xiao-qiu-qiu/poisson-counter-mppc-lean)） | **锐阈值 / 三部曲** | 标量 MPPC 锐对数幂充分条件（$E_N \ll N^3 \exp(-12\sqrt{\ell\log\ell})/L$，推出全部 $C>1$）；配套否定 BCGW 基本问题 1.7 并给出高维 $A=2$ 相变 |
| 8 | **[moving-targets-ds-lean](https://github.com/xiao-qiu-qiu/moving-targets-ds-lean)** ([v1.0.0](https://github.com/xiao-qiu-qiu/moving-targets-ds-lean/releases/tag/v1.0.0)) | Hauke–Ramírez 猜想 1 与 Allen–Ramírez 猜想 2（配 [对偶版](https://github.com/xiao-qiu-qiu/dual-moving-targets-lean)） | **猜想闭合** | 102 模块以初等闭路迹替代 KMY 输入，无条件证明高维移动靶 Duffin–Schaeffer 计数与零满律，闭合两项猜想的 $(1,2)$、$(2,1)$ 情形 |
| 9 | **[prime-gap-chains-lean](https://github.com/xiao-qiu-qiu/prime-gap-chains-lean)** ([v1.0.0](https://github.com/xiao-qiu-qiu/prime-gap-chains-lean/releases/tag/v1.0.0)) | 连续大素数间隙链（配 [彩色同余版](https://github.com/xiao-qiu-qiu/coloured-prime-gap-chains-lean)） | **锐化突破** | 147 模块（含经典 BV 与定量线性筛全链复编）：将门槛从 $\kappa=4$ 锐化至 $3.999$，单/双间隙压至 4 / 26 节点并具正下密度 |
| 10 | **[exceptional-slope-lean](https://github.com/xiao-qiu-qiu/exceptional-slope-lean)** ([v1.0.0](https://github.com/xiao-qiu-qiu/exceptional-slope-lean/releases/tag/v1.0.0)) | Jiang–Polyanskii, *Forum Math. Sigma* 13 (2025), Prob. 5.4 | **完全闭合** | 57 模块 / 1,431 条定理（含 ADE 根系与 Weyl 轨道全证）：一次性闭合遗留的**全部 27 个情形**并推广至任意 $p\ge 3$，$k_p(2)=p^2/(p-1)^2$ |

---

## 30 秒零依赖离线内核复验

复验本集合中的任意一条定理，**完全不需要下载或编译 10+ GB 的 Mathlib**。每个子仓库的 GitHub Release 均附带无二进制、跨平台的 `*-4.36.0-kernel.zip`：

1. 安装官方 **Lean 4.36.0**（`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`）与 Python 3.10+；
2. 从对应仓库 Release 页面下载并解压 `*-4.36.0-kernel.zip`；
3. 在解压根目录执行：

```bash
python -I -B verify/replay.py --bin /path/to/lean-4.36.0/bin
```

脚本会自动校验 `.jsonl` 的 SHA-256、核对顶层定理与公理清单，并在**空工作目录且清空 `LEAN_PATH`** 的环境下调用 `leanchecker --from-export` 重放全部依赖闭包，确认：
- 传递公理严格为 `{propext, Classical.choice, Quot.sound}` 的子集；
- 源码零 `sorry` / `admit` / 自定义 `axiom` / `native_decide` / `unsafe`；
- 输出 `Lean default kernel accepts the solution` 与 `leanchecker exit 0`。

---

## 完整目录（全部 57 个无条件形式化仓库）

> *五张表中的 57 个仓库均含基于 Lean 4.36.0 和锁定版 Mathlib（`fc4f59e5`）的无条件证明。`artin-sparse-pools-lean` 的短窗推论 `Artin.short_window` 还引用 `lsernau/grh-lean` 和 Goldbach 的 `GrhProgressionError`，并导出显式归约 `Artin.short_window_of_ap`。*

<details open>
<summary><b>1. 解析数论、筛法与素数间隙（17 仓）</b></summary>

| 仓库 | 内容简介 |
|---|---|
| [jacobsthal-superlogarithmic-lean](https://github.com/xiao-qiu-qiu/jacobsthal-superlogarithmic-lean) | Jacobsthal 函数超对数节省上界；`v2.0.0` 彻底去除非有效 Siegel 定理 |
| [prime-gap-chains-lean](https://github.com/xiao-qiu-qiu/prime-gap-chains-lean) | 连续大素数间隙链与锐差分盒（单间隙 4 节点 / 双间隙 26 节点 / 一般 $7.998k^2$） |
| [coloured-prime-gap-chains-lean](https://github.com/xiao-qiu-qiu/coloured-prime-gap-chains-lean) | 彩色连续大素数间隙链与指数级高频同余词 |
| [root-sieve-lean](https://github.com/xiao-qiu-qiu/root-sieve-lean) | 多项式根筛（含 $n^2+1$ 及一般不可约多项式）与固定数域范数的超对数间隙上界 |
| [artin-sparse-pools-lean](https://github.com/xiao-qiu-qiu/artin-sparse-pools-lean) | 任意多项式规模稀素池的平均 Artin 本原根定理（`v2.0.0` 含短窗推论） |
| [dimension-two-sieve-lean](https://github.com/xiao-qiu-qiu/dimension-two-sieve-lean) | 二维下界筛限严格低于 $4.210$（改进 DHR $4.266$ 与 Martin $4.27$） |
| [dimension-three-sieve-lean](https://github.com/xiao-qiu-qiu/dimension-three-sieve-lean) | 三维下界筛限严格低于 $6.390$ 及域一致三次数域理想间隙界 |
| [dimension-four-sieve-lean](https://github.com/xiao-qiu-qiu/dimension-four-sieve-lean) | 四维下界筛限严格低于 $8.391$ 及域一致四次数域理想间隙界 |
| [large-dim-sieve-lean](https://github.com/xiao-qiu-qiu/large-dim-sieve-lean) | 大维单侧无权余项下界筛推至 $2\kappa + O(1/\kappa)$ |
| [ostmann-windows-lean](https://github.com/xiao-qiu-qiu/ostmann-windows-lean) | 有限窗 Ostmann 素数加性不可分解性的定量对称差下界 |
| [erdos-460-greedy-lean](https://github.com/xiao-qiu-qiu/erdos-460-greedy-lean) | Erdős 第 460 题。两版第（二）问均否定。共同上下振、前缀损失的锐界和全区间同时无界的损失。 [v1.0.0](https://github.com/xiao-qiu-qiu/erdos-460-greedy-lean/releases/tag/v1.0.0) |
| [erdos-950-prime-peaks-lean](https://github.com/xiao-qiu-qiu/erdos-950-prime-peaks-lean) | Erdős 第 950 题。正比例同时高峰、上极限至少为 2、从连续读数恢复二次长度的素数构型。 [v1.0.0](https://github.com/xiao-qiu-qiu/erdos-950-prime-peaks-lean/releases/tag/v1.0.0) |
| [erdos-367-powerful-parts-lean](https://github.com/xiao-qiu-qiu/erdos-367-powerful-parts-lean) | Erdős 第 367 题。二次界恰到长度二、对数增益和全部偶数满度的端点加强。 [v1.0.0](https://github.com/xiao-qiu-qiu/erdos-367-powerful-parts-lean/releases/tag/v1.0.0) |
| [reduced-residues-poisson-lean](https://github.com/xiao-qiu-qiu/reduced-residues-poisson-lean) | 任意区间长度和模数的 Poisson 总变差锐阶、收敛充要条件与方差比例判据。 [v1.0.0](https://github.com/xiao-qiu-qiu/reduced-residues-poisson-lean/releases/tag/v1.0.0) |
| [chan-squarefull-variance-lean](https://github.com/xiao-qiu-qiu/chan-squarefull-variance-lean) | 无条件证明 Chan 平方满数短区间方差猜想 1，覆盖完整实数窗长范围。 [v1.0.0](https://github.com/xiao-qiu-qiu/chan-squarefull-variance-lean/releases/tag/v1.0.0) |
| [squarefull-transition-lean](https://github.com/xiao-qiu-qiu/squarefull-transition-lean) | 平方满数二项居中的临界方差曲线，允许变窗与有界变差权，给出显式频率级数。 [v1.0.0](https://github.com/xiao-qiu-qiu/squarefull-transition-lean/releases/tag/v1.0.0) |
| [cubefull-variance-lean](https://github.com/xiao-qiu-qiu/cubefull-variance-lean) | 连续立方根取样，固定实 BV 权，$T,H\to\infty$。固定 $\varepsilon>0$，在 $H\le T^{7/16-\varepsilon}$ 下给出二项居中的均值与二阶矩极限，在 $H/T^{2/5}\to v\in[0,\infty)$ 时给出单项居中的均方漂移。 [v1.0.0](https://github.com/xiao-qiu-qiu/cubefull-variance-lean/releases/tag/v1.0.0) |

</details>

<details>
<summary><b>2. 加性组合、遍历论与调和分析（11 仓）</b></summary>

| 仓库 | 内容简介 |
|---|---|
| [locality-gap-lean](https://github.com/xiao-qiu-qiu/locality-gap-lean) | 穿孔格反例否定 van Hintum–Keevash (*Adv. Math.* 2026) 猜想 12.4 |
| [bohr-null-gap-lean](https://github.com/xiao-qiu-qiu/bohr-null-gap-lean) | 距任意 Fourier–Stieltjes 均值恰为最大值 2 的 Hartman 均匀均值（否定 Griesmer *FMS* 2026 Q10.5） |
| [atomless-fibonacci-lean](https://github.com/xiao-qiu-qiu/atomless-fibonacci-lean) | 无原子奇异连续 Fibonacci 正特化与零维谱（回答 Petrov–Scott *FMS* 2026 Prob. 10.5） |
| [bernoulli-concentration-lean](https://github.com/xiao-qiu-qiu/bernoulli-concentration-lean) | 闭合 Beker (*BLMS* 2024) 问题 3.2：Bernoulli 随机子集不同连续和 $\ge c_p n^2$ whp |
| [unrestricted-asymmetric-lean](https://github.com/xiao-qiu-qiu/unrestricted-asymmetric-lean) | 否定 Kousek (*FMS* 2026) 问题 7.8 与 7.9 的全部四项断言 |
| [condition-p-ergodic-lean](https://github.com/xiao-qiu-qiu/condition-p-ergodic-lean) | 肯答 Donoso–Maass–Saavedra-Araya (*BLMS* 2025) 条件 (P) 下普适遍历序列 Q1–2 |
| [shrinking-targets-ergodic-lean](https://github.com/xiao-qiu-qiu/shrinking-targets-ergodic-lean) | 回答 Saavedra-Araya (*IMRN* 2026) 收缩靶遍历平均问题 3 |
| [interval-schur-lean](https://github.com/xiao-qiu-qiu/interval-schur-lean) | 证明区间 Schur 数 $I(4)=41 < 45=S(4)$，否定 *Combinatorica* 2025 猜想 6.4 |
| [sumset-thresholds-lean](https://github.com/xiao-qiu-qiu/sumset-thresholds-lean) | 6 元素反例族否定 Granville–Shakan–Walker (*Combinatorica* 2023 §2) 阈值比较不等式 |
| [restricted-sumsets-three-lean](https://github.com/xiao-qiu-qiu/restricted-sumsets-three-lean) | 匹配删边受限和集：全 $k\ge 2$ 有限格盒极限、$32/55$ 上界、临界线分类与 $9/16$ 构造 |
| [convex-doubling-lean](https://github.com/xiao-qiu-qiu/convex-doubling-lean) | 闭合 *Combinatorica* 2026 凸集小倍增 $\Theta(\sqrt{n})$ 阈值与 $1\le K<2$ 精确公式 |

</details>

<details>
<summary><b>3. 极值、结构与概率组合（12 仓）</b></summary>

| 仓库 | 内容简介 |
|---|---|
| [rothschild-balance-lean](https://github.com/xiao-qiu-qiu/rothschild-balance-lean) | 任意固定 $k\ge 3$ 的两色 Erdős–Rothschild 整数优化与稳定性接口（Pikhurko–Staden *FMS* 2024 Conj. 1.14） |
| [ramsey-turan-phase-lean](https://github.com/xiao-qiu-qiu/ramsey-turan-phase-lean) | 广义 Ramsey–Turán 周期阈值精确极限常数 $c_\star \in (2.73623, 2.73624)$（*FMS* 2025 §5） |
| [cyclic-factor-minimizer-lean](https://github.com/xiao-qiu-qiu/cyclic-factor-minimizer-lean) | 否定 Draganić–Keevash–Müyesser (*IMRN* 2025) 四边形因子极小猜想 + 精确极小者 |
| [cycle-cover-cut-lean](https://github.com/xiao-qiu-qiu/cycle-cover-cut-lean) | 12 顶点强连通有向图否定 Lo–Patel–Yıldız (*FMS* 2025) 猜想 9.2 + 精确割阈值 |
| [matroid-connection-lean](https://github.com/xiao-qiu-qiu/matroid-connection-lean) | 随机拟阵线性阶垂直连通击中时间与 $O_P(1)$ 紧窗口（Gao–Mausberg–Nelson *JCTB* 2026） |
| [norm-graph-concentration-lean](https://github.com/xiao-qiu-qiu/norm-graph-concentration-lean) | 二阶矩浓度闭合投影范数图 Conjecture 2（*FMS* 2026） |
| [dense-independent-trees-lean](https://github.com/xiao-qiu-qiu/dense-independent-trees-lean) | 稠密随机正则图深度 3 独立生成树阈值常数 2 与 $d=n-3$ 四圈精确分类及 $e^{-1/8}$ 极限（*RSA* 2026 Conj. 5.2） |
| [simultaneous-sidorenko-lean](https://github.com/xiao-qiu-qiu/simultaneous-sidorenko-lean) | 无限平面二部图族在单个正则步图核中同时精确指定任意有限子族同态密度 |
| [two-component-flows-lean](https://github.com/xiao-qiu-qiu/two-component-flows-lean) | 最小 4 顶点 2 弧反例否定两弱连通分量次模流整性与 TDI 推广（*Combinatorica* 2024 §6） |
| [monotone-triple-lean](https://github.com/xiao-qiu-qiu/monotone-triple-lean) | 有序三角形二次下界 $g(n,3)\ge n^2/2-O(n^{3/2})$ 否定线性增长（*Combinatorica* 2024） |
| [local-irregular-extremal-lean](https://github.com/xiao-qiu-qiu/local-irregular-extremal-lean) | 局部不规则图在非三角阶条带与线性楔区内的精确边数极值与等号图分类（*JCTB* 2026） |
| [ordered-matrix-removal-lean](https://github.com/xiao-qiu-qiu/ordered-matrix-removal-lean) | 有序二值矩阵定量导出去除引理（一般双指数、单例外列单指数） |

</details>

<details>
<summary><b>4. 几何、刚性、球码与离散分析（8 仓）</b></summary>

| 仓库 | 内容简介 |
|---|---|
| [exceptional-slope-lean](https://github.com/xiao-qiu-qiu/exceptional-slope-lean) | 谱参数 $\lambda=2$ 精确双距斜率，闭合 Jiang–Polyanskii (*FMS* 2025) Problem 5.4 全部 27 遗留情形 |
| [volume-rigidity-flex-lean](https://github.com/xiao-qiu-qiu/volume-rigidity-flex-lean) | 顶点度量柔性双反例：否定 CJT (*Combinatorica* 2026) Conj. 22 与 LNPR (*FMS* 2025) Hall 猜想 4.1–4.2 |
| [bipyramid-resonance-lean](https://github.com/xiao-qiu-qiu/bipyramid-resonance-lean) | 任意 $d\ge 4$ 凸单纯双锥共振反例否定 CJT (*Combinatorica* 2026 §5.2) 无穷小刚性推广 |
| [open-angle-gap-lean](https://github.com/xiao-qiu-qiu/open-angle-gap-lean) | 可数非闭角集线性缺口否定单锐角球码模组性猜想 2.6（*Combinatorica* 2025） |
| [diamond-norm-lean](https://github.com/xiao-qiu-qiu/diamond-norm-lean) | 闭合 Ivan–Leader–Walters (*FMS* 2026) 问题 5 二染色情形（最小范数 2、维数 3、边长 5） |
| [coded-boolean-fourier-lean](https://github.com/xiao-qiu-qiu/coded-boolean-fourier-lean) | 构造奇且全坐标循环不变的布尔函数突破一次 Fourier 系数和的平方根次数界 |
| [small-square-directions-lean](https://github.com/xiao-qiu-qiu/small-square-directions-lean) | 素域 4 点与 5 点平方网格的最少方向数精确值（14 / 16 / 24） |
| [signed-ising-tree-lean](https://github.com/xiao-qiu-qiu/signed-ising-tree-lean) | 正则树上周期带号 Ising 模型的临界 IID 因子判据与确定性边成环障碍 |

</details>

<details>
<summary><b>5. 丢番图问题、配对相关与数域格（9 仓）</b></summary>

| 仓库 | 内容简介 |
|---|---|
| [moving-targets-ds-lean](https://github.com/xiao-qiu-qiu/moving-targets-ds-lean) | 高维移动靶 Duffin–Schaeffer 定理（Hauke–Ramírez 猜想 1 与 Allen–Ramírez 猜想 2 的 $(1,2)$ 情形） |
| [dual-moving-targets-lean](https://github.com/xiao-qiu-qiu/dual-moving-targets-lean) | 对偶二维移动靶计数律，补全 Allen–Ramírez 猜想 2 的 $(2,1)$ 情形 |
| [polynomial-moving-targets-lean](https://github.com/xiao-qiu-qiu/polynomial-moving-targets-lean) | 一维单调移动靶多项式族全测度 Khintchine 定理（含任意有限族代数无理首系数） |
| [poisson-counter-mppc-lean](https://github.com/xiao-qiu-qiu/poisson-counter-mppc-lean) | 否定 Bloom–Chow–Gafni–Walker 基本问题 1.7 的充分性方向 |
| [poisson-sharp-mppc-lean](https://github.com/xiao-qiu-qiu/poisson-sharp-mppc-lean) | 一维度量 Poisson 配对相关的锐 $C>1$ 对数幂阈值 |
| [poisson-pair-correlations-lean](https://github.com/xiao-qiu-qiu/poisson-pair-correlations-lean) | 高维度量 Poisson 配对相关（$C>1$ 充分、$C=1$ 反例、近对角 $A=2$ 精确相变） |
| [number-field-moats-lean](https://github.com/xiao-qiu-qiu/number-field-moats-lean) | 任意数域全 Minkowski 格上的有界步长连通分量一致上界 |
| [square-progression-roles-lean](https://github.com/xiao-qiu-qiu/square-progression-roles-lean) | 同一平方数分居三条本原等差列的首、中、末项，三组公差的两两最大公因数均为 24，最优指数为 7/8。 [v1.0.0](https://github.com/xiao-qiu-qiu/square-progression-roles-lean/releases/tag/v1.0.0) |
| [ordered-square-gaps-lean](https://github.com/xiao-qiu-qiu/ordered-square-gaps-lean) | 同一首平方上的第三、第四小本原公差，首项与次项系数均最优。另给出第五、第八小公差的估计。 [v1.0.0](https://github.com/xiao-qiu-qiu/ordered-square-gaps-lean/releases/tag/v1.0.0) |

</details>

<details>
<summary><b>附：条件形式化仓库（1 仓）</b></summary>

| 仓库 | 内容简介 |
|---|---|
| [erdos-936-abc-lean4](https://github.com/xiao-qiu-qiu/erdos-936-abc-lean4) | 在经典 `abc` 猜想条件下形式化证明 Erdős #936（全部 4 部分）与 Brocard 有限性（#398） |

</details>

---

## 工程化核验门禁与方法论

本项目群拒绝发布未经核验的 AI 文本证明，所有仓库均须通过四道硬门禁：

1. **在先文献查重与方法熔断**：双席独立内审 + 纯标准库精确脚本复算 + 文献/预印本/代码库查重（数十项撞车或未闭合候选均主动熔断撤稿，不凑篇数）。
2. **原生语句 Lean 4.36.0 形式化**：通过 `Audit.lean` 检查顶层定理签名仅依赖标准 Lean/Mathlib 概念，杜绝自定义空壳定义偷换命题。
3. **静态反作弊与发布卫生扫描**：自动确认证明源码零 `sorry` / `admit` / 自定义 `axiom` / `native_decide` / `unsafe` / `extern` / `partial`，且发布内核包零平台二进制文件。
4. **空环境内核重放**：每个独立导出的 `.jsonl` 均在空目录且清空 `LEAN_PATH` 的环境下通过官方 `leanchecker --from-export`（退出码 `0`）。

---

## AI 贡献与学术规范声明

本仓库群由**人机协作**完成。下列分工涵盖历次研究工作，各题的具体贡献、上游结果和复验范围见对应仓库。

- **核心数学证明与 Lean 4 形式化**：**主要由 AI 系统完成**（`GPT-6.3-Astra`，经由 Dots 与 Codex），基于锁定版 Lean 4.36.0 与 Mathlib。
- **独立审计、验算包工程与文档维护**：由 **Gemini 4 Neon**（经由 Antigravity）协助完成反作弊审计、无二进制跨平台验算包封装、论文编译、中英双语文档与总索引整理。
- **人类维护者职责**：负责选题定向、工作流编排、独立机器复验（含多台独立机器复跑验证）及学术规范把关。
- **边界声明**：Lean 4 内核复验保证每一条形式化命题在标准三公理下的**绝对逻辑正确性**，但不替代外部同行评议，也不在未排查完所有同期工作前主张绝对文献优先权。欢迎通过 Issue 指出任何文献线索或讨论改进！
