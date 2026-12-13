---
layout: ttt_article
title: "Hàm số bậc nhất và một số bài toán cực trị"
issue: "199"
order: 120
pages: "12–13"
section: "Vượt vũ môn"
author: "Trịnh Phong Quang (GV. THCS Quảng Lạc, Nho Quan, Ninh Bình)"
---

*Bài viết này chúng tôi xin giới thiệu một số bài toán cực trị liên quan đến hàm số bậc nhất.*

*Trước hết ta cần nhớ một số kiến thức sau:*

- Trong mặt phẳng tọa độ $$Oxy$$ cho hai điểm $$A(x_1; y_1)$$ và $$B(x_2; y_2)$$ thì

  $$
  AB = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}.
  $$

- Cho hai đường thẳng $$(d_1)$$, $$(d_2)$$ có phương trình lần lượt là $$y = ax + b$$ và $$y = a'x + b'$$ (trong đó $$a, a' \ne 0$$). Ta có $$d_1 \perp d_2 \Leftrightarrow a \cdot a' = -1$$.
- Cho tam giác $$OAB$$ vuông tại $$O$$, có đường cao $$OH$$ thì

  $$
  \frac{1}{OH^2} = \frac{1}{OA^2} + \frac{1}{OB^2}.
  $$

Sau đây là các bài toán minh họa.

**Bài toán 1.** Cho đường thẳng $$(d)$$ có phương trình $$y = mx + 1 - m$$ ($$m \ne 0$$). Tìm $$m$$ để khoảng cách từ gốc tọa độ $$O$$ đến đường thẳng $$(d)$$ là lớn nhất.

*(Đề thi chọn học sinh giỏi lớp 9 tỉnh Hưng Yên năm học 2015 – 2016)*

**Lời giải.**

**Cách 1.** Đường thẳng $$(d)$$ cắt các trục $$Ox, Oy$$ lần lượt tại $$A\left(\dfrac{m - 1}{m};\, 0\right)$$, $$B(0;\, 1 - m)$$.

<figure class="ttt-figure"><img src="/public/ttt/199/figures/12-ham-so-bac-nhat-va-mot-so-bai-toan-cuc-tri-fig1.svg" alt="Hình minh họa Bài toán 1 - Cách 1: Đường thẳng (d) cắt Ox tại A, Oy tại B và đường cao OH"><figcaption>Hình minh họa Bài toán 1 (Cách 1): Khoảng cách \(OH\) từ gốc tọa độ \(O\) đến \((d)\).</figcaption></figure>

- Nếu $$m = 1$$ thì $$A(0, 0)$$, $$B(0, 0)$$. Khi đó đường thẳng $$(d)$$ đi qua $$O$$ nên khoảng cách từ gốc tọa độ $$O$$ đến đường thẳng $$(d)$$ bằng $$0$$.
- Nếu $$m \ne 1$$, kẻ đường cao $$OH$$ của tam giác $$OAB$$. Khi đó $$OH$$ là khoảng cách từ gốc tọa độ $$O$$ đến đường thẳng $$(d)$$.

Ta có $$OA = \left\lvert \dfrac{m - 1}{m} \right\rvert$$, $$OB = \lvert 1 - m \rvert$$.

Tam giác $$OAB$$ vuông tại $$O$$ nên theo hệ thức về cạnh và đường cao trong tam giác vuông ta có

$$
\frac{1}{OH^2} = \frac{1}{OA^2} + \frac{1}{OB^2} \Rightarrow \frac{1}{OH^2} = \frac{m^2 + 1}{(m - 1)^2} = 1 + \frac{2}{m - 1} + \frac{2}{(m - 1)^2} = 2\left(\frac{1}{m - 1} + \frac{1}{2}\right)^2 + \frac{1}{2} \ge \frac{1}{2}.
$$

Do đó $$\dfrac{1}{OH} \ge \dfrac{1}{\sqrt{2}}$$. Suy ra $$OH \le \sqrt{2}$$.

Đẳng thức xảy ra khi $$m = -1$$.

Vậy $$m = -1$$ thì khoảng cách từ gốc tọa độ $$O$$ đến đường thẳng $$(d)$$ là lớn nhất.

**Cách 2.**

<figure class="ttt-figure"><img src="/public/ttt/199/figures/12-ham-so-bac-nhat-va-mot-so-bai-toan-cuc-tri-fig2.svg" alt="Hình minh họa Bài toán 1 - Cách 2: Đường thẳng (d) luôn đi qua điểm cố định K(1; 1)"><figcaption>Hình minh họa Bài toán 1 (Cách 2): Đường thẳng \((d)\) đi qua điểm cố định \(K(1; 1)\).</figcaption></figure>

Ta dễ dàng chứng minh đường thẳng $$(d)$$ luôn đi qua điểm cố định $$K(1;\, 1)$$.

Hạ $$OH$$ vuông góc với đường thẳng $$(d)$$.

Ta có $$OH \le OK = \sqrt{2}$$.

Đẳng thức xảy ra khi $$H$$ trùng với $$K$$, tức là đường thẳng $$(d)$$ vuông góc với đường thẳng $$OK$$.

Dễ dàng chứng minh đường thẳng $$OK$$ có phương trình là $$y = x$$.

Suy ra $$m \cdot 1 = -1$$, từ đó $$m = -1$$.

**Bài toán 2.** Trên mặt phẳng tọa độ $$Oxy$$ cho đường thẳng $$(d): mx + (m - 1)y - 2m + 1 = 0$$. Tìm $$m$$ để khoảng cách từ điểm $$P(0;\, 5)$$ đến đường thẳng $$(d)$$ là lớn nhất.

**Lời giải.** Dễ dàng chứng minh đường thẳng $$(d)$$ luôn đi qua điểm cố định $$A(1;\, 1)$$.

<figure class="ttt-figure"><img src="/public/ttt/199/figures/12-ham-so-bac-nhat-va-mot-so-bai-toan-cuc-tri-fig3.svg" alt="Hình minh họa Bài toán 2: Khoảng cách PH từ P(0; 5) đến đường thẳng (d) qua A(1; 1)"><figcaption>Hình minh họa Bài toán 2: Hình chiếu \(H\) của \(P(0; 5)\) trên \((d)\) đi qua \(A(1; 1)\).</figcaption></figure>

Gọi $$H$$ là hình chiếu vuông góc của $$P$$ trên $$(d)$$. Khi đó khoảng cách từ $$P$$ đến $$(d)$$ là $$PH$$.

Ta có $$PH \le PA$$. Đẳng thức xảy ra khi $$PA \perp (d)$$.

Gọi $$y = ax + b$$ là phương trình đường thẳng đi qua hai điểm $$P(0;\, 5)$$ và $$A(1;\, 1)$$.

Suy ra

$$
\left\{\begin{array}{l} a \cdot 0 + b = 5 \\ a \cdot 1 + b = 1 \end{array}\right. \Leftrightarrow \left\{\begin{array}{l} b = 5 \\ a = -4. \end{array}\right.
$$

Do đó phương trình đường thẳng $$PA$$ là $$y = -4x + 5$$.

Xét đường thẳng $$(d): mx + (m - 1)y - 2m + 1 = 0$$.

- Nếu $$m = 1$$ thì phương trình đường thẳng $$(d)$$ là $$x = 1$$. Khi đó đường thẳng $$(d)$$ và đường thẳng $$PA$$ không vuông góc với nhau (loại).
- Nếu $$m \ne 1$$ thì đường thẳng $$(d)$$ có dạng

  $$
  y = \frac{m}{1 - m}x + \frac{2m - 1}{m - 1}.
  $$

  Để $$PA$$ vuông góc với $$(d)$$ thì

  $$
  \frac{m}{1 - m} \cdot (-4) = -1 \Leftrightarrow m = \frac{1}{5}.
  $$

Vậy $$m = \dfrac{1}{5}$$ thì khoảng cách từ $$P$$ đến đường thẳng $$(d)$$ là lớn nhất.

**Bài toán 3.** Cho đường thẳng $$(d)$$ có phương trình $$y = ax + b$$ ($$a \ne 0$$). Lập phương trình đường thẳng $$(d)$$, biết đường thẳng $$(d)$$ đi qua điểm $$A(1;\, 2)$$, cắt trục hoành tại điểm $$B$$ có hoành độ dương và cắt trục tung tại điểm $$C$$ có tung độ dương thỏa mãn $$OB + OC$$ nhỏ nhất ($$O$$ là gốc tọa độ).

*(Đề thi chọn Học sinh giỏi lớp 9 tỉnh Hưng Yên năm học 2016 – 2017)*

**Lời giải.** Vì đường thẳng $$(d)$$ đi qua điểm $$A(1;\, 2)$$ nên $$b = 2 - a$$.

<figure class="ttt-figure"><img src="/public/ttt/199/figures/12-ham-so-bac-nhat-va-mot-so-bai-toan-cuc-tri-fig4.svg" alt="Hình minh họa Bài toán 3: Đường thẳng (d) qua A(1; 2) cắt Ox tại B và Oy tại C"><figcaption>Hình minh họa Bài toán 3: Đường thẳng \((d)\) đi qua \(A(1; 2)\) cắt \(Ox, Oy\) tại \(B, C\).</figcaption></figure>

Khi đó phương trình đường thẳng $$(d)$$ được viết lại dưới dạng $$y = ax + 2 - a$$.

Suy ra $$(d)$$ cắt trục $$Ox$$ tại $$B\left(\dfrac{a - 2}{a};\, 0\right)$$ và cắt trục $$Oy$$ tại $$C(0;\, 2 - a)$$.

Do điểm $$B$$ có hoành độ dương và điểm $$C$$ có tung độ dương nên $$a < 0$$.

Khi đó $$OB = \dfrac{a - 2}{a}$$; $$OC = 2 - a$$.

Suy ra

$$
OB + OC = \frac{a - 2}{a} + 2 - a = 1 - \frac{2}{a} + 2 - a = 3 + \frac{-2}{a} + (-a) \ge 3 + 2\sqrt{\frac{-2}{a} \cdot (-a)} = 3 + 2\sqrt{2}.
$$

Đẳng thức xảy ra khi $$a = -\sqrt{2}$$.

Vậy $$OB + OC$$ đạt giá trị nhỏ nhất là $$3 + 2\sqrt{2}$$ khi $$a = -\sqrt{2}$$.

Khi đó phương trình đường thẳng $$(d)$$ là $$y = -\sqrt{2}\,x + 2 + \sqrt{2}$$.
