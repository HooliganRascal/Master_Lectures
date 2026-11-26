# 复矩阵的 Givens 变换实现 $\bm Q\bm R$ 分解
---
设
$$
\alpha=|\alpha|e^{ia},\qquad \beta=|\beta|e^{ib},
$$
并令
$$
r=\sqrt{|\alpha|^2+|\beta|^2}.
$$
若 $\alpha\beta\ne 0$，取
$$
\boxed{
c=\frac{|\alpha|}{r},\qquad
s=\frac{|\beta|}{r}
}
$$
其中可取
$$
\theta=\arctan\frac{s}{c}
=\arctan\frac{|\beta|}{|\alpha|}\in(0,\pi/2),
$$
所以 $c=\cos\theta,\ s=\sin\theta>0$。

再取
$$
\boxed{
\theta_{1}=-a=-\arg\alpha,\qquad
\theta_{2}=\pi-b=\pi-\arg\beta
}
$$
即
$$
\boxed{
e^{i\theta_{1}}=\frac{\bar\alpha}{|\alpha|},\qquad
e^{i\theta_{2}}=-\frac{\bar\beta}{|\beta|}.
}
$$

---

验证第一分量：
$$
\begin{aligned}
y_{1}
&=c e^{i\theta_{1}}\alpha-s e^{i\theta_{2}}\beta\\
&=c|\alpha|e^{i(a+\theta_{1})}
-s|\beta|e^{i(b+\theta_{2})}\\
&=c|\alpha|-s|\beta|e^{i\pi}\\
&=c|\alpha|+s|\beta|\\
&=\frac{|\alpha|^2+|\beta|^2}{r}
=r>0.
\end{aligned}
$$

验证第二分量：
$$
\begin{aligned}
y_{2}
&=s e^{-i\theta_{2}}\alpha+c e^{-i\theta_{1}}\beta\\
&=s|\alpha|e^{i(a-\theta_{2})}
+c|\beta|e^{i(b-\theta_{1})}\\
&=s|\alpha|e^{i(a+b-\pi)}
+c|\beta|e^{i(a+b)}\\
&=e^{i(a+b)}\bigl(-s|\alpha|+c|\beta|\bigr)\\
&=0,
\end{aligned}
$$
因为
$$
s|\alpha|=c|\beta|=\frac{|\alpha||\beta|}{r}.
$$

因此
$$
\boxed{
U_{pq}\begin{pmatrix}\alpha\\\beta\end{pmatrix}
=
\begin{pmatrix}r\\0\end{pmatrix},\qquad r>0.
}
$$

---

总结成可直接用的选取公式：

$$
\boxed{
r=\sqrt{|\alpha|^2+|\beta|^2},\quad
c=\frac{|\alpha|}{r},\quad
s=\frac{|\beta|}{r},
}
$$
$$
\boxed{
\theta_{1}=-\arg\alpha,\qquad
\theta_{2}=\pi-\arg\beta
\quad(\bmod\ 2\pi).
}
$$
等价地，
$$
\boxed{
e^{i\theta_{1}}=\frac{\bar\alpha}{|\alpha|},\qquad
e^{i\theta_{2}}=-\frac{\bar\beta}{|\beta|}.
}
$$

---

边界情况：

- 若 $\beta=0,\ \alpha\ne0$，取
  $$
  c=1,\quad s=0,\quad \theta_{1}=-\arg\alpha,
  $$
  $\theta_{2}$ 任意，则
  $$
  y_{1}=|\alpha|,\qquad y_{2}=0.
  $$

- 若 $\alpha=0,\ \beta\ne0$，取
  $$
  c=0,\quad s=1,\quad \theta_{2}=\pi-\arg\beta,
  $$
  $\theta_{1}$ 任意，则
  $$
  y_{1}=|\beta|,\qquad y_{2}=0.
  $$

若严格要求 $c>0,s>0$，则只需考虑 $\alpha\ne0,\beta\ne0$ 的情形。

所以你这里应当选：
$$
\boxed{
c=\frac{|\alpha|}{\sqrt{|\alpha|^2+|\beta|^2}},\quad
s=\frac{|\beta|}{\sqrt{|\alpha|^2+|\beta|^2}},\quad
\theta_{1}=-\arg\alpha,\quad
\theta_{2}=\pi-\arg\beta.
}
$$

另外，请把第二个方程改成与矩阵一致的
$$
\boxed{
\alpha s e^{-i\theta_{2}}+\beta c e^{-i\theta_{1}}=0.
}
$$
这样上面的选取就正好成立。
