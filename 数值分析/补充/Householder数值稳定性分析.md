# Householder 变换化约向量数值稳定性分析

**不加负号在数学上完全可行，但数值上通常不行/不推荐**。你看到的  
$$
Hx=-\sigma e_{1},\quad \sigma=\operatorname{sign}(x_{1})\|x\|_{2}
$$
不是 Householder 反射的“唯一数学定义”，而是为了**避免相消误差**而选的那个稳定分支。

---

## 1. 两种符号其实都合法

Householder 反射可以把向量 $x$ 反射到 $\pm \|x\|e_{1}$ 两个方向之一：

$$
Hx = \pm \|x\| e_{1}
$$

数学上两者都是正交反射。所以如果你构造出 $Hx=+\sigma e_{1}$，只要 $H$ 仍是正交对称矩阵，QR 分解照样成立。问题不在“对不对”，而在“算得稳不稳”。

---

## 2. 为什么选 $Hx=-\sigma e_{1}$？

标准稳定构造是：

$$
\sigma=\operatorname{sign}(x_{1})\|x\|_{2},\qquad
u=x+\sigma e_{1}
$$

$$
\beta=\frac{2}{u^Tu},\qquad
H=I-\beta uu^T
$$

于是

$$
Hx=x-\beta u(u^Tx)
$$

而

$$
u^Tx=\|x\|^2+\sigma x_{1}
=\sigma^2+\sigma x_{1}
=\sigma(\sigma+x_{1})
$$

又

$$
u^Tu=\|x\|^2+2\sigma x_{1}+\sigma^2
=2\sigma(\sigma+x_{1})
$$

所以

$$
\beta u^Tx
=\frac{2}{u^Tu}u^Tx
=1
$$

因此

$$
Hx=x-u=x-(x+\sigma e_{1})
=-\sigma e_{1}
$$

关键点在于：

$$
u_{1}=x_{1}+\sigma
=x_{1}+\operatorname{sign}(x_{1})\|x\|
$$

因为 $\sigma$ 与 $x_{1}$ **同号**，所以 $x_{1}$ 和 $\sigma$ 是**同号相加**，不会发生严重相消。这样 $u$ 的第一个分量不会异常小，$\beta$ 也不会异常大，舍入误差不会被放大。

---

## 3. 如果不加负号，即想要 $Hx=+\sigma e_{1}$ 会怎样？

要得到 $Hx=+\sigma e_{1}$，对应的稳定构造会变成：

$$
u=x-\sigma e_{1}
$$

此时

$$
u_{1}=x_{1}-\operatorname{sign}(x_{1})\|x\|
$$

如果 $|x_{1}|\approx \|x\|$，那么

$$
x_{1}-\operatorname{sign}(x_{1})\|x\|\approx 0
$$

这就是典型的**灾难性相消**。后果是：

- $u$ 的范数变得很小；
- $\beta=2/(u^Tu)$ 变得很大；
- 计算 $H=I-\beta uu^T$ 或 $Hx$ 时，舍入误差被显著放大；
- 后续 QR 分解的数值精度变差。

所以不是“负号有魔法”，而是：  
**选 $u=x+\operatorname{sign}(x_{1})\|x\|e_{1}$ 可以保证第一分量同号相加，从而数值稳定；它自然导致 $Hx=-\operatorname{sign}(x_{1})\|x\|e_{1}$。**

---

## 4. 一句话总结

- **不加负号行不行？** 数学上行，等价于选另一个反射方向。
- **实际计算为什么不加？** 因为那会对应 $u=x-\sigma e_{1}$，当 $x_{1}$ 与 $\|x\|$ 接近时发生相消，导致 $\beta$ 爆炸、误差放大。
- **为什么 $\sigma$ 与 $x_{1}$ 同号？** 正是为了让 $u_{1}=x_{1}+\sigma$ 同号相加，避免相消。
- 因此标准算法选择：
  $$
  \boxed{Hx=-\sigma e_{1},\quad \sigma=\operatorname{sign}(x_{1})\|x\|}
  $$
  这是**数值稳定分支**，不是数学唯一分支。

如果你只是做理论推导，当然可以选 $Hx=+\sigma e_{1}$；但写数值代码时，应选避免相消的那个符号。
