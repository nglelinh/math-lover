---
layout: ttt_article
title: "Sử dụng các công thức về diện tích tam giác để giải toán hình học"
slug: "50-su-dung-cac-cong-thuc-ve-dien-tich-tam-giac-de-giai-toan-hinh-hoc"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "Phạm Đức Quang (GV. THCS Lê Danh Phương, Hưng Hà, Thái Bình)"
issue: "168-169"
month: 2
year: 2017
magazine_pages: "50–52"
lang: vi
permalink: /ttt/168-169/50-su-dung-cac-cong-thuc-ve-dien-tich-tam-giac-de-giai-toan-hinh-hoc/
---

*Sử dụng các công thức tính diện tích tam giác có thể giải được nhiều dạng toán hình học và cho lời giải khá ngắn gọn. Bài viết này chúng tôi xin giới thiệu một số dạng toán dùng công thức diện tích để giải toán hình học.*

## 1. Các công thức thường dùng để tính diện tích tam giác

Cho $$\triangle ABC$$ đặt $$BC = a$$, $$AC = b$$, $$AB = c$$, $$p = \dfrac{a + b + c}{2}$$, $$h_a, h_b, h_c$$ lần lượt là các đường cao tương ứng với các cạnh có độ dài $$a, b, c$$. Gọi $$R, r$$ lần lượt là bán kính đường tròn ngoại tiếp và nội tiếp $$\triangle ABC$$, $$S$$ là diện tích $$\triangle ABC$$.

<figure class="ttt-figure"><img src="/public/ttt/168-169/figures/50-su-dung-cac-cong-thuc-ve-dien-tich-tam-giac-de-giai-toan-hinh-hoc-fig1.svg" alt="Tam giác ABC với ba cạnh BC = a, AC = b, AB = c"><figcaption>Tam giác \(ABC\) với độ dài ba cạnh \(a, b, c\).</figcaption></figure>

Các công thức thường dùng để tính diện tích tam giác:

$$S = \frac{ah_a}{2} = \frac{bh_b}{2} = \frac{ch_c}{2};$$

$$S = \frac{ab\sin C}{2} = \frac{bc\sin A}{2} = \frac{ac\sin B}{2};$$

$$S = pr; \qquad S = \frac{abc}{4R}; \qquad S = \sqrt{p(p - a)(p - b)(p - c)}.$$

## 2. Một số dạng toán áp dụng công thức tính diện tích tam giác

*Để chứng minh các bất đẳng thức hình học chúng ta có thể sử dụng các công thức tính diện tích để đưa về các bất đẳng thức đại số rồi sau đó đi chứng minh các bất đẳng thức đại số đó.*

**Bài toán 1.** Chứng minh rằng $$R \ge 2r$$. $$(1)$$

**Lời giải.** Ta có

$$S = \frac{abc}{4R} = pr = \sqrt{p(p - a)(p - b)(p - c)}$$

$$\Rightarrow \begin{cases} R = \dfrac{abc}{4\sqrt{p(p - a)(p - b)(p - c)}} \\[10pt] r = \dfrac{\sqrt{p(p - a)(p - b)(p - c)}}{p} = \sqrt{\dfrac{(p - a)(p - b)(p - c)}{p}}. \end{cases}$$

Do đó

$$(1) \Leftrightarrow \frac{abc}{4\sqrt{p(p - a)(p - b)(p - c)}} \ge 2\sqrt{\frac{(p - a)(p - b)(p - c)}{p}} \Leftrightarrow abc \ge 8(p - a)(p - b)(p - c). \quad (2)$$

Áp dụng bất đẳng thức AM–GM ta có

$$(p - a)(p - b) \le \left(\frac{p - a + p - b}{2}\right)^2 = \left(\frac{2p - a - b}{2}\right)^2 = \frac{c^2}{4}.$$

Tương tự $$(p - b)(p - c) \le \dfrac{a^2}{4}$$, $$(p - a)(p - c) \le \dfrac{b^2}{4}$$.

Suy ra

$$(p - a)(p - b)(p - c) \le \frac{abc}{8} \Leftrightarrow abc \ge 8(p - a)(p - b)(p - c).$$

Suy ra $$(2)$$ đúng, tức là $$R \ge 2r$$.

Dấu bằng xảy ra khi $$a = b = c$$ hay $$\triangle ABC$$ là tam giác đều.

**Bài toán 2.** Cho $$\triangle ABC$$ có diện tích bằng $$1$$. Chứng minh rằng $$\dfrac{2}{R} + \dfrac{3}{r} \ge 4\sqrt[4]{27}$$.

**Lời giải.** Ta có

$$S = \frac{abc}{4R} = pr \Rightarrow \begin{cases} \dfrac{1}{R} = \dfrac{4S}{abc} \\[8pt] \dfrac{1}{r} = \dfrac{p}{S} = \dfrac{a + b + c}{2S}. \end{cases}$$

Vì $$S = 1$$ nên

$$\frac{2}{R} + \frac{3}{r} = \frac{8S}{abc} + \frac{3(a + b + c)}{2S} = \frac{8}{abc} + \frac{3(a + b + c)}{2}.$$

Áp dụng bất đẳng thức AM–GM ta có

$$\frac{2}{R} + \frac{3}{r} = \frac{8}{abc} + \frac{3a}{2} + \frac{3b}{2} + \frac{3c}{2} \ge 4\sqrt[4]{\frac{8}{abc} \cdot \frac{3a}{2} \cdot \frac{3b}{2} \cdot \frac{3c}{2}} = 4\sqrt[4]{27}.$$

Dấu bằng xảy ra khi $$\triangle ABC$$ là tam giác đều.

**Bài toán 3.** Chứng minh rằng

$$\frac{a^3 + b^3 + c^3}{abc} \ge 4 - \frac{2r}{R}.$$

**Lời giải.** Ta có

$$R = \frac{abc}{4\sqrt{p(p - a)(p - b)(p - c)}}, \quad r = \sqrt{\frac{(p - a)(p - b)(p - c)}{p}}$$

$$\Rightarrow \frac{2r}{R} = \frac{2\sqrt{\dfrac{(p - a)(p - b)(p - c)}{p}}}{\dfrac{abc}{4\sqrt{p(p - a)(p - b)(p - c)}}} = \frac{8(p - a)(p - b)(p - c)}{abc} = \frac{(b + c - a)(a + c - b)(a + b - c)}{abc}.$$

Ta phải chứng minh

$$\begin{aligned}
\frac{a^3 + b^3 + c^3}{abc} &\ge 4 - \frac{(b + c - a)(a + c - b)(a + b - c)}{abc} \\
\Leftrightarrow a^3 + b^3 + c^3 &\ge 4abc - (b + c - a)(a + c - b)(a + b - c) \\
\Leftrightarrow a^3 + b^3 + c^3 &\ge 4abc - a^2b - ab^2 - b^2c - bc^2 - a^2c - ac^2 + a^3 + b^3 + c^3 + 2abc \\
\Leftrightarrow a^2b + ab^2 + b^2c + bc^2 + a^2c + ac^2 - 6abc &\ge 0 \\
\Leftrightarrow b(a - c)^2 + a(b - c)^2 + c(a - b)^2 &\ge 0. \quad (1)
\end{aligned}$$

Vì $$(1)$$ luôn đúng nên ta có đpcm. Dấu bằng xảy ra khi $$\triangle ABC$$ là tam giác đều.

**Bài toán 4.** Cho $$\triangle ABC$$ ngoại tiếp đường tròn $$(I)$$. Chứng minh rằng

$$\frac{IA^2}{bc} + \frac{IB^2}{ac} + \frac{IC^2}{ba} = 1.$$

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/168-169/figures/50-su-dung-cac-cong-thuc-ve-dien-tich-tam-giac-de-giai-toan-hinh-hoc-fig2.svg" alt="Tam giác ABC ngoại tiếp đường tròn (I), hạ IM vuông góc AB, IN vuông góc AC"><figcaption>Minh họa Bài toán 4: đường tròn nội tiếp \((I)\) tiếp xúc \(AB, AC\) tại \(M, N\).</figcaption></figure>

Hạ $$IM \perp AB$$, $$IN \perp AC$$ suy ra $$IM = r$$, $$MA = p - a$$.

Theo định lí Pythagoras ta có

$$\begin{aligned}
IA^2 &= IM^2 + AM^2 = r^2 + (p - a)^2 = \frac{p(p - a)(p - b)(p - c)}{p^2} + (p - a)^2 \\
&= \frac{p - a}{p}\left[(p - b)(p - c) + p(p - a)\right] \\
&= \frac{p - a}{p}\left[2p^2 - (a + b + c)p + bc\right] = \frac{p - a}{p}bc \\
\Rightarrow \frac{IA^2}{bc} &= \frac{p - a}{p}.
\end{aligned}$$

Tương tự $$\dfrac{IB^2}{ac} = \dfrac{p - b}{p}$$, $$\dfrac{IC^2}{ab} = \dfrac{p - c}{p}$$.

Suy ra

$$\frac{IA^2}{bc} + \frac{IB^2}{ac} + \frac{IC^2}{ba} = \frac{p - a}{p} + \frac{p - b}{p} + \frac{p - c}{p} = \frac{3p - (a + b + c)}{p} = \frac{3p - 2p}{p} = 1.$$

**Bài toán 5.** Cho $$\triangle ABC$$ có các đường phân giác trong cắt nhau tại $$I$$ và cắt đường tròn ngoại tiếp $$\triangle ABC$$ thứ tự tại $$A_1, B_1, C_1$$. Gọi $$S$$ và $$S_1$$ thứ tự là diện tích $$\triangle ABC$$ và $$\triangle A_1B_1C_1$$. Chứng minh rằng

$$\frac{S}{S_1} = \frac{IA \cdot IB \cdot IC}{IA_1 \cdot IB_1 \cdot IC_1}.$$

**Lời giải.** Gọi $$R$$ là bán kính đường tròn ngoại tiếp $$\triangle ABC$$. Ta có

$$\frac{S}{S_1} = \frac{\dfrac{AB \cdot AC \cdot BC}{4R}}{\dfrac{A_1B_1 \cdot A_1C_1 \cdot B_1C_1}{4R}} = \frac{AB \cdot AC \cdot BC}{A_1B_1 \cdot A_1C_1 \cdot B_1C_1}. \quad (1)$$

<figure class="ttt-figure"><img src="/public/ttt/168-169/figures/50-su-dung-cac-cong-thuc-ve-dien-tich-tam-giac-de-giai-toan-hinh-hoc-fig3.svg" alt="Tam giác ABC nội tiếp đường tròn (O), các đường phân giác cắt nhau tại I và cắt (O) tại A1, B1, C1"><figcaption>Minh họa Bài toán 5: các phân giác trong của \(\triangle ABC\) cắt \((O)\) tại \(A_1, B_1, C_1\).</figcaption></figure>

Mặt khác $$\triangle IAB \sim \triangle IB_1A_1$$ nên $$\dfrac{BA}{A_1B_1} = \dfrac{IA}{IB_1}$$.

Tương tự $$\dfrac{AC}{A_1C_1} = \dfrac{IC}{IA_1}$$, $$\dfrac{BC}{B_1C_1} = \dfrac{IB}{IC_1}$$.

Thay vào $$(1)$$ ta được

$$\frac{S}{S_1} = \frac{IA \cdot IB \cdot IC}{IA_1 \cdot IB_1 \cdot IC_1}.$$

**Bài toán 6.** Tìm tất cả các tam giác vuông mà độ dài các cạnh là các số nguyên dương và số đo chu vi bằng số đo diện tích.

**Lời giải.** Giả sử $$\triangle ABC$$ vuông tại $$A$$ ta có

$$S = a + b + c \Leftrightarrow \frac{bc}{2} = a + b + c \Leftrightarrow bc = 2(a + b + c). \quad (1)$$

Theo định lí Pythagoras ta có

$$\begin{aligned}
a^2 = b^2 + c^2 &\Leftrightarrow a^2 = (b + c)^2 - 2bc \\
&\Leftrightarrow a^2 - (b + c)^2 = -2bc = -4(a + b + c) \\
&\Leftrightarrow (a - b - c)(a + b + c) = -4(a + b + c) \\
&\Leftrightarrow a - b - c = -4. \quad (2)
\end{aligned}$$

Từ $$(1)$$ và $$(2)$$ ta có

$$\begin{cases} bc = 2(2a + 4) \\ b + c = a + 4 \end{cases} \Leftrightarrow \begin{cases} bc = 4a + 8 \\ 4b + 4c = 4a + 16 \end{cases}$$

$$\Rightarrow 4b + 4c - bc = 8 \Leftrightarrow (b - 4)(c - 4) = 8. \quad (3)$$

Giả sử $$b \ge c > 0$$ thì $$b - 4 \ge c - 4 > -4$$, từ đó ta có:

| Giá trị | Trường hợp 1 | Trường hợp 2 |
| --- | :---: | :---: |
| $$b - 4$$ | $$4$$ | $$8$$ |
| $$c - 4$$ | $$2$$ | $$1$$ |
| $$b$$ | $$8$$ | $$12$$ |
| $$c$$ | $$6$$ | $$5$$ |
| $$a$$ | $$10$$ | $$13$$ |

Vậy độ dài các cạnh của $$\triangle ABC$$ là $$6, 8$$ và $$10$$ hoặc $$5, 12$$ và $$13$$.

**Bài toán 7.** Cho $$\triangle ABC$$ nội tiếp đường tròn $$(O)$$ đường kính $$6{,}25\text{ cm}$$ với độ dài các cạnh là số nguyên. Tìm độ dài các cạnh của $$\triangle ABC$$.

**Lời giải.** Vì $$\triangle ABC$$ nội tiếp $$(O)$$ đường kính $$6{,}25\text{ cm}$$ nên $$a, b, c \le 6{,}25$$.

Vì $$a, b, c \in \mathbb{N}^* \Rightarrow a, b, c \in \{1; 2; 3; 4; 5; 6\}$$.

Mặt khác ta có

$$\begin{aligned}
\frac{abc}{4R} &= \sqrt{p(p - a)(p - b)(p - c)} \\
\Leftrightarrow (abc)^2 &= 16R^2 p(p - a)(p - b)(p - c) \\
\Leftrightarrow (abc)^2 \cdot 64 &= 625(a + b + c)(a + b - c)(a - b + c)(b + c - a). \quad (1)
\end{aligned}$$

Suy ra $$64(abc)^2 \;\vdots\; 625$$.

Mà $$(64, 625) = 1$$ nên $$(abc)^2 \;\vdots\; 625 \Leftrightarrow abc \;\vdots\; 25$$.

Ta lại có $$a, b, c \le 6$$ nên tồn tại hai số trong ba số $$a, b, c$$ bằng $$5$$.

Giả sử $$a = b = 5$$. Thay vào $$(1)$$ ta được

$$64 \cdot 25 \cdot 25 \cdot c^2 = 625(10 + c)c^2(10 - c) \Leftrightarrow 64 = 100 - c^2 \Leftrightarrow 36 = c^2 \Leftrightarrow c = 6.$$

Vậy độ dài các cạnh của $$\triangle ABC$$ là $$5$$; $$5$$ và $$6$$.

## Bài tập

**Bài 1.** Cho tam giác $$ABC$$ vuông tại $$A$$. Gọi $$h_a$$ là độ dài đường cao ứng với cạnh huyền. Chứng minh rằng

$$(\sqrt{2} - 1)h_a \le r \le \frac{a(\sqrt{2} - 1)}{2}.$$

**Bài 2.** Cho tam giác $$ABC$$. Chứng minh rằng:
a) $$\dfrac{1}{R} + \dfrac{1}{r} \ge \dfrac{9\sqrt{3}}{2p}$$;
b) $$\dfrac{1}{3r^2} \ge \dfrac{1}{h_ah_b} + \dfrac{1}{h_bh_c} + \dfrac{1}{h_ah_c} \ge \dfrac{4}{3R^2}$$;
c) $$\dfrac{1}{4r^2} \ge \dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2} \ge \dfrac{1}{2Rr}$$;
d) $$\dfrac{1}{2r} \ge \dfrac{1}{h_a + \sqrt{h_bh_c}} + \dfrac{1}{h_b + \sqrt{h_ah_c}} + \dfrac{1}{h_c + \sqrt{h_bh_a}} \ge \dfrac{9R}{a^2 + b^2 + c^2}$$;
e) $$\dfrac{a^3}{br + cR} + \dfrac{b^3}{cr + aR} + \dfrac{c^3}{ar + bR} \ge \dfrac{2(a^2 + b^2 + c^2)}{9R}$$;
g) $$a + b + c < 4(R + r)$$.

**Bài 3.** Cho tam giác $$ABC$$. Chứng minh rằng $$a^2 + b^2 + c^2 \ge 4\sqrt{3}S$$.
