---
layout: ttt_article
title: "Đề thi Câu lạc bộ TTT Kì 34 và Kết quả Kì 32"
issue: "207"
section: "Câu lạc bộ Toán Tuổi thơ"
author: "Nguyễn Đoàn Vũ, Đỗ Đức Thành (dịch), Nguyễn Quang Tuấn"
pages: "29"
order: 290
---

## Đề thi Câu lạc bộ TTT — Kì 34

*NGUYỄN ĐOÀN VŨ*

**CLB1.** Given two numbers $$a$$ and $$b$$ satisfying $$a + b = 673$$. Find the value of the expression $$M = a^3 + b^3 + 2019ab - 673^3$$.

**CLB2.** Show that the number $$27^{2010}$$ has fewer $$3016$$ digits in decimal form.

**CLB3.** Given $$x$$ and $$y$$ such that $$x^2 + y^2 = x + y$$. Find the maximum value and minimum value of $$M = x - y$$.

**CLB4.** Find the possible values of the positive integer $$n$$ such that $$4^n + 9^{n-1}$$ is a prime.

**CLB5.** Given triangle $$ABC$$ where $$BC > AC > AB$$. Points $$D, E$$ on $$BC$$ such that $$BD = BA$$, $$CE = CA$$. Point $$I$$ is the intersection point of the three internal bisectors of triangle $$ABC$$. Show that triangle $$IDE$$ is an isosceles triangle.

*ĐỖ ĐỨC THÀNH (dịch)*

## Kết quả Kì 32 *(TTT2 số 204+205)*

**CLB1.** Gọi hai ước khác $$1$$ của $$a$$ là $$b, c$$ với $$bc = a$$ ($$b < c$$). Khi đó $$a$$ có đúng $$4$$ ước là $$1,\; b,\; c,\; a$$.

Theo đề bài thì

$$
1 + b + c = a \Leftrightarrow 1 + b + c = bc \Leftrightarrow (b - 1)(c - 1) = 2 \Leftrightarrow \left\{
\begin{aligned}
&b - 1 = 1 \\
&c - 1 = 2
\end{aligned}
\right. \Leftrightarrow \left\{
\begin{aligned}
&b = 2 \\
&c = 3.
\end{aligned}
\right.
$$

Vậy $$a = 6$$.

**CLB2.**

$$
x^4 - 23x^2 + 1 = 0 \Rightarrow x^2 + \frac{1}{x^2} = 23 \Leftrightarrow \left(x + \frac{1}{x}\right)^2 = 25.
$$

Do $$x < 0$$ nên $$x + \dfrac{1}{x} = -5$$. Từ đó ta có

$$
\begin{aligned}
x^3 + \frac{1}{x^3} &= \left(x^2 + \frac{1}{x^2}\right)\left(x + \frac{1}{x}\right) - \left(x + \frac{1}{x}\right) = 23 \cdot (-5) + 5 = -110. \\
x^4 + \frac{1}{x^4} &= \left(x^2 + \frac{1}{x^2}\right)^2 - 2 = 23^2 - 2 = 527. \\
x^5 + \frac{1}{x^5} &= \left(x^4 + \frac{1}{x^4}\right)\left(x + \frac{1}{x}\right) - \left(x^3 + \frac{1}{x^3}\right) = 527 \cdot (-5) + 110 = -2525. \\
\frac{x^{18} + 1}{x^9} &= x^9 + \frac{1}{x^9} = \left(x^5 + \frac{1}{x^5}\right)\left(x^4 + \frac{1}{x^4}\right) - \left(x + \frac{1}{x}\right) = -2525 \cdot 527 + 5 = -1330670.
\end{aligned}
$$

**CLB3.**

$$
6x^4 - 5x^3 - 5x - 6 = 0 \Leftrightarrow (x^2 + 1)(3x + 2)(2x - 3) = 0 \Leftrightarrow x = -\frac{2}{3};\; x = \frac{3}{2}.
$$

**CLB4.** Ta có

$$
\begin{aligned}
&(a + b + c)^2 = 1 \\
&\Leftrightarrow a^2 + b^2 + c^2 + 2(ab + bc + ca) = 1 \\
&\Leftrightarrow 1 + 2(ab + bc + ca) = 1 \\
&\Leftrightarrow ab + bc + ca = 0.
\end{aligned}
$$

Lại có $$\dfrac{x}{a} = \dfrac{y}{b} = \dfrac{z}{c} = \dfrac{x + y + z}{a + b + c} = x + y + z$$.

Suy ra $$x = a(x + y + z)$$, $$y = b(x + y + z)$$, $$z = c(x + y + z)$$.

Từ đó ta có

$$
\begin{aligned}
xy + yz + zx &= ab(x + y + z)^2 + bc(x + y + z)^2 + ca(x + y + z)^2 \\
&= (ab + bc + ca)(x + y + z)^2 = 0.
\end{aligned}
$$

Suy ra $$(x + y + z)^2 = x^2 + y^2 + z^2$$.

**CLB5.**

<figure class="ttt-figure">
  <img src="/public/ttt/207/figures/29-de-thi-cau-lac-bo-ttt-ki-34-va-ket-qua-ki-32-fig1.svg" alt="Hình vẽ minh họa CLB5 Kì 32" />
  <figcaption>Hình vẽ CLB5: Tam giác \(ABC\) vuông tại \(A\) với các điểm \(D, M\) trên \(AC\) và \(E\) trên \(BC\).</figcaption>
</figure>

Vì $$\widehat{ABD} = \widehat{CBM} \Rightarrow \widehat{ABM} = \widehat{CBD}$$.

Do đó

$$
\frac{S_{ABM}}{S_{CBD}} = \frac{BA \cdot BM}{BC \cdot BD} = \frac{AB \cdot AM}{BC \cdot DE} \Rightarrow \frac{BM}{BD} = \frac{AM}{DE}. \quad (1)
$$

Cũng từ $$\widehat{ABD} = \widehat{CBM}$$ ta có

$$
\frac{S_{BMC}}{S_{BAD}} = \frac{MB \cdot BC}{BA \cdot BD} = \frac{MC \cdot AB}{AD \cdot AB} = \frac{MC}{AD}. \quad (2)
$$

Từ $$(1)$$ và $$(2)$$ suy ra

$$
\frac{BC}{BA} \cdot \frac{AM}{DE} = \frac{MC}{AD} \Rightarrow \frac{AD}{DE} = \frac{BA}{BC}.
$$

**Nhận xét.** Các bạn có lời giải đúng được thưởng kì này: *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**; *Nguyễn Hoàng Hải*, 7C, THCS số 1 Bảo Hà, Bảo Yên, **Lào Cai**.

*NGUYỄN QUANG TUẤN*
