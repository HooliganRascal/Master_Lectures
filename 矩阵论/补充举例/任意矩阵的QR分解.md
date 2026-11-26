# 任意矩阵的 $\bm Q\bm R$ 分解
---
**QR 分解本来就不要求矩阵是方阵**。但你说的“这种”如果强调两点：

1. 左乘的复 Givens 旋转都满足 $\det U_{pq} = 1$，因此总乘积 $Q\in SU(m)$；
2. 化为上三角且“除最后一个外对角元为正实数”，

那么对非方阵要按 $m\times n$ 的形状重新解释“上三角”和“最后一个主元”。

---

## 1. 一般结论：非方阵当然可以 QR

对任意复矩阵 $A\in\mathbb C^{m\times n}$，都存在
$$
A = QR,
$$
其中
$$
Q\in\mathbb C^{m\times m}\text{ 是酉矩阵},\qquad
R\in\mathbb C^{m\times n}
$$
是广义上三角矩阵，即
$$
r_{ij} = 0\quad (i > j).
$$

具体形状是：

- 若 $m\ge n$：
  $$
  R = \begin{bmatrix}R_{11}\\0\end{bmatrix},
  \qquad R_{11}\in\mathbb C^{n\times n}\text{ 上三角}.
  $$

- 若 $m < n$：
  $$
  R = \begin{bmatrix}R_{11}&R_{12}\end{bmatrix},
  \qquad R_{11}\in\mathbb C^{m\times m}\text{ 上三角}.
  $$

复 Givens 旋转作用在行上，可以逐列把主对角线以下的元素消成 $0$，所以非方阵也完全可以用复 Givens 做 QR。

---

## 2. 若坚持 $\det U_{pq} = 1$，则 $Q\in SU(m)$，有相位限制

若所有复初等旋转都取 $\det U_{pq} = 1$，那么
$$
Q = U_{1}U_{2}\cdots U_{k}
$$
满足
$$
\det Q = 1,
$$
即 $Q\in SU(m)$，而不仅仅是一般酉矩阵 $U(m)$。

这时非方阵要分情况说。

---

### 情况 A：$m > n$，高矩阵，列满秩

若
$$
\operatorname{rank}A = n,
$$
则可以把 $A$ 化为
$$
A = QR,\qquad
R = \begin{bmatrix}R_{11}\\0\end{bmatrix},
$$
并且可取
$$
R_{11} = 
\begin{bmatrix}
r_{11}&&*\\
&\ddots&\\
0&&r_{nn}
\end{bmatrix},
\qquad r_{11},\dots,r_{nn} > 0.
$$
也就是说，**高矩阵列满秩时，不仅前 $n-1$ 个主元可正，最后一个主元也可以调成正实数**。

原因是：$m > n$ 时，$Q$ 的后 $m-n$ 列有额外自由度。它们不参与 $A = QR$ 的前 $n$ 列，因为 $R$ 的后 $m-n$ 行是零。利用这些额外列可以调整 $\det Q$，从而在保持 $R_{11}$ 对角为正的同时使 $\det Q = 1$。

所以：

$$
\boxed{
m > n,\ \operatorname{rank}A = n
\Rightarrow
\text{可用 }SU(m)\text{ 中的复 Givens 化为上梯形，且 }R_{11}\text{ 对角全正。}
}
$$

---

### 情况 B：$m = n$，方阵非奇异

这是你前面讨论的情形。若 $A\in\mathbb C^{n\times n}$ 且 $\det A\ne0$，则可化为
$$
A = QR,\qquad R\text{ 上三角},
$$
并且
$$
r_{11},\dots,r_{n-1,n-1} > 0,
$$
但
$$
r_{nn}
$$
的相位一般由 $\det A$ 决定：
$$
\det A = \det Q\det R = \det R
 = r_{11}\cdots r_{nn}.
$$
因为 $r_{11},\dots,r_{n-1,n-1}$ 是正实数，所以
$$
r_{nn} = \frac{\det A}{r_{11}\cdots r_{n-1,n-1}},
$$
其相位等于 $\arg(\det A)$。因此一般不能把 $r_{nn}$ 也取正实数，除非 $\det A > 0$。

所以方阵时原话“除最后一个外都是正实数”是准确的。

---

### 情况 C：$m < n$，宽矩阵，行满秩

若
$$
\operatorname{rank}A = m,
$$
则可化为
$$
A = QR,\qquad
R = \begin{bmatrix}R_{11}&R_{12}\end{bmatrix},
$$
其中 $R_{11}\in\mathbb C^{m\times m}$ 是上三角。这里“主对角元”是
$$
r_{11},\dots,r_{mm}.
$$
若坚持 $Q\in SU(m)$，则由于 $Q$ 是 $m\times m$ 方阵且
$$
A_{1} = Q R_{11},
$$
其中 $A_{1}$ 是 $A$ 的前 $m$ 列，所以
$$
\det A_{1} = \det Q\det R_{11} = \det R_{11}.
$$
因此可以取
$$
r_{11},\dots,r_{m-1,m-1} > 0,
$$
而
$$
r_{mm} = \frac{\det A_{1}}{r_{11}\cdots r_{m-1,m-1}},
$$
其相位由 $\det A_{1}$ 决定。一般不能把 $r_{mm}$ 也取正实数，除非 $\det A_{1} > 0$。

所以宽矩阵时更准确的说法是：

$$
\boxed{
m < n,\ \operatorname{rank}A = m
\Rightarrow
\text{可化上梯形，前 }m-1\text{ 个主元正，最后主元相位由 }\det(A\text{ 的前 }m\text{ 列})决定。}
$$

---

### 情况 D：秩亏

若某一步主元本来就是 $0$，则不可能把它变成正实数。此时只能说：

$$
\boxed{
\text{非零主元可以化为正实数，零主元仍为 }0。
}
$$

---

## 3. 如果允许复 Givens 的行列式不为 $1$

如果放宽限制，允许一般的复 Givens 旋转 $U_{pq}\in U(2)$，而不强制 $\det U_{pq} = 1$，那么上面的相位麻烦就消失了。对任意 $m\times n$ 复矩阵，都可以取 $Q\in U(m)$，使 $R$ 的非零主对角元为正实数或非负实数。

通常数值线性代数中的复 QR 分解就是允许 $Q\in U(m)$ 的，因此非方阵没有额外问题。

---

## 总结

$$
\boxed{
\text{非方阵当然可以做 QR 分解，复 Givens 也完全可以。}
}
$$

但若你坚持所有复初等旋转都满足 $\det U_{pq} = 1$，则：

- $m > n$ 且列满秩：可以化为上梯形，且 $R_{11}$ 对角可全为正实数；
- $m = n$ 且非奇异：前 $n-1$ 个主元正，最后一个相位由 $\det A$ 决定；
- $m < n$ 且行满秩：可化为上梯形，前 $m-1$ 个主元正，最后一个相位由 $\det(A\text{ 的前 }m\text{ 列})$ 决定；
- 秩亏时零主元无法变成正实数。

所以原句若说“任意矩阵”且要求“除最后一个外正实数”，更严谨的表述应限定为方阵非奇异，或者按上述非方阵形状分别说明。
