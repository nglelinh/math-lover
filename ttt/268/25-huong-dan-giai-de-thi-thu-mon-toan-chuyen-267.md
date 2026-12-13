---
layout: ttt_article
title: "Hướng dẫn giải đề thi thử môn Toán chuyên (Đề đăng trên TTT2 số 267)"
issue: "268"
section: "Ôn thi vào lớp 10"
author: "Nguyễn Tiến Lâm"
pages: "25"
order: 250
permalink: /ttt/268/25-huong-dan-giai-de-thi-thu-mon-toan-chuyen-267/
---

*(Đề đăng trên TTT2 số 267)*

*NGUYỄN TIẾN LÂM (CLB Toán A1, Hà Nội)*

**Bài 1.** 1) Điều kiện xác định $$x \ge 2$$.

Đặt $$t = \sqrt{x - 2}$$ ($$t \ge 0$$). Khi đó phương trình trở thành $$t^2 + \sqrt{7 + t} = 7$$.

Đặt $$u = \sqrt{7 + t}$$ ($$u \ge \sqrt{7}$$), ta suy ra $$u^2 - t = 7$$.

Do đó ta có $$u^2 - t = t^2 + u$$, dẫn đến $$(u + t)(u - t - 1) = 0$$, suy ra $$u = t + 1$$ (do $$u + t \ge \sqrt{7}$$).

Khi đó $$7 = t^2 + u = t^2 + t + 1$$, dẫn đến $$t = 2$$ (do $$t \ge 0$$). Từ đó suy ra $$x = 6$$ (thỏa mãn điều kiện xác định). Vậy phương trình đã cho có nghiệm duy nhất $$x = 6$$.

2) Nếu trong hai số $$x, y$$ có một số bằng $$0$$ thì theo giả thiết, số còn lại cũng là số nguyên. Như vậy ta chỉ cần xét cả hai số $$x, y$$ khác $$0$$.

Ta có

$$\begin{aligned}
(x^3 + y)^2 + (x + y^3)^2 - (x^2 + y^2) &= x^6 + y^6 + 2xy(x^2 + y^2) \\
&= (x^2 + y^2)^3 - 3x^2 y^2 (x^2 + y^2) + 2xy(x^2 + y^2).
\end{aligned}$$

Mà $$x^3 + y$$, $$x^2 + y^2$$, $$x + y^3$$ đều là số nguyên nên $$3x^2 y^2 - 2xy \in \mathbb{Q}$$. $$(1)$$

Cũng từ giả thiết trên ta có

$$(x^3 + y)(x + y^3) = x^3 y^3 - 2x^2 y^2 + xy + (x^2 + y^2)^2$$

nên $$x^3 y^3 - 2x^2 y^2 + xy \in \mathbb{Z}$$. $$(2)$$

Ta viết

$$x^3 y^3 - 2x^2 y^2 + xy = \left(\frac{xy}{3} - \frac{4}{9}\right)(3x^2 y^2 - 2xy) + \frac{xy}{9}.$$

Thế thì từ $$(1)$$, $$(2)$$ cho ta $$xy \in \mathbb{Q}$$.

Đặt $$xy = \dfrac{m}{n}$$ với $$m, n \in \mathbb{Z}$$, $$n > 0$$, $$(m, n) = 1$$ thì từ

$$x^3 y^3 - 2x^2 y^2 + xy = \frac{m^3 - 2m^2 n + mn^2}{n^3} \in \mathbb{Z}$$

ta suy ra $$n \mid m$$, mà $$(m, n) = 1$$ nên $$n = 1$$. Do đó $$xy$$ là số nguyên khác $$0$$.

Mặt khác

$$(x^3 + y) + (x + y^3) = (x + y)(x^2 - xy + y^2 + 1) \in \mathbb{Z}. \quad (3)$$

$$(x^3 + y) - (x + y^3) = (x - y)(x^2 + xy + y^2 - 1) \in \mathbb{Z}. \quad (4)$$

Nếu $$x^2 + xy + y^2 - 1 = 0$$ thì vì

$$x^2 + xy + y^2 = (x^2 + y^2) + xy \ge 2\sqrt{x^2 y^2} + xy = \lvert xy\rvert + \lvert xy\rvert + xy \ge \lvert xy\rvert \ge 1$$

nên $$x^2 + xy + y^2 - 1 = 0$$ khi và chỉ khi $$xy = -1$$. Khi đó $$x^2 + y^2 = 2$$. Từ đó tìm được các cặp $$(x, y)$$ là $$(1, -1)$$ hoặc $$(-1, 1)$$. Trong cả hai trường hợp thì $$x, y$$ đều nguyên.

Nếu $$x^2 + xy + y^2 - 1 \ne 0$$ thì $$x^2 - xy + y^2 + 1$$ và $$x^2 + xy + y^2 - 1$$ đều là các số hữu tỉ khác $$0$$ nên từ $$(3)$$, $$(4)$$ cho ta $$x + y$$ và $$x - y$$ là các số hữu tỉ, suy ra $$x = \dfrac{(x + y) + (x - y)}{2}$$ và $$y = \dfrac{(x + y) - (x - y)}{2}$$ cũng là các số hữu tỉ.

Từ đây viết $$x = \dfrac{a}{d}$$, $$y = \dfrac{b}{d}$$ với $$a, b, d \in \mathbb{Z}$$, $$d > 0$$, $$(a, b, d) = 1$$ thì $$x^3 + y = \dfrac{a^3 + bd^2}{d^3} \in \mathbb{Z}$$ cho ta $$d \mid a^3$$. Tương tự $$d \mid b^3$$.

Nếu $$d > 1$$ thì $$d$$ có ước nguyên tố $$p$$, kéo theo $$a, b, d$$ đều chia hết cho $$p$$, mâu thuẫn với $$(a, b, d) = 1$$ nên $$d = 1$$, dẫn đến $$x, y$$ là các số nguyên.

**Bài 2.** 1) Đặt $$a = [n\sqrt{7}]$$ thì $$a < n\sqrt{7}$$ (do $$n\sqrt{7}$$ không là số nguyên). Khi đó

$$\{n\sqrt{7}\} = n\sqrt{7} - a = \frac{7n^2 - a^2}{n\sqrt{7} + a} > \frac{7n^2 - a^2}{2n\sqrt{7}} = \frac{(7n^2 - a^2)\sqrt{7}}{14n}.$$

Kết hợp với giả thiết $$\{n\sqrt{7}\} < \dfrac{5\sqrt{7}}{14n}$$, suy ra $$7n^2 - a^2 < 5$$.

Lại chú ý $$a < n\sqrt{7}$$ hay $$a^2 < 7n^2$$, kéo theo $$7n^2 - a^2 \ge 1$$.

Do đó $$7n^2 - a^2 \in \{1;\ 2;\ 3;\ 4\}$$.

Nếu $$7n^2 - a^2 = 1$$ thì $$a^2 + 1 = 7n^2$$, kéo theo $$a^2 \equiv 6 \pmod{7}$$. Điều này là không xảy ra do $$a^2 \equiv 0,\ 1,\ 2,\ 4 \pmod{7}$$.

Tương tự với $$7n^2 - a^2 = 2$$ và $$7n^2 - a^2 = 4$$ cũng không xảy ra.

Do đó $$7n^2 - a^2 = 3$$ hay $$7n^2 - 3 = a^2$$ là số chính phương.

**Nhận xét.** Dễ thấy số tự nhiên $$n$$ trong bài toán là tồn tại, chẳng hạn $$n = 1$$, thậm chí là tồn tại vô hạn.

2) Trước hết, ta chú ý công thức tính số ước của một số nguyên dương $$n$$.

Số tự nhiên $$n$$ có phân tích tiêu chuẩn là $$n = p_1^{k_1} p_2^{k_2} \dots p_m^{k_m}$$, trong đó $$p_1, p_2, \dots, p_m$$ là các số nguyên tố đôi một phân biệt và $$k_1, k_2, \dots, k_m$$ là các số tự nhiên khác 0.

Khi đó số ước dương của $$n$$ được cho bởi công thức $$\sigma(n) = (k_1 + 1)(k_2 + 1)\dots(k_m + 1)$$.

**Chứng minh.** Ước dương của $$n$$ có dạng $$p_1^{l_1} p_2^{l_2} \dots p_m^{l_m}$$ với $$0 \le l_i \le k_i$$ với mỗi $$i = 1, 2, \dots, m$$.

Với mỗi $$i = 1, 2, \dots, m$$ thì $$l_i \in \{0;\ 1;\ 2;\ \dots;\ k_i\}$$ nên có đúng $$k_i + 1$$ cách chọn $$l_i$$. Theo quy tắc nhân, có đúng $$(k_1 + 1)(k_2 + 1)\dots(k_m + 1)$$ cách chọn bộ $$(l_1, l_2, \dots, l_m)$$ và mỗi cách chọn sẽ sinh ra một ước dương. Do đó số ước dương của $$n$$ là $$\sigma(n) = (k_1 + 1)(k_2 + 1)\dots(k_m + 1)$$.

Xét $$n \ge 11$$.

- Nếu $$n$$ là số lẻ và nếu $$n(n + 2)(n + 4)$$ có ít nhất 4 ước nguyên tố phân biệt thì số ước của nó không nhỏ hơn $$(1 + 1)(1 + 1)(1 + 1)(1 + 1) = 16$$ ước dương. Do đó $$n(n + 2)(n + 4)$$ có ít hơn 4 ước nguyên tố phân biệt.

  Vì $$(n, n + 2) = (n, n + 4) = (n + 2, n + 4) = 1$$ nên $$n(n + 2)(n + 4)$$ có đúng 3 ước nguyên tố phân biệt. Trong ba số $$n,\ n + 2,\ n + 4$$ có ít nhất một số chia hết cho 3 nên số đó phải có dạng $$3^t,\ t \ge 3$$. Suy ra $$n(n + 2)(n + 4)$$ có ít nhất $$(1 + 1)(1 + 1)(3 + 1) = 16$$ ước dương. Như vậy $$n$$ lẻ không thỏa mãn.

- Nếu $$n$$ là số chẵn, viết $$n = 2k$$ ($$k \in \mathbb{N}^*$$) và ta có $$n(n + 2)(n + 4) = 8k(k + 1)(k + 2)$$. Có ít nhất một trong $$k,\ k + 1,\ k + 2$$ là số chẵn. Suy ra tích này chia hết cho $$2^4$$. Nếu $$k$$ lẻ thì $$(k, k + 2) = 1$$ nên $$k(k + 2)$$ có ít nhất hai ước nguyên tố lẻ phân biệt. Suy ra $$n(n + 2)(n + 4)$$ có ít nhất $$(4 + 1)(1 + 1)(1 + 1) = 20$$ ước dương. Nếu $$k$$ chẵn thì $$k = 2m$$ và khi đó $$n(n + 2)(n + 4) = 2^5 m(m + 1)(2m + 1)$$. Chú ý $$m(m + 1)$$ chia hết cho 2 nên $$n(n + 2)(n + 4)$$ chia hết cho $$2^6$$. Trong ba số $$m,\ m + 1,\ 2m + 1$$ có hai số lẻ đồng thời $$(m, 2m + 1) = (m + 1, 2m + 1) = 1$$ nên tích $$m(m + 1)(2m + 1)$$ có ít nhất hai ước nguyên tố lẻ. Do đó $$n(n + 2)(n + 4)$$ có ít nhất $$(6 + 1)(1 + 1)(1 + 1) = 28$$ ước dương.

Vậy ta không có nghiệm với $$n \ge 11$$. Sau khi tính toán ta thấy các giá trị của $$n$$ thỏa mãn điều kiện là $$n \in \{1;\ 2;\ 3;\ 4;\ 5;\ 7;\ 9\}$$.

## Bài 3

1) Vì bất đẳng thức đúng với mọi $$a, b, c, d \ge -1$$ nên ta có thể chọn $$a = b = c = d = -1$$ thì suy ra được $$k \ge \frac{3}{4}$$.

Còn nếu chọn $$a = b = c = d = \frac{1}{2}$$ thì $$k \le \frac{3}{4}$$.

Từ đó $$k = \frac{3}{4}$$.

Ta kiểm tra $$k = \frac{3}{4}$$ thì bất đẳng thức đúng.

Thật vậy, với mọi $$a, b, c, d \ge -1$$ ta luôn có

$$
(a + 1)(2a - 1)^2 \ge 0 \text{ hay } a^3 + \frac{1}{4} \ge \frac{3}{4}a.
$$

Cộng theo vế bất đẳng thức trên với ba bất đẳng thức tương tự ta thu được

$$
a^3 + b^3 + c^3 + d^3 + 1 \ge \frac{3}{4}(a + b + c + d).
$$

**Nhận xét.** Suy đoán được $$(a + 1)(2a - 1)^2 \ge 0$$ dựa vào dấu đẳng thức xảy ra tại $$a = -1$$ và $$a = \frac{1}{2}$$. Thế thì phải tạo ra các thừa số $$a + 1$$ và $$2a - 1$$. Thừa số $$a + 1 \ge 0$$ nên để đảm bảo dấu thì phải dùng thừa số $$(2a - 1)^2$$.

2) Từ giả thiết ta có $$b + c = a(bc - 1)$$.

Do đó

$$
(ab - 1)(ca - 1) = a^2 bc - a(b + c) + 1 = a^2 bc - a^2(bc - 1) + 1 = a^2 + 1.
$$

Lại có $$a = \frac{b + c}{bc - 1}$$ nên $$a^2 \ge \frac{4bc}{(bc - 1)^2}$$, suy ra $$a^2 + 1 \ge \frac{(bc + 1)^2}{(bc - 1)^2}$$.

Do đó $$F = (a^2 + 1)(bc + 1) \ge \frac{(bc + 1)^3}{(bc - 1)^2}$$.

Đặt $$t = bc - 1 > 0$$ thì

$$
F \ge \frac{(t + 2)^3}{t^2} = \frac{\left(\frac{t}{2} + \frac{t}{2} + 2\right)^3}{t^2} \ge \frac{\left(3\sqrt[3]{\frac{t}{2} \cdot \frac{t}{2} \cdot 2}\right)^3}{t^2} = \frac{27}{2}.
$$

Dấu đẳng thức xảy ra khi $$a = \frac{\sqrt{5}}{2},\ b = c = \sqrt{5}$$.

Vậy giá trị nhỏ nhất của $$F$$ là $$\frac{27}{2}$$.

## Bài 4

a) Vì $$DG$$ là đường kính của đường tròn $$(I)$$ nên $$\widehat{DFG} = 90^\circ$$.

Kết hợp với tam giác $$FBD$$ cân tại $$B$$ và $$AN \parallel BC$$, ta thu được biến đổi góc

$$
\widehat{AFN} = 90^\circ - \widehat{BFD} = 90^\circ - \frac{180^\circ - \widehat{ABC}}{2} = \frac{\widehat{ABC}}{2} = \frac{1}{2}(180^\circ - \widehat{FAN}) = \frac{1}{2}(\widehat{AFN} + \widehat{ANF}).
$$

Từ đó thu được $$\widehat{AFN} = \widehat{ANF}$$, dẫn đến $$AN = AF = AE$$.

Các tam giác $$ANE$$ và $$CDE$$ cân và có $$\widehat{NAE} = \widehat{DCE}$$ nên chúng đồng dạng, kéo theo $$\widehat{AEN} = \widehat{CED} = 180^\circ - \widehat{AED}$$, suy ra ba điểm $$N, E, D$$ thẳng hàng.

<figure class="ttt-figure">
  <img src="/public/ttt/268/figures/cont-28-fig1.svg" alt="Hình vẽ Bài 4a và 4b" />
  <figcaption>Hình vẽ Bài 4a, 4b: Tam giác \(ABC\) với đường tròn nội tiếp \((I)\) và các điểm \(D, E, F, G, H, L, N\).</figcaption>
</figure>

b) Do $$\widehat{GFE} = \widehat{GDE}$$ nên các tam giác $$NEF$$ và $$NGD$$ đồng dạng. Mà $$NH, NI$$ là hai đường trung tuyến tương ứng của hai tam giác này nên các tam giác $$NEH$$ và $$NGI$$ đồng dạng, dẫn đến $$\widehat{NHE} = \widehat{NIG}$$.

Lại có $$ID^2 = IE^2 = IH \cdot IA$$, dẫn đến $$\frac{ID}{IH} = \frac{IA}{ID}$$, kéo theo các tam giác $$IDH$$ và $$IAD$$ đồng dạng nên $$\widehat{IHD} = \widehat{IDA}$$.

Từ đó ta thu được biến đổi góc

$$
\begin{aligned}
\widehat{DHN} + \widehat{DAL} &= (\widehat{IHD} + 90^\circ + \widehat{NHE}) + (\widehat{IAD} + \widehat{IAL}) \\
&= (\widehat{IDA} + 90^\circ + \widehat{NIG}) + (\widehat{IAD} + \widehat{IAL}) \\
&= 90^\circ + (\widehat{IDA} + \widehat{IAD} + \widehat{NIG}) + \widehat{IAL} \\
&= 90^\circ + (\widehat{AIG} + \widehat{NIG}) + \widehat{IAL} \\
&= 90^\circ + \widehat{AIL} + \widehat{IAL} = 180^\circ.
\end{aligned}
$$

c) Dựng đường kính $$FX$$ của đường tròn $$(I)$$. Gọi $$J$$ là giao điểm của $$BI$$ và $$EF$$, $$M$$ là giao điểm của $$DG$$ và $$EF$$.

Khi đó ta có một số kết quả quen thuộc sau:

- $$IQ \parallel CX$$.
- $$\widehat{BJC} = 90^\circ$$.

Chú ý rằng các tứ giác $$DEGF$$ và $$IEKF$$ nội tiếp nên ta có $$MD \cdot MG = ME \cdot MF = MI \cdot MK$$, dẫn đến $$\frac{MK}{MD} = \frac{MG}{MI}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/268/figures/cont-28-fig2.svg" alt="Hình vẽ Bài 4c" />
  <figcaption>Hình vẽ Bài 4c: Đường kính \(FX\), các điểm \(J, K, M, P, Q, S\) và tứ giác \(DIJS\).</figcaption>
</figure>

Hơn nữa, áp dụng định lí Thales cho $$PK \parallel DF$$ và $$FG \parallel IJ$$ ta thu được

$$
\frac{PK}{DF} = \frac{MK}{MD} = \frac{MG}{MI} = \frac{MF}{MJ} = \frac{FG}{IJ}, \text{ suy ra } KF \parallel DJ
$$

và $$\frac{PK}{XD} = \frac{PK}{FG} = \frac{DF}{IJ}$$.

Gọi $$S$$ là trực tâm của tam giác $$JDC$$. Khi đó, để ý rằng $$SD \perp FD,\ SC \perp FK,\ DC \perp DK$$, suy ra các tam giác $$SDC$$ và $$FDK$$ đồng dạng. Từ đó, kết hợp với tứ giác $$DIJS$$ là hình bình hành ta suy ra

$$
\frac{PK}{XD} = \frac{DF}{IJ} = \frac{DF}{SD} = \frac{DK}{DC},
$$

suy ra các tam giác $$PKD$$ và $$XDC$$ đồng dạng (c.g.c). Vì thế ta được $$\widehat{XCD} = \widehat{PDK} = 90^\circ - \widehat{PDC}$$, kéo theo $$CX \perp DP$$. Kết hợp với $$IQ \parallel CX$$ ta thu được $$IQ \perp DP$$.

## Bài 5

Ô trắng ta viết số 0, ô đen ta viết số 1. Gọi $$S$$ là số ô đen. Ta giải bài toán với bảng $$n \times n$$ và chứng minh $$S \ge \left\lceil \frac{n^2}{2} \right\rceil$$.

Với mỗi $$i = 1, 2, \dots, n$$, gọi $$r_i$$ là tổng các số được điền ở hàng $$i$$ và $$c_i$$ là tổng các số được điền ở cột $$i$$. Không mất tính tổng quát, giả sử $$r_1 = \min\{r_1, r_2, \dots, r_n, c_1, c_2, \dots, c_n\}$$.

Ta có

$$
S = c_1 + c_2 + \dots + c_n \ge (n - r_1) + (n - r_1) + \dots + (n - r_1) + r_1 + r_1 + \dots + r_1.
$$

Trong tổng trên có $$n - r_1$$ số hạng $$n - r_1$$ và $$r_1$$ số hạng $$r_1$$.

Như vậy $$S \ge (n - r_1)^2 + r_1^2 = n^2 - 2nr_1 + 2r_1^2$$.

Ta chứng minh $$n^2 - 2nr_1 + 2r_1^2 \ge \frac{n^2}{2}$$.

Thật vậy bất đẳng thức trên tương đương với $$(n - 2r_1)^2 \ge 0$$ luôn đúng.

Trở lại bài toán với $$n = 15$$ ta có $$S \ge \frac{15^2}{2}$$, kéo theo $$S \ge 113$$. Suy ra số ô trắng không vượt quá $$225 - 113 = 112$$.

Sau đây là ví dụ để dấu đẳng thức xảy ra:

<figure class="ttt-figure">
  <img src="/public/ttt/268/figures/cont-28-fig3.svg" alt="Bảng 15x15 gồm 113 số 1 và 112 số 0" />
  <figcaption>Bảng \(15 \times 15\) đạt dấu đẳng thức với 112 ô trắng (số 0) và 113 ô đen (số 1).</figcaption>
</figure>

Số ô trắng tối đa là 112 ô.
