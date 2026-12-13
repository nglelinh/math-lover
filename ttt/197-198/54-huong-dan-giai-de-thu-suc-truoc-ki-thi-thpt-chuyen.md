---
layout: ttt_article
title: "Hướng dẫn giải đề thử sức trước kì thi THPT chuyên (Năm học 2019 - 2020)"
slug: huong-dan-giai-de-thu-suc-truoc-ki-thi-thpt-chuyen
section: "Thi vào lớp 10 THPT chuyên"
author: "Ban Biên tập"
issue: "197-198"
month: 9
year: 2019
pages: "54–55"
magazine_pages: "54–55"
order: 540
lang: vi
permalink: /ttt/197-198/huong-dan-giai-de-thu-suc-truoc-ki-thi-thpt-chuyen/
---

**Năm học 2019 - 2020**
**Môn thi: Toán**
*(Đề đăng trên TTT2 số 196)*

**Câu 1.** Ta có

$$
(5k - 4)^2 + (5k - 3)^2 + (5k - 2)^2 - (5k - 1)^2 - (5k)^2 = 25k^2 - 80k + 28
$$

với mọi $$k = \overline{1, 404}$$.

$$
\Rightarrow A = 25\sum_{k=1}^{404} k^2 - 80\sum_{k=1}^{404} k + 28\sum_{k=1}^{404} 1
$$

$$
= 25 \times \frac{404 \cdot 405 \cdot 809}{6} - 40 \cdot 404 \cdot 405 + 28 \cdot 404.
$$

$$
A = 545002262.
$$

**Câu 2.** Giả sử $$5^p + 4p^4 = q^2$$, $$(q \in \mathbb{N}^*)$$

$$
\Rightarrow 5^p = (q - 2p^2)(q + 2p^2).
$$

Do $$p$$ là số nguyên tố nên

$$
\begin{cases} q - 2p^2 = 5^s \\ q + 2p^2 = 5^t \end{cases} \quad (s, t \in \mathbb{Z}, \, t > s \ge 0, \, s + t = p).
$$

Từ đó suy ra $$4q^2 = 5^s(5^{t - s} - 1)$$.

- Nếu $$s > 0 \Rightarrow 5 \mid 4p^2 \Rightarrow p = 5$$. Khi đó $$5^p + 4p^4 = 5625 = 75^2 \Rightarrow q = 75$$.
- Nếu $$s = 0 \Rightarrow t = p$$ ta được $$5^p = 4p^2 + 1$$. $$(*)$$

Ta sẽ chứng minh bất đẳng thức $$5^n > 4n^2 + 1$$, $$\forall n \ge 2$$ bằng phương pháp quy nạp toán học.

Với $$n = 2$$ thì bất đẳng thức đúng.

Giả sử bất đẳng thức đúng với $$n = k$$, ta có

$$
\frac{4(k + 1)^2 + 1}{4k^2 + 1} = 1 + \frac{8k}{4k^2 + 1} + \frac{4}{4k^2 + 1} < 1 + 1 + 1 < 5.
$$

$$
\Rightarrow 5^{k + 1} > 5(4k^2 + 1) > 4(k + 1)^2 + 1.
$$

Do đó bất đẳng thức đúng với $$n = k + 1$$.

Suy ra bất đẳng thức đúng với mọi số nguyên $$k$$ không nhỏ hơn $$2$$.

Suy ra không tồn tại số nguyên tố $$p$$ thỏa mãn $$(*)$$.

Vậy $$p = 5$$.

**Câu 3.** Ta có $$1 + \sqrt{x + y + 3} = \sqrt{x} + \sqrt{y}$$.

Suy ra $$x, y \in \mathbb{N}$$, từ đó ta chứng minh được $$x, y$$ là số chính phương.

$$\Rightarrow \sqrt{x + y + 3}, \sqrt{x}, \sqrt{y}$$ là số tự nhiên.

Đặt $$\sqrt{x} = a$$, $$\sqrt{y} = b$$, $$\sqrt{x + y + 3} = c$$ $$(a, b, c \in \mathbb{N})$$.

Ta có hệ phương trình

$$
\begin{cases} a + b = c + 1 \\ x + y = a^2 + b^2 \\ x + y + 3 = c^2 \end{cases} \Leftrightarrow \begin{cases} a + b = c + 1 \\ c^2 - a^2 - b^2 = 3 \end{cases}
$$

$$
\Leftrightarrow \begin{cases} a + b - 1 = c \\ (a - 1)(b - 1) = 2. \end{cases}
$$

Vậy $$(x, y) \in \{(9, 4); (4, 9)\}$$.

**Câu 4.** Ta có

$$
\begin{cases} x - my = m - 2 & (1) \\ mx + y = 3m + 2. & (2) \end{cases}
$$

Từ $$(2)$$ ta có $$y = 3m + 2 - mx$$, thay vào $$(1)$$ ta được

$$
(m^2 + 1)x = 3m^2 + 3m - 2 \quad (*), \quad m^2 + 1 \ne 0 \ \forall m.
$$

Suy ra hệ phương trình đã cho luôn có nghiệm duy nhất với mọi $$m$$.

$$
B = x_0^2 + y_0^2 - x_0 - y_0 + 2 \Rightarrow 4B = (2x_0 - 1)^2 + (2y_0 - 1)^2 + 6.
$$

Vì $$(x_0; y_0)$$ là nghiệm của hệ nên

$$
\begin{cases} x_0 - my_0 = m - 2 \\ mx_0 + y_0 = 3m + 2 \end{cases} \Leftrightarrow \begin{cases} (2x_0 - 1) - m(2y_0 - 1) = 3m - 5 \\ m(2x_0 - 1) + (2y_0 - 1) = 5m + 3 \end{cases}
$$

$$
\Rightarrow \bigl[(2x_0 - 1) - m(2y_0 - 1)\bigr]^2 + \bigl[m(2x_0 - 1) + (2y_0 - 1)\bigr]^2 = (3m - 5)^2 + (5m + 3)^2.
$$

$$
\Rightarrow \bigl[(2x_0 - 1)^2 + (2y_0 - 1)^2\bigr](m^2 + 1) = 34(m^2 + 1)
$$

$$
\Leftrightarrow (2x_0 - 1)^2 + (2y_0 - 1)^2 = 34.
$$

$$
\Rightarrow 4B = (2x_0 - 1)^2 + (2y_0 - 1)^2 + 6 = 34 + 6 = 40 \Rightarrow B = 10.
$$

**Câu 5.** ĐKXĐ $$x \ge 1$$.

Phương trình đã cho tương đương với

$$
\sqrt{x - 1} - 1 + \sqrt{3x - 2} - 2 = x^2 - 4
$$

$$
\Leftrightarrow \frac{x - 2}{\sqrt{x - 1} + 1} + \frac{3(x - 2)}{\sqrt{3x - 2} + 2} = (x - 2)(x + 2)
$$

$$
\Leftrightarrow (x - 2)\left(\frac{1}{\sqrt{x - 1} + 1} + \frac{3}{\sqrt{3x - 2} + 2}\right) = x^2 - 4
$$

$$
\Leftrightarrow \left[\begin{array}{l} x - 2 = 0 \Leftrightarrow x = 2 \\ \dfrac{1}{\sqrt{x - 1} + 1} + \dfrac{3}{\sqrt{3x - 2} + 2} = x + 2. \quad (*) \end{array}\right.
$$

Ta có

$$
\frac{1}{\sqrt{x - 1} + 1} + \frac{3}{\sqrt{3x - 2} + 2} < 1 + \frac{3}{2} < 3 \le x + 2.
$$

Suy ra phương trình $$(*)$$ vô nghiệm.

Vậy phương trình có tập nghiệm là $$S = \{2\}$$.

**Câu 6.**

<figure class="ttt-figure">
  <img src="/public/ttt/197-198/figures/huong-dan-giai-de-thu-suc-truoc-ki-thi-thpt-chuyen-fig1.svg" alt="Hình chữ nhật ABCD với các điểm H, M, N">
  <figcaption>Hình vẽ câu 6.</figcaption>
</figure>

Ta có $$\triangle AHB \sim \triangle ADC$$, suy ra

$$
\frac{AB}{BH} = \frac{AC}{CD}. \quad (1)
$$

Theo giả thiết

$$
\frac{BM}{MH} = \frac{CN}{ND} \Rightarrow \frac{BM}{BH} = \frac{CN}{CD}. \quad (2)
$$

Từ $$(1)$$ và $$(2)$$ $$\Rightarrow \frac{AB}{BM} = \frac{AC}{CN}$$.

Suy ra $$\triangle ABM \sim \triangle ACN$$.

Do đó

$$
\begin{cases} \widehat{BAM} = \widehat{CAN} \\ \dfrac{AM}{AN} = \dfrac{AB}{AC} \end{cases} \Leftrightarrow \begin{cases} \widehat{MAN} = \widehat{BAC} \\ \dfrac{AM}{AN} = \dfrac{AB}{AC}. \end{cases}
$$

Suy ra $$\triangle AMN \sim \triangle ABC$$.

Vậy $$\widehat{AMN} = \widehat{ABC} = 90^\circ$$.

**Câu 7.** Dựng tam giác đều $$OMN$$ sao cho $$M, N$$ nằm về hai phía của $$Oy$$.

<figure class="ttt-figure">
  <img src="/public/ttt/197-198/figures/huong-dan-giai-de-thu-suc-truoc-ki-thi-thpt-chuyen-fig2.svg" alt="Góc xOy và tam giác đều OMN">
  <figcaption>Hình vẽ câu 7.</figcaption>
</figure>

Ta có $$\widehat{AOM} = \widehat{BON} \ (= 60^\circ - \widehat{MOB})$$.

$$OA = OB$$, $$OM = ON \Rightarrow \triangle AOM = \triangle BON$$

$$\Rightarrow \widehat{BNO} = 15^\circ$$, $$\widehat{MNB} = 45^\circ$$.

Từ $$B$$ hạ $$BH \perp MN \Rightarrow \triangle BHN$$ vuông cân tại $$H$$.

Suy ra

$$
BH = HN = \frac{BN}{\sqrt{2}} = \frac{MA}{\sqrt{2}} = 1.
$$

Suy ra $$\widehat{HMB} = 30^\circ \Rightarrow \widehat{BMA} = 45^\circ \Rightarrow \triangle ABM$$ vuông cân tại $$A$$.

Do đó $$AB = AM = \sqrt{2}$$, $$OM = MN = MH + HN = \sqrt{3} + 1$$ và $$\widehat{BMO} = 30^\circ$$.

**Câu 8.**

<figure class="ttt-figure">
  <img src="/public/ttt/197-198/figures/huong-dan-giai-de-thu-suc-truoc-ki-thi-thpt-chuyen-fig3.svg" alt="Tam giác ABD và điểm C' đối xứng với C qua BD">
  <figcaption>Hình vẽ câu 8.</figcaption>
</figure>

Lấy điểm $$C'$$ đối xứng với $$C$$ qua $$BD$$.

Ta có $$BC = BC'$$, $$\widehat{CDB} = \widehat{C'DB}$$.

Từ giả thiết suy ra $$\widehat{BDC'} = \widehat{C'DA} \Rightarrow C'$$ nằm trên đường phân giác của góc $$BDA$$.

Suy ra $$C'A = C'B \Rightarrow \triangle ABC'$$ là tam giác đều.

Do đó các điểm $$A, C, C'$$ thuộc đường tròn tâm $$B$$ bán kính $$BA$$.

Suy ra $$\widehat{ACC'} = \frac{1}{2}\widehat{ABC'} = 30^\circ$$.

Do đó $$\widehat{C'CD} = 70^\circ$$; $$\widehat{CDB} = 20^\circ$$; $$\widehat{CDA} = 3\widehat{CDB} = 60^\circ$$.

*(Xem tiếp trang 38)*
