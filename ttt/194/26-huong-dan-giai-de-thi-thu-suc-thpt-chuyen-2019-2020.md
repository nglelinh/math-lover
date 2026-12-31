---
layout: ttt_article
title: "Hướng dẫn giải đề thi thử sức trước kì thi THPT chuyên (Năm học 2019 - 2020)"
issue: "194"
order: 260
pages: "26-27"
section: "Thử sức trước kì thi"
author: "TTT"
---

*Năm học 2019 - 2020 — Môn thi: Toán (Đề đăng trên TTT2 số 192 + 193)*

**Bài 1.**

a) $$a + b + c + \sqrt{abc} = 4 \Leftrightarrow 4a + 4b + 4c + 4\sqrt{abc} = 16$$

$$
\begin{aligned}
\Rightarrow \sqrt{a(4 - b)(4 - c)} &= \sqrt{a(16 - 4b - 4c + bc)} \\
&= \sqrt{a(4a + 4b + 4c + 4\sqrt{abc} - 4b - 4c + bc)} \\
&= \sqrt{a(4a + 4\sqrt{abc} + bc)} \\
&= \sqrt{a(2\sqrt{a} + \sqrt{bc})^2} = \sqrt{a}(2\sqrt{a} + \sqrt{bc}) \\
&= 2a + \sqrt{abc}.
\end{aligned}
$$

Tương tự:

$$
\begin{aligned}
\sqrt{b(4 - c)(4 - a)} &= 2b + \sqrt{abc}, \\
\sqrt{c(4 - a)(4 - b)} &= 2c + \sqrt{abc}.
\end{aligned}
$$

$$\Rightarrow A = 2(a + b + c + \sqrt{abc}) + \sqrt{abc} = 8 + \sqrt{abc}$$.

b) Ta có

$$
\dfrac{1}{\sqrt{x}} - \dfrac{1}{\sqrt{y}} = \dfrac{1}{12\sqrt{14}} \Leftrightarrow \dfrac{1}{\sqrt{14x}} - \dfrac{1}{\sqrt{14y}} = \dfrac{1}{168}. \quad (1)
$$

$$
(1) \Leftrightarrow \dfrac{1}{14x} = \dfrac{1}{14y} + \dfrac{2}{168\sqrt{14y}} + \dfrac{1}{168^2}.
$$

Vì vậy $$\sqrt{14y}$$ là số hữu tỉ, lập luận tương tự ta được $$\sqrt{14x}$$ là số hữu tỉ.

Đặt $$x = 14a^2, y = 14b^2$$ ($$a, b \in \mathbb{N}^*$$) thay vào $$(1)$$ ta được

$$
\dfrac{1}{a} - \dfrac{1}{b} = \dfrac{1}{12} \Leftrightarrow a = \dfrac{12b}{b + 12} = 12 - \dfrac{144}{b + 12}.
$$

Do đó

$$
(b + 12) \mid 144 \Rightarrow b \in \{4, 6, 12, 24, 36, 60, 132\} \Rightarrow a \in \{3, 4, 6, 8, 9, 10, 11\}.
$$

Vậy có tất cả $$7$$ cặp $$(x; y)$$ thỏa mãn đề bài.

**Bài 2.**

a) Ta xét tích của năm số đã cho

$$
\begin{aligned}
T &= n(n^2 + 10)(n^2 - 2)(n^3 + 6)(n^3 + 36) \\
&= n(n^2 - 4 + 14)(n^2 - 9 + 7)(n^3 - 1 + 7)(n^3 + 1 + 35) \\
&= n(n^2 - 4)(n^2 - 9)(n^3 - 1)(n^3 + 1) + 7M, \quad (M \in \mathbb{Z}) \\
&= (n - 3)(n - 2)(n - 1)n(n + 1)(n + 2)(n + 3)N + 7M, \quad (N, M \in \mathbb{Z}).
\end{aligned}
$$

Từ đây ta thấy $$T$$ chia hết cho $$7$$ suy ra một trong năm số đã cho phải bằng $$7$$. Do $$n^2 + 10 > 7$$, $$n^3 + 36 > 7$$.

- **TH1.** $$n = 7$$ (thỏa mãn).
- **TH2.** $$n^3 + 6 = 7 \Rightarrow n = 1$$ (không thỏa mãn).
- **TH3.** $$n^2 - 2 = 7 \Rightarrow n = 3$$, khi đó $$n^3 + 6 = 33$$ không là số nguyên tố (loại).

Vậy $$n = 7$$.

b)

$$
\begin{aligned}
\begin{cases}
(m - 1)x + y = 2 \\
mx + y = m + 1
\end{cases}
&\Leftrightarrow \begin{cases}
y = 2 - (m - 1)x \\
mx + 2 - (m - 1)x = m + 1
\end{cases} \\
&\Leftrightarrow \begin{cases}
y = 2 - (m - 1)x \\
x = m - 1
\end{cases}
\Leftrightarrow \begin{cases}
y = -m^2 + 2m + 1 \\
x = m - 1.
\end{cases}
\end{aligned}
$$

Vậy với mọi $$m$$, hệ phương trình luôn có nghiệm duy nhất

$$
\begin{cases}
x = m - 1 \\
y = -m^2 + 2m + 1.
\end{cases}
$$

Ta có $$2x + y - 3 = 2(m - 1) - m^2 + 2m + 1 - 3 = -m^2 + 4m - 4 = -(m - 2)^2 \le 0$$.

**Bài 3.**

a) Điều kiện $$x \ge 2$$.

Phương trình đã cho tương đương với

$$
\begin{aligned}
(\sqrt{x + 6} - \sqrt{x - 2})(1 + \sqrt{x^2 + 4x - 12}) &= (\sqrt{x + 6} + \sqrt{x - 2})(\sqrt{x + 6} - \sqrt{x - 2}) \\
\Leftrightarrow 1 + \sqrt{x^2 + 4x - 12} &= \sqrt{x + 6} + \sqrt{x - 2}. \quad (1)
\end{aligned}
$$

(do $$\sqrt{x + 6} - \sqrt{x - 2} > 0$$).

Đặt $$\sqrt{x + 6} = a$$; $$\sqrt{x - 2} = b$$, ($$a \ge 2\sqrt{2}; b \ge 0$$).

Phương trình $$(1)$$ tương đương với

$$
1 + ab = a + b \Leftrightarrow (a - 1)(b - 1) = 0 \Leftrightarrow b - 1 = 0 \quad (\text{do } a - 1 > 0) \Leftrightarrow b = 1.
$$

Do đó $$\sqrt{x - 2} = 1 \Leftrightarrow x = 3$$.

Vậy phương trình có một nghiệm là $$x = 3$$.

b) Không giảm tổng quát giả sử $$MA = \sqrt{3}$$, $$MB = \sqrt{2}$$ và $$MC = 2\sqrt{2}$$.

<figure class="ttt-figure"><img src="/public/ttt/194/figures/26-huong-dan-giai-de-thi-thu-suc-thpt-chuyen-2019-2020-fig1.svg" alt="Hình vẽ tam giác vuông cân ABC, điểm M bên trong và điểm N sao cho tam giác AMN vuông cân"><figcaption>Hình minh họa Bài 3b.</figcaption></figure>

Dựng tam giác vuông cân $$AMN$$ sao cho $$M, N$$ nằm về khác phía đối với $$AB$$.

Ta có $$\triangle ABN = \triangle ACM$$ (c.g.c).

Suy ra $$BN = CM = 2\sqrt{2}$$, $$\widehat{CMA} = \widehat{ANB}$$.

Do $$AM = AN = \sqrt{3} \Rightarrow MN = AM\sqrt{2} = \sqrt{6}$$.

Xét tam giác $$BMN$$ có

$$
MB^2 + MN^2 = 8 = BN^2 \Rightarrow \triangle BMN \text{ vuông tại } M \Rightarrow \widehat{AMB} = \widehat{AMN} + \widehat{NBM} = 135^\circ.
$$

Trong tam giác $$BMN$$ có $$BN = 2BM \Rightarrow \widehat{MNB} = 30^\circ$$

$$
\begin{aligned}
\Rightarrow \widehat{CMA} &= \widehat{BNA} = \widehat{BNM} + \widehat{MNA} = 75^\circ. \\
\Rightarrow \widehat{BMC} &= 360^\circ - \widehat{AMB} - \widehat{CMA} = 150^\circ.
\end{aligned}
$$

**Bài 4.**

a) Từ giả thiết

$$
\triangle AMN \sim \triangle ABC \Rightarrow \dfrac{AM}{AB} = \dfrac{AN}{AC}. \quad (1)
$$

$$
\widehat{MAN} = \widehat{BAC} \Rightarrow \widehat{BAM} = \widehat{CAN}. \quad (2)
$$

<figure class="ttt-figure"><img src="/public/ttt/194/figures/26-huong-dan-giai-de-thi-thu-suc-thpt-chuyen-2019-2020-fig2.svg" alt="Hình bình hành ABCD có tâm O, điểm M trên BD và điểm N trên CD"><figcaption>Hình minh họa Bài 4a.</figcaption></figure>

Từ $$(1)$$ và $$(2)$$ suy ra

$$
\triangle BAM \sim \triangle CAN \Rightarrow \dfrac{AM}{AN} = \dfrac{AB}{AC} = \dfrac{BM}{CN}. \quad (3)
$$

Vì $$\widehat{ABM} = \widehat{ACN}$$ nên $$\triangle OAB$$ cân tại $$O$$

$$
\Rightarrow OA = OB \Rightarrow AC = BD \Rightarrow ABCD \text{ là hình chữ nhật.}
$$

Theo giả thiết $$BM = \dfrac{1}{4}BD = \dfrac{1}{4}AC$$ và $$CN = \dfrac{1}{2}AB$$.

Thay vào $$(3)$$ ta được

$$
\dfrac{AB}{AC} = \dfrac{BM}{CN} \Leftrightarrow \dfrac{AB}{AC} = \dfrac{AC}{2AB} \Leftrightarrow 2AB^2 = AC^2 = AB^2 + BC^2.
$$

Từ đó $$AB = BC$$ nên $$ABCD$$ là hình vuông.

b) Ta có bổ đề sau: Cho $$\triangle ABC$$ có $$BC = a, CA = b, AB = c$$; $$\widehat{BAC} < 90^\circ$$.

Khi đó $$a^2 = b^2 + c^2 - 2bc\cos\widehat{BAC}$$.

<figure class="ttt-figure"><img src="/public/ttt/194/figures/26-huong-dan-giai-de-thi-thu-suc-thpt-chuyen-2019-2020-fig3.svg" alt="Tam giác ABC có các cạnh a, b, c và đường cao BH vuông góc với AC"><figcaption>Hình minh họa bổ đề Bài 4b.</figcaption></figure>

Thật vậy, kẻ $$BH \perp AC$$ ta có

$$
\begin{aligned}
BC^2 &= BH^2 + CH^2 = BH^2 + (AC - AH)^2 \\
&\Leftrightarrow BC^2 = BH^2 + AH^2 + AC^2 - 2AC \cdot AH \\
&= AC^2 + AB^2 - 2AC \cdot AB \cdot \cos\widehat{BAC} \\
&\Leftrightarrow a^2 = b^2 + c^2 - 2bc\cos\widehat{BAC}.
\end{aligned}
$$

<figure class="ttt-figure"><img src="/public/ttt/194/figures/26-huong-dan-giai-de-thi-thu-suc-thpt-chuyen-2019-2020-fig4.svg" alt="Tam giác ABC với hai điểm M, N nằm trên cạnh BC và các đoạn thẳng AM, AN"><figcaption>Hình minh họa Bài 4b.</figcaption></figure>

Áp dụng bổ đề trên ta có

$$
MN^2 = AM^2 + AN^2 - 2AM \cdot AN \cdot \cos\widehat{MAN}. \quad (1)
$$

Mặt khác

$$
\begin{aligned}
AM^2 &= BM^2 + AB^2 - 2 \cdot BM \cdot AB \cdot \cos 45^\circ = BM^2 + AB^2 - \sqrt{2} \cdot BM \cdot AB \\
AN^2 &= CN^2 + AC^2 - 2 \cdot CN \cdot AC \cdot \cos 45^\circ = CN^2 + AC^2 - \sqrt{2} \cdot CN \cdot AC.
\end{aligned}
$$

Thay vào $$(1)$$ ta có

$$
\cos\widehat{MAN} = \dfrac{2AB^2 - \sqrt{2} \cdot AB \cdot BM - \sqrt{2} \cdot AC \cdot CN}{2 \cdot AM \cdot AN}. \quad (2)
$$

$$
S_{\triangle AMN} = S_{\triangle ABC} - S_{\triangle ABM} - S_{\triangle ACN} = \dfrac{2AB^2 - AB \cdot MB \cdot \sqrt{2} - AC \cdot CN \cdot \sqrt{2}}{4}. \quad (3)
$$

$$
S_{\triangle AMN} = \dfrac{AM \cdot AN \cdot \sin\widehat{MAN}}{2}. \quad (4)
$$

Từ $$(3)$$ và $$(4)$$ suy ra

$$
\sin\widehat{MAN} = \dfrac{2AB^2 - \sqrt{2} \cdot AB \cdot BM - \sqrt{2} \cdot AC \cdot CN}{2 \cdot AM \cdot AN}. \quad (5)
$$

Từ $$(2)$$ và $$(5) \Rightarrow \tan\widehat{MAN} = 1 \Rightarrow \widehat{MAN} = 45^\circ$$.

*(Xem tiếp trang 21)*

*(Tiếp theo trang 27 — đăng trên trang 21)*

**Bài 5.** a) Yêu cầu bài toán tương đương với

$$\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} + 2(ab + bc + ca) \ge a^2 + b^2 + c^2 + 2(ab + bc + ca)$$

$$\Leftrightarrow \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} + 2(ab + bc + ca) \ge 9.$$

Áp dụng bất đẳng thức AM-GM vào vế trái ta được

$$\begin{aligned}
\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} + 2(ab + bc + ca)
&\ge \frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca} + 2(ab + bc + ca) \\
&= \frac{3}{abc} + (ab + bc + ca) + (ab + bc + ca) \\
&\ge 3\sqrt[3]{\frac{3}{abc}(ab + bc + ca)(ab + bc + ca)} \\
&\ge 3\sqrt[3]{\frac{3}{abc} \cdot 3abc(a + b + c)} = 9.
\end{aligned}$$

Đẳng thức xảy ra khi $$a = b = c = 1$$.

b) Rõ ràng sau mỗi bước thực hiện tổng các số trên đường tròn tăng gấp đôi.

Suy ra sau 100 bước, tổng của 25 số nhận được là $$2^{100}\left[12 \cdot 1 + 13 \cdot (-1)\right] = -2^{100}$$.

Do đó trong 25 số này có một số có giá trị không vượt quá $$\frac{-2^{100}}{25}$$.

Ta có

$$\begin{aligned}
\frac{-2^{100}}{25} < -10^{28}
&\Leftrightarrow 25 \cdot 10^{28} < 2^{100} \\
&\Leftrightarrow 5^2 \cdot 2^{28} \cdot 5^{28} < 2^{100} \\
&\Leftrightarrow 5^{30} < 2^{72} \Leftrightarrow (5^5)^6 < (2^{12})^6 \\
&\Leftrightarrow 5^5 < 2^{12} \Leftrightarrow 3125 < 4096. \text{ (luôn đúng)}
\end{aligned}$$
