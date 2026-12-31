---
layout: ttt_article
title: "Hướng dẫn giải đề thi thử môn Toán chuyên (Đề đăng trên TTT2 số 275)"
issue: "276"
section: "Ôn thi vào lớp 10"
author: ""
pages: "26"
order: 260
permalink: /ttt/276/26-huong-dan-giai-de-thi-thu-mon-toan-chuyen-275/
---

*(Đề đăng trên TTT2 số 275)*

**Bài 1.** 1) Ta có $$a^2 + b^2 + 2 = (a + b)^2$$ nên

$$\begin{aligned}
Q &= \frac{1}{(a + b)^3}\left(\frac{1}{a^3} + \frac{1}{b^3}\right) + \frac{3}{(a + b)^4}\left(\frac{1}{a^2} + \frac{1}{b^2}\right) + \frac{6}{(a + b)^4} \\
&= \frac{a^3 + b^3}{(a + b)^3} + \frac{3(a^2 + b^2)}{(a + b)^4} + \frac{6}{(a + b)^4} \\
&= \frac{(a^3 + b^3)(a + b) + 3(a^2 + b^2) + 6}{(a + b)^4} \\
&= \frac{a^4 + b^4 + 4(a^2 + b^2) + 6}{(a^2 + b^2 + 2)^2} \\
&= \frac{(a^2 + b^2)^2 + 4(a^2 + b^2) + 4}{(a^2 + b^2 + 2)^2} = \frac{(a^2 + b^2 + 2)^2}{(a^2 + b^2 + 2)^2} = 1.
\end{aligned}$$

2) Ta có

$$P = \sqrt{x^2 + 1}\sqrt{y^2 + 1} + xy - \left(x\sqrt{y^2 + 1} + y\sqrt{x^2 + 1}\right) = \sqrt{x^2 + 1}\sqrt{y^2 + 1} + xy - \sqrt{15}.$$

Đặt $$M = \sqrt{x^2 + 1}\sqrt{y^2 + 1} + xy$$ thì

$$\begin{aligned}
M^2 &= (x^2 + 1)(y^2 + 1) + x^2 y^2 + 2xy\sqrt{x^2 + 1}\sqrt{y^2 + 1} \\
&= 2x^2 y^2 + x^2 + y^2 + 1 + 2xy\sqrt{x^2 + 1}\sqrt{y^2 + 1} \\
&= x^2(y^2 + 1) + y^2(x^2 + 1) + 2xy\sqrt{y^2 + 1}\sqrt{x^2 + 1} + 1 \\
&= \left(x\sqrt{y^2 + 1} + y\sqrt{x^2 + 1}\right)^2 + 1 = 16.
\end{aligned}$$

Suy ra $$M = 4$$ nên $$P = 4 - \sqrt{15}$$.

**Bài 2.** 1) Điều kiện xác định $$x \ge 1$$.

Phương trình đã cho có thể viết lại thành

$$\sqrt{x(x + 3)} + 2\sqrt{x - 1} - 2x - \sqrt{\frac{(x - 1)(x + 3)}{x}} = 0$$

$$\left(\sqrt{x(x + 3)} - \sqrt{\frac{(x - 1)(x + 3)}{x}}\right) + (2\sqrt{x - 1} - 2x) = 0$$

$$\sqrt{\frac{x + 3}{x}}(x - \sqrt{x - 1}) - 2(x - \sqrt{x - 1}) = 0$$

$$(x - \sqrt{x - 1})\left(\sqrt{\frac{x + 3}{x}} - 2\right) = 0.$$

Từ đây ta tìm được nghiệm của phương trình đã cho là $$x = 1$$.

2) Hệ phương trình đã cho có thể viết lại thành

$$\begin{cases} (x + 1)(y + 2) = 4 \\ (x + 1)^2 + (y + 2)^2 = 8. \end{cases}$$

Đặt $$\begin{cases} a = x + 1 \\ b = y + 2 \end{cases}$$ ta được hệ $$\begin{cases} ab = 4 \\ a^2 + b^2 = 8. \end{cases}$$

Giải hệ này ta được $$a = b = 2$$ và $$a = b = -2$$.

Với $$a = b = 2$$ ta được nghiệm $$(x, y) = (1, 0)$$.

Với $$a = b = -2$$ ta được nghiệm $$(x, y) = (-3, -4)$$.

**Bài 3.** 1) Đặt $$A = 2p^4 - p^2 + 16$$.

Với $$p = 3$$ thì $$A = 13^2$$ là số chính phương nên $$p = 3$$ thoả mãn.

Với $$p > 3$$ thì do $$p$$ là số nguyên tố nên $$p$$ không chia hết cho $$3$$, suy ra $$p^2 \equiv 1 \pmod{3}$$ và $$p^4 \equiv 1 \pmod{3}$$.

Do đó $$A = 2p^4 - p^2 + 16 \equiv 2 \pmod{3}$$, suy ra $$A$$ không là số chính phương.

Vậy $$p = 3$$ thỏa mãn yêu cầu bài toán.

2) Ta viết lại phương trình đã cho dưới dạng

$$6x^2 + (7y + 1)x + 2y^2 + y - 1 = 1.$$

Coi vế trái của phương trình là tam thức bậc hai ẩn $$x$$, tham số $$y$$, sử dụng công thức nghiệm ta tìm được $$x = \dfrac{-y - 1}{2}$$, $$x = \dfrac{-2y + 1}{3}$$.

Do đó phương trình trên có thể viết lại thành

$$(2x + y + 1)(3x + 2y - 1) = 1.$$

Từ đây, xét các trường hợp ta tìm được các cặp số nguyên $$(x, y)$$ thỏa mãn là $$(-2, 4)$$ và $$(-4, 6)$$.

**Bài 4.** 1)

a) Ta có $$\widehat{ABM} = \widehat{ACB} = \widehat{BAC}$$, suy ra $$BM \parallel AC$$ nên $$\widehat{BMA} = \widehat{CAN}$$.

Tương tự, $$CN \parallel AB$$ nên $$\widehat{BAM} = \widehat{CNA}$$.

Suy ra các tam giác $$AMB$$ và $$NAC$$ đồng dạng nên ta có $$\dfrac{MB}{CA} = \dfrac{AB}{NC}$$, suy ra

$$MB \cdot NC = AB \cdot AC = AB^2.$$

<figure class="ttt-figure">
  <img src="/public/ttt/276/figures/cont-29-fig1.svg" alt="Hình vẽ Bài 4 ý 1b" />
  <figcaption>Hình vẽ Bài 4 (ý 1b): Tam giác đều \(ABC\) nội tiếp \((O)\) và giao điểm \(I \equiv H\).</figcaption>
</figure>

b) Gọi $$I$$ là giao điểm của $$EF$$ và $$BC$$.

Theo ý a) ta có $$MB \cdot NC = BC^2$$ hay $$\frac{MB}{BC} = \frac{BC}{NC}$$. Kết hợp với

$$
\widehat{MBC} = \widehat{MBA} + \widehat{ABC} = \widehat{ACB} + \widehat{ACN} = \widehat{BCN},
$$

suy ra các tam giác $$MBC$$ và $$BCN$$ đồng dạng nên $$\widehat{BMC} = \widehat{CBN}$$.

Ta lại có

$$
\widehat{BFM} = \widehat{BCF} + \widehat{CBF} = \widehat{BCF} + \widehat{BMC} = 180^\circ - \widehat{MBC} = 180^\circ - 120^\circ = 60^\circ = \widehat{ACB} = \widehat{BEM},
$$

suy ra tứ giác $$BMEF$$ nội tiếp nên ta có $$\widehat{BEF} = \widehat{BMF} = \widehat{CBN} = \widehat{IBF}$$, dẫn đến các tam giác $$IBF$$ và $$IEB$$ đồng dạng nên ta có $$IB^2 = IE \cdot IF$$.

Chứng minh tương tự thì $$IC^2 = IE \cdot IF$$.

Do đó $$IB = IC$$ tức $$I \equiv H$$.

Từ đó suy ra ba điểm $$E, F, H$$ thẳng hàng.

2) Gọi $$I$$ là trung điểm của $$AB$$, $$H, J, K$$ theo thứ tự là hình chiếu vuông góc của $$A, I, B$$ trên $$EF$$.

<figure class="ttt-figure">
  <img src="/public/ttt/276/figures/cont-29-fig2.svg" alt="Hình vẽ Bài 4 ý 2" />
  <figcaption>Hình vẽ Bài 4 (ý 2): Đường tròn nội tiếp tam giác \(MAB\) và hình chiếu \(H, J, K\) trên \(EF\).</figcaption>
</figure>

Do $$\widehat{AOB} = 120^\circ$$ nên $$\widehat{AMB} = 60^\circ$$, hơn nữa $$ME = MF$$ nên tam giác $$MEF$$ đều, suy ra $$\widehat{AEH} = \widehat{MEF} = 60^\circ$$.

Tam giác vuông $$AHE$$ có

$$
AH = AE\sin 60^\circ = \frac{\sqrt{3}}{2}AE = \frac{\sqrt{3}}{2}AD.
$$

Tương tự ta cũng có $$BK = \frac{\sqrt{3}}{2}BD$$.

Suy ra $$2IJ = AH + BK = \frac{\sqrt{3}}{2}AB \Rightarrow IJ = \frac{\sqrt{3}}{4}AB$$ không đổi.

Vì điểm $$I$$ cố định nên $$EF$$ tiếp xúc với đường tròn cố định tâm $$I$$, bán kính bằng $$\frac{\sqrt{3}}{4}AB$$.

## Bài 5

1) Giả sử $$c = \min\{a, b, c\}$$. Khi đó ta có

$$
a^2 + c^2 \le a^2 + ac \le \left(a + \frac{c}{2}\right)^2,
$$

$$
b^2 + c^2 \le b^2 + bc \le \left(b + \frac{c}{2}\right)^2,
$$

$$
a^2 + b^2 \le \left(a + \frac{c}{2}\right)^2 + \left(b + \frac{c}{2}\right)^2.
$$

Đặt $$x = a + \frac{c}{2},\ y = b + \frac{c}{2}$$ thì $$x > 0,\ y > 0,\ x + y = a + b + c$$.

Khi đó

$$
\begin{aligned}
\frac{1}{a^2 + b^2} + \frac{1}{b^2 + c^2} + \frac{1}{c^2 + a^2} &\ge \frac{1}{\left(a + \frac{c}{2}\right)^2 + \left(b + \frac{c}{2}\right)^2} + \frac{1}{\left(b + \frac{c}{2}\right)^2} + \frac{1}{\left(a + \frac{c}{2}\right)^2} \\
&= \frac{1}{x^2 + y^2} + \frac{1}{y^2} + \frac{1}{x^2} \ge \frac{1}{x^2 + y^2} + \frac{2}{xy} \\
&= \frac{1}{x^2 + y^2} + \frac{1}{2xy} + \frac{3}{2xy} \ge \frac{4}{x^2 + y^2 + 2xy} + \frac{6}{(x + y)^2} \\
&= \frac{10}{(x + y)^2} = \frac{10}{(a + b + c)^2}.
\end{aligned}
$$

Dấu đẳng thức xảy ra khi trong ba số $$a, b, c$$ có một số bằng 0 và hai số còn lại bằng nhau.

2) Giả sử hình vuông $$ABCD$$ có tâm $$O$$ và cạnh bằng $$a$$, chứa năm hình tròn không cắt nhau và đều có bán kính bằng 1. Vì cả năm hình tròn này đều nằm trọn trong hình vuông, nên các tâm của chúng nằm trong hình vuông $$A'B'C'D'$$ có tâm $$O$$ và cạnh bằng $$a - 2$$.

<figure class="ttt-figure">
  <img src="/public/ttt/276/figures/cont-29-fig3.svg" alt="Hình vẽ Bài 5 ý 2: Năm hình tròn trong hình vuông" />
  <figcaption>Hình vẽ Bài 5 (ý 2): Hai hình tròn không cắt nhau, hình vuông nhỏ cạnh \((a - 2)/2\) và hình vuông \(A'B'C'D'\) trong \(ABCD\).</figcaption>
</figure>

Hai đường thẳng nối trung điểm của các cạnh đối diện trong hình vuông $$A'B'C'D'$$ chia $$A'B'C'D'$$ thành bốn hình vuông nhỏ. Theo nguyên lí Dirichlet tồn tại một trong bốn hình vuông nhỏ mà trong hình vuông này chứa ít nhất hai trong số năm tâm hình tròn nói trên, không mất tính tổng quát ta giả sử là $$O'$$ và $$O''$$.

Để ý rằng vì không có hai hình tròn nào trong số năm hình tròn cắt nhau nên $$O'O'' \ge 2$$.

Mặt khác do $$O', O''$$ cùng nằm trong một hình vuông nhỏ có cạnh bằng $$\frac{a - 2}{2}$$ nên ta lại có $$O'O'' \le \frac{a - 2}{2} \cdot \sqrt{2}$$. Do đó ta có $$\frac{a - 2}{2} \cdot \sqrt{2} \ge 2$$, suy ra $$a \ge 2\sqrt{2} + 2$$.

Vậy mọi hình vuông cạnh $$a$$ thỏa mãn yêu cầu đề bài, ta đều có $$a \ge 2\sqrt{2} + 2$$.

Bây giờ xét hình vuông $$ABCD$$ có $$a = 2\sqrt{2} + 2$$. Xét năm hình tròn có tâm là $$O, A', B', C', D'$$ thì mọi yêu cầu của đề bài thỏa mãn.

Tóm lại, hình vuông có kích thước bé nhất cần tìm là hình vuông với cạnh $$2\sqrt{2} + 2$$.
