# 列满秩矩阵的 $\bm Q\bm R$ 分解推导
---
设  
$$
A\in\mathbb R^{m\times n},\quad m\ge n,\quad \operatorname{rank}A=n
$$
即 $A$ 列满秩。记列向量
$$
A=[a_{1},\dots,a_{n}].
$$
经济型 QR 分解为
$$
A=QR,
$$
其中 $Q\in\mathbb R^{m\times n}$ 满足 $Q^TQ=I_{n}$，$R\in\mathbb R^{n\times n}$ 为上三角且可逆。完整型可写成
$$
A=Q_{\rm full}\begin{bmatrix}R\\0\end{bmatrix},
\qquad Q_{\rm full}\in\mathbb R^{m\times m},\ Q_{\rm full}^TQ_{\rm full}=I_{m}.
$$

下面分别用 Schmidt 正交化和 Givens 变换推导。

---

## 一、用 Schmidt 正交化推导 QR

对 $A$ 的列向量作 Gram–Schmidt 正交化。

### 1. 第一步

令
$$
v_{1}=a_{1},\qquad r_{11}=\|v_{1}\|_2,\qquad q_{1}=\frac{v_{1}}{r_{11}}.
$$
由于 $A$ 列满秩，$a_{1}\ne0$，所以 $r_{11}>0$。

于是
$$
a_{1}=r_{11}q_{1}.
$$

### 2. 第 $k$ 步

假设已经得到标准正交向量 $q_{1},\dots,q_{k-1}$。令
$$
r_{ik}=q_{i}^T a_{k},\qquad i=1,\dots,k-1,
$$
并从 $a_{k}$ 中减去它在 $q_{1},\dots,q_{k-1}$ 上的投影：
$$
v_{k}=a_{k}-\sum_{i=1}^{k-1}r_{ik}q_{i}.
$$
再令
$$
r_{kk}=\|v_{k}\|_2,\qquad q_{k}=\frac{v_{k}}{r_{kk}}.
$$
因为 $a_{1},\dots,a_{k}$ 线性无关，所以 $v_{k}\ne0$，从而 $r_{kk}>0$。

由构造可知
$$
q_{i}^Tq_{k}=0\quad(i < k),\qquad \|q_{k}\|_2=1.
$$
并且
$$
a_{k}=\sum_{i=1}^{k-1}r_{ik}q_{i}+v_{k}
=\sum_{i=1}^{k}r_{ik}q_{i}.
$$

### 3. 写成矩阵形式

令
$$
Q=[q_{1},\dots,q_{n}]\in\mathbb R^{m\times n},
$$
$$
R=
\begin{bmatrix}
r_{11}&r_{12}&\cdots&r_{1n}\\
0&r_{22}&\cdots&r_{2n}\\
\vdots&\ddots&\ddots&\vdots\\
0&\cdots&0&r_{nn}
\end{bmatrix}.
$$
则对每一列有
$$
a_{j}=\sum_{i=1}^{j}r_{ij}q_{i},
$$
因此
$$
A=QR.
$$
其中 $Q^TQ=I_{n}$，$R$ 为上三角且对角元 $r_{ii}>0$。

### 4. 改进 Gram–Schmidt 写法

数值计算中常用 modified Gram–Schmidt：

```text
for k = 1,...,n
    v = a_{k}
    for i = 1,...,k-1
        r_{i}k = q_{i}^T v
        v = v - r_{i}k q_{i}
    end
    r_{k}k = ||v||_2
    q_{k} = v / r_{k}k
end
```

精确算术下与上面完全等价，但数值稳定性更好。

---

## 二、用 Givens 变换推导 QR

Givens 变换的思想是：用一系列正交旋转逐个消去 $A$ 的下三角元素，把 $A$ 化为上三角。

### 1. Givens 矩阵

定义 Givens 矩阵 $G_{i,j}(c,s)\in\mathbb R^{m\times m}$，它只在第 $j,i$ 行和第 $j,i$ 列交叉处不同于单位矩阵：
$$
G_{jj}=c,\qquad G_{ji}=s,\qquad G_{ij}=-s,\qquad G_{ii}=c,
$$
且
$$
c^2+s^2=1.
$$
即
$$
G_{i,j}(c,s)=
\begin{bmatrix}
1&&&&\\
&\ddots&&&\\
&&c&\cdots&s\\
&&\vdots&\ddots&\vdots\\
&&-s&\cdots&c\\
&&&&&\ddots\\
&&&&&&1
\end{bmatrix}.
$$
左乘 $G_{i,j}$ 只改变第 $j$ 行和第 $i$ 行。

对向量
$$
\begin{bmatrix}x_{j}\\x_{i}\end{bmatrix}
$$
作用：
$$
G_{i,j}(c,s)
\begin{bmatrix}
x_{j}\\x_{i}
\end{bmatrix} =
\begin{bmatrix}
c x_{j}+s x_{i}\\
-s x_{j}+c x_{i}
\end{bmatrix}.
$$
为了消去 $x_{i}$，取
$$
r=\sqrt{x_{j}^2+x_{i}^2},\qquad
c=\frac{x_{j}}{r},\qquad
s=\frac{x_{i}}{r}.
$$
则
$$
c x_{j}+s x_{i}
=\frac{x_{j}^2+x_{i}^2}{r}=r,
$$
$$
-s x_{j}+c x_{i}
=\frac{-x_{i} x_{j}+x_{j} x_{i}}{r}=0.
$$
因此
$$
G_{i,j}(c,s)
\begin{bmatrix}x_{j}\\x_{i}\end{bmatrix}
=
\begin{bmatrix}r\\0\end{bmatrix}.
$$

### 2. 逐列消元

记 $A^{(0)}=A$。

对第 $j=1,\dots,n$ 列，依次对 $i=j+1,\dots,m$ 消去第 $j$ 列第 $i$ 行的元素。

设当前矩阵为 $A^{(k-1)}$，要消去元素
$$
A^{(k-1)}_{ij}.
$$
令
$$
x_{j}=A^{(k-1)}_{jj},\qquad x_{i}=A^{(k-1)}_{ij},
$$
取
$$
r=\sqrt{x_{j}^2+x_{i}^2},\qquad
c=\frac{x_{j}}{r},\qquad
s=\frac{x_{i}}{r},
$$
构造 $G_{i,j}(c,s)$，并令
$$
A^{(k)}=G_{i,j}(c,s)A^{(k-1)}.
$$
则新的第 $j$ 列满足
$$
A^{(k)}_{jj}=r,\qquad A^{(k)}_{ij}=0.
$$

按 $j=1,\dots,n$，每个 $j$ 再按 $i=j+1,\dots,m$ 依次操作。由于后续旋转只作用于更下面的行，已经消去的零元素不会被破坏。最终得到
$$
G A=
\begin{bmatrix}
R\\
0
\end{bmatrix},
$$
其中
$$
G=G_{\text{last}}\cdots G_{\text{first}}\in\mathbb R^{m\times m}
$$
是正交矩阵的乘积，因此 $G$ 也是正交矩阵；
$$
R\in\mathbb R^{n\times n}
$$
为上三角矩阵。列满秩保证 $R$ 的对角元非零，事实上按上述取法 $r>0$，所以对角元为正。

### 3. 得到 QR 分解

由
$$
GA=
\begin{bmatrix}R\\0\end{bmatrix}
$$
可得
$$
A=G^T
\begin{bmatrix}R\\0\end{bmatrix}.
$$
令
$$
Q=G^T(:,1:n),
$$
即取 $G^T$ 的前 $n$ 列，则
$$
A=QR.
$$
并且
$$
Q^TQ=I_{n},
$$
所以这就是经济型 QR 分解。

如果写成完整型，则
$$
Q_{\rm full}=G^T,\qquad
R_{\rm full}=
\begin{bmatrix}R\\0\end{bmatrix},
$$
于是
$$
A=Q_{\rm full}R_{\rm full}.
$$

---

## 三、两种推导的关系与说明

1. Schmidt 正交化直接构造 $Q$ 的列，并同时得到 $R$：
   $$
   r_{ij}=q_{i}^Ta_{j}\quad(i < j),\qquad
   r_{jj}=\left\|a_{j}-\sum_{i < j}r_{ij}q_{i}\right\|_2.
   $$

2. Givens 方法通过左乘一系列正交旋转，把 $A$ 化为上三角：
   $$
   GA=
   \begin{bmatrix}R\\0\end{bmatrix},
   \qquad
   A=G^T
   \begin{bmatrix}R\\0\end{bmatrix}=QR.
   $$

3. 若规定 $R$ 的对角元全为正，则列满秩矩阵的经济型 QR 分解是唯一的。否则可以在 $Q$ 和 $R$ 的对应列/行同时变号：
   $$
   A=QR=(QD)(DR),
   $$
   其中 $D$ 为对角元为 $\pm1$ 的对角矩阵，仍得到 QR 分解。

4. 对复矩阵，只需把转置 ${}^T$ 换成共轭转置 ${}^H$，并把 Givens 旋转改为酉 Givens 变换。
