---
layout: ttt_article
title: "Hướng dẫn giải đề thi thử vào 10 Trường THPT chuyên KHTN-ĐHQGHN năm học 2019 - 2020"
issue: "209-210"
section: "Đề thi"
author: "Ban biên tập Toán Tuổi thơ"
pages: "27-28"
order: 270
---

**Năm học 2019 - 2020 — Môn thi: Toán** *(Đề đăng trên TTT2 số 208)*

**Bài 1.**

1) Hệ đã cho tương đương với

$$
\begin{cases}
(2x + y)(3x + 2y) = 15 \\
(2x + y)(6 + xy) = 15.
\end{cases}
$$

Suy ra $$3x + 2y = 6 + xy \Leftrightarrow (x - 2)(y - 3) = 0$$.

- Với $$x = 2$$ ta có $$(y + 4)(2y + 6) = 15 \Leftrightarrow 2y^2 + 14y + 9 = 0 \Leftrightarrow y = \frac{-7 \pm \sqrt{31}}{2}$$.
- Với $$y = 3$$ ta có $$(2x + 3)(3x + 6) = 15 \Leftrightarrow 2x^2 + 7x + 1 = 0 \Leftrightarrow x = \frac{-7 \pm \sqrt{41}}{4}$$.

Vậy hệ có nghiệm

$$
(x, y) = \left(2; \frac{-7 \pm \sqrt{31}}{2}\right), \quad \left(\frac{-7 \pm \sqrt{41}}{4}; 3\right).
$$

2) Đặt $$x = \frac{2a + b}{a - b}, y = \frac{2b + c}{b - c}, z = \frac{2c + a}{c - a}$$.

Đẳng thức cần chứng minh tương đương với $$x + y + z = 3 + xy + yz + zx$$.

Ta có

$$
x + 1 = \frac{3a}{a - b}, \quad x - 2 = \frac{3b}{a - b},
$$

$$
y + 1 = \frac{3b}{b - c}, \quad y - 2 = \frac{3c}{b - c},
$$

$$
z + 1 = \frac{3c}{c - a}, \quad z - 2 = \frac{3a}{c - a}.
$$

Suy ra

$$
(x + 1)(y + 1)(z + 1) = (x - 2)(y - 2)(z - 2)
$$

$$
\Leftrightarrow 3(xy + yz + zx) + 1 = 3(x + y + z) - 8 \Leftrightarrow x + y + z = 3 + xy + yz + zx \text{ (đpcm)}.
$$

**Bài 2.**

1) Ta có

$$
(\overline{ab})^2 = (10a + b)^2 = 100a^2 + 20ab + b^2
$$

Có chữ số tận cùng là chữ số tận cùng của $$b^2$$. Để có chữ số tận cùng là $$b$$ thì $$b = 5$$ hoặc $$b = 6$$.

- Với $$b = 5$$ ta có $$(\overline{a5})^2 = 100a^2 + 100a + 25$$ có hai chữ số tận cùng là $$25$$ nên $$a = 2$$ và thu được $$\overline{ab} = 25$$.
- Với $$b = 6$$ ta có $$(\overline{a6})^2 = 100a^2 + 120a + 36$$ có hai chữ số tận cùng là hai chữ số tận cùng của $$20a + 36$$. Thử với $$a = 1, 2, \dots, 9$$ thu được $$a = 7$$ khi đó $$7 \cdot 20 + 36 = 176$$ có hai chữ số tận cùng là $$76$$ và thu được $$\overline{ab} = 76$$.

2) Ta có

$$
(p - a)(p - b)(p - c) = \sqrt{(p - a)(p - b)}\sqrt{(p - b)(p - c)}\sqrt{(p - c)(p - a)} \le \frac{c}{2} \cdot \frac{a}{2} \cdot \frac{b}{2}
$$

$$
\Rightarrow M \ge 3\sqrt[3]{\frac{abc}{(p - a)(p - b)(p - c)}} \ge 3\sqrt[3]{8} = 6.
$$

Vậy $$M_{\min} = 6$$ khi $$a = b = c$$.

**Bài 3.**

<figure class="ttt-figure">
  <img src="/public/ttt/209-210/figures/huong-dan-giai-de-thi-thu-vao-10-chuyen-khtn-dhqghn-2019-2020-fig1.svg" alt="Hai đường tròn (K) và (L) tiếp xúc ngoài tại P, tiếp tuyến chung AB cắt KL tại T, đường tròn (J) tiếp xúc (K), (L), AB tại M, N, C" />
  <figcaption>Hình vẽ minh họa lời giải Bài 3</figcaption>
</figure>

1) Ta thấy $$KA \parallel LB$$ do cùng vuông góc với $$AB$$ nên

$$
\widehat{APK} + \widehat{LPB} = \frac{180^\circ - \widehat{PKA}}{2} + \frac{180^\circ - \widehat{PLB}}{2} = 180^\circ - \frac{\widehat{PKA} + \widehat{PLB}}{2} = 90^\circ
$$

$$\Rightarrow PB \perp PA$$.

2) Tương tự câu 1) thì $$\widehat{CMA} = \widehat{CNB} = 90^\circ$$.

Do đó $$\widehat{MNB} = 90^\circ + \widehat{CNM} = 90^\circ + \widehat{MCA} = 90^\circ + (90^\circ - \widehat{MAC}) = 180^\circ - \widehat{MAC}$$.

Từ đó suy ra bốn điểm $$A, M, N, B$$ cùng nằm trên một đường tròn.

3) Gọi $$T$$ là giao điểm của $$AB$$ và $$KL$$.

Dễ thấy

$$
\frac{MK}{MJ} \cdot \frac{NJ}{NL} \cdot \frac{TL}{TK} = \frac{MK}{MJ} \cdot \frac{NJ}{NL} \cdot \frac{LB}{KA} = \frac{MK}{KA} \cdot \frac{NJ}{MJ} \cdot \frac{LB}{NL} = 1.
$$

Theo định lí Menelaus trong tam giác $$KJL$$ thì $$M, N, T$$ thẳng hàng.

Mặt khác $$\widehat{LPB} = 90^\circ - \widehat{APK} = 90^\circ - \widehat{PAK} = \widehat{PAB}$$ nên $$PT$$ tiếp xúc với đường tròn $$(PAB)$$.

Từ đó ta có $$TP^2 = TA \cdot TB = TM \cdot TN = TC^2$$ hay $$TP = TC$$.

Suy ra $$\widehat{TCP} = \widehat{TPC} = \widehat{LSP}$$ nên $$LS \parallel AB$$.

**Bài 4.** Với $$a, b, c > 0$$ và $$ab + bc + ca = 1$$ nên bất đẳng thức cần chứng minh tương đương với

$$
\frac{a^2 + b^2 + c^2}{ab + bc + ca} + \frac{8abc}{(a + b)(b + c)(c + a)} \ge 2.
$$

Không mất tính tổng quát, giả sử $$c = \min\{a, b, c\}$$. Ta có

$$
\frac{a^2 + b^2 + c^2}{ab + bc + ca} = 1 + \frac{a^2 + b^2 + c^2 - ab - bc - ca}{ab + bc + ca} \ge 1 + \frac{a^2 + b^2 + c^2 - ab - bc - ca}{ab + bc + ca + c^2} = \frac{a^2 + b^2 + 2c^2}{(c + a)(c + b)}.
$$

Ta cần chứng minh

$$
\frac{a^2 + b^2 + 2c^2}{(c + a)(c + b)} + \frac{8abc}{(a + b)(b + c)(c + a)} \ge 2
$$

$$
\Leftrightarrow (a^2 + b^2 + 2c^2)(a + b) + 8abc \ge 2(a + b)(b + c)(c + a)
$$

$$
\Leftrightarrow (a^2 + b^2)(a + b) + 2c^2(a + b) + 8abc \ge 2a^2(b + c) + 2b^2(c + a) + 2c^2(a + b) + 4abc
$$

$$
\Leftrightarrow (a^2 + b^2)(a + b) + 4abc \ge 2ab(a + b) + 2c(a^2 + b^2)
$$

$$
\Leftrightarrow (a + b)(a - b)^2 \ge 2c(a - b)^2 \Leftrightarrow (a - b)^2(a + b - 2c) \ge 0
$$

(đúng vì $$a \ge c, b \ge c$$).
