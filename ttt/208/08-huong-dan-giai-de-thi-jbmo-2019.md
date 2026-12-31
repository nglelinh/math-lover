---
layout: ttt_article
title: "Hướng dẫn giải đề thi JBMO 2019"
slug: huong-dan-giai-de-thi-jbmo-2019
section: "Nhìn ra thế giới"
author: "Võ Quốc Bá Cẩn (Trường Archimedes Academy, Q. Cầu Giấy, Hà Nội)"
issue: "208"
month: 5
year: 2020
order: 80
pages: "8"
magazine_pages: "8"
lang: vi
permalink: /ttt/208/huong-dan-giai-de-thi-jbmo-2019/
---

*(Đề đăng trên TTT2 số 206)*

## Bài 1

Với $$p = 2$$, chọn $$x = y = 1, z = 7$$ ta được bộ số thỏa mãn.

Với $$p = 3$$, chọn $$x = 1, y = 2, z = 3$$ ta được bộ số thỏa mãn.

Với $$p = 5$$, chọn $$x = y = 1, z = 2$$ ta được bộ số thỏa mãn.

Xét trường hợp $$p \ge 7$$. Giả sử tồn tại các số nguyên dương $$x, y, z$$ sao cho

$$
A = x^p + y^p + z^p - x - y - z = (x^p - x) + (y^p - y) + (z^p - z)
$$

là tích của ba số nguyên tố phân biệt.

Ta có các chú ý sau:

- Do $$x^p - x, y^p - y, z^p - z$$ là các số chẵn nên $$A$$ là số chẵn.
- Do $$p$$ là số nguyên tố lớn hơn $$3$$ nên $$p$$ lẻ, $$p = 2k + 1$$ ($$k \in \mathbb{N}^*$$). Suy ra:

$$
x^p - x = x(x^{2k} - 1) = x(x^2 - 1)\left[(x^2)^{k-1} + (x^2)^{k-2} + \dots + x^2 + 1\right]
$$

$$
= x(x - 1)(x + 1)\left[(x^2)^{k-1} + (x^2)^{k-2} + \dots + x^2 + 1\right]
$$

chia hết cho $$3$$.

Hoàn toàn tương tự, ta cũng có $$y^p - y, z^p - z$$ chia hết cho $$3$$ nên $$A$$ chia hết cho $$3$$.

Theo định lí Fermat nhỏ, ta cũng có $$x^p - x, y^p - y, z^p - z$$ chia hết cho $$p$$.

Vì $$A$$ là tích của ba số nguyên tố phân biệt nên $$A = 6p$$ hay $$(x^p - x) + (y^p - y) + (z^p - z) = 6p$$.

Từ đây, dễ thấy trong các số $$x, y, z$$ phải có một số lớn hơn hoặc bằng $$2$$. Không mất tính tổng quát, giả sử $$x \ge 2$$. Khi đó, ta có:

$$
(x^p - x) + (y^p - y) + (z^p - z) \ge x^p - x = x(x^{p-1} - 1) \ge 2(2^{p-1} - 1) = 2^p - 2.
$$

Mặt khác, ta lại có:

$$
2^p = (1 + 1)^p = C_p^0 + C_p^1 + C_p^2 + \dots + C_p^p
$$

$$
> C_p^0 + C_p^1 + C_p^2 + C_p^{p-2} + C_p^{p-1} + C_p^p = 2 + 2p + p(p - 1) \ge 2 + 6p.
$$

Do đó $$(x^p - x) + (y^p - y) + (z^p - z) \ge 2^p - 2 > 6p$$ (mâu thuẫn).

Vậy trường hợp này không tồn tại các số nguyên dương $$x, y, z$$ thỏa mãn yêu cầu.

Tóm lại, các số nguyên tố $$p$$ cần tìm là $$2, 3, 5$$.

## Bài 2

Từ giả thiết, dễ thấy $$ab \ne 0$$. Từ $$a^4 - 2019a = b^4 - 2019b$$, ta có:

$$
(a - b)\left[(a + b)(a^2 + b^2) - 2019\right] = 0.
$$

Do $$a \ne b$$ nên $$(a + b)(a^2 + b^2) = 2019$$.

Khi đó, ta có:

$$
2c = a^4 + b^4 - 2019(a + b) = a^4 + b^4 - (a + b)^2(a^2 + b^2) = -2ab(a^2 + b^2 + ab).
$$

Do $$a^2 + b^2 + ab = \left(a + \frac{b}{2}\right)^2 + \frac{3b^2}{4} > 0$$ và $$c > 0$$ nên từ đẳng thức trên suy ra $$ab < 0$$.

Lại có:

$$
2c = -2ab(a^2 + b^2 + ab) = -2ab\left[(a + b)^2 - ab\right] > -2ab \cdot (-ab) = 2a^2 b^2.
$$

Từ đó suy ra $$-\sqrt{c} < ab < 0$$ (đpcm).

## Bài 3

Dễ dàng chứng minh được $$\widehat{BHC} = 180^\circ - \widehat{BAC} = \widehat{QAP}$$.

Mặt khác, ta cũng có… *(xem tiếp trang sau)*

$$\widehat{AQP} = \widehat{MQC} = 90^\circ - \widehat{ACB} = \widehat{HBC}$$.

Do đó $$\triangle BHC \sim \triangle QAP$$ (g.g).

Vì $$M$$ là trung điểm của $$BC$$, $$N$$ là trung điểm của $$QP$$ và $$BC, QP$$ là hai cạnh tương ứng của hai tam giác $$BHC, QAP$$ nên ta cũng có $$\triangle BHM \sim \triangle QAN$$.

Suy ra $$\widehat{BMH} = \widehat{QNA}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/208/figures/cont-11-fig1.svg" alt="Đường tròn ngoại tiếp tam giác ABC với trực tâm H và giao điểm Y">
  <figcaption>Hình vẽ bài 3.</figcaption>
</figure>

Gọi $$Y$$ là giao điểm của các đường thẳng $$MH$$ và $$NA$$.

Ta có

$$
\widehat{MYN} = 180^\circ - \widehat{YMN} - \widehat{YNM} = 180^\circ - \widehat{YMN} - \widehat{BMH} = 180^\circ - \widehat{BMN} = 90^\circ.
$$

Kẻ đường kính $$AX$$ của đường tròn $$(ABC)$$.

Ta có $$CX \parallel BH$$ (cùng vuông góc với $$AC$$);

Tương tự, ta cũng có $$BX \parallel CH$$ nên tứ giác $$BHCX$$ là hình bình hành.

Suy ra $$HX$$ và $$BC$$ cắt nhau tại trung điểm của mỗi đường.

Từ đó ba điểm $$M, H, X$$ thẳng hàng.

Do ba điểm $$M, H, Y$$ thẳng hàng nên bốn điểm $$M, H, Y, X$$ thẳng hàng.

Lại có $$\widehat{MYN} = 90^\circ$$ nên $$\widehat{XYA} = 90^\circ$$.

Suy ra $$Y$$ thuộc đường tròn đường kính $$AX$$, tức $$Y$$ thuộc đường tròn ngoại tiếp tam giác $$ABC$$.

Vậy hai đường thẳng $$MH$$ và $$AN$$ cắt nhau tại điểm $$Y$$ thuộc đường tròn ngoại tiếp tam giác $$ABC$$.

**Bài 4.** Gọi $$a$$ là số các ô tô đen nằm ở góc của bảng, $$b$$ là số các ô tô đen nằm trên cạnh của bảng nhưng không ở góc và $$c$$ là số các ô tô đen còn lại.

Khi đó $$n = a + b + c$$.

Gọi $$N$$ là số các cặp ô $$(c_1, c_2)$$ trong đó $$c_1$$ là ô được tô đen và $$c_2$$ là ô kề với ô $$c_1$$.

Chú ý rằng, mỗi ô đen ở góc có hai ô kề, mỗi ô đen ở trên cạnh có ba ô kề và mỗi ô đen ở các vị trí còn lại có bốn ô kề nên ta có $$N = 2a + 3b + 4c$$.

Rõ ràng $$a \le 4$$ và $$b \le 202$$.

Do đó

$$
N = 4(a + b + c) - (2a + b) \ge 4(a + b + c) - (2 \cdot 4 + 202) = 4n - 210.
$$

Mặt khác, do mỗi ô vuông của bảng có tối đa hai ô đen kề với nó nên ứng với mỗi ô vuông sẽ cho tương ứng tối đa hai cặp $$(c_1, c_2)$$ với tính chất như trên.

Vì bảng có $$500$$ ô vuông nên

$$
N \le 500 \cdot 2 = 1000.
$$

Tóm lại, ta có $$1000 \ge 4n - 210$$.

Suy ra $$n \le \frac{605}{2}$$.

Vì $$n$$ là số tự nhiên nên $$n \le 302$$.

Ta có cách tô sau đây chứng tỏ có thể tô được $$302$$ ô thỏa mãn yêu cầu.

<figure class="ttt-figure">
  <img src="/public/ttt/208/figures/cont-11-fig2.svg" alt="Cách tô 302 ô đen trên bảng 5x100">
  <figcaption>Minh họa cách tô \(302\) ô đen thỏa mãn yêu cầu bài toán.</figcaption>
</figure>

Vậy $$n$$ lớn nhất bằng $$302$$.
