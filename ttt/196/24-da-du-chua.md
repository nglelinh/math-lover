---
layout: ttt_article
title: "Đã đủ chưa? & Kết quả Lời giải đã đúng chưa?"
issue: "196"
order: 240
pages: "24"
section: "Sai ở đâu? Sửa cho đúng"
author: "Hồ Văn Lanh (GV. THCS Văn Lang, TP. Việt Trì, Phú Thọ); Vi Mạnh Tường"
---

## Đã đủ chưa?

<p class="ttt-author">HỒ VĂN LANH (GV. THCS Văn Lang, TP. Việt Trì, Phú Thọ)</p>

**Bài toán.** Rút gọn biểu thức

$$P = \dfrac{x}{\sqrt{xy} + y} + \dfrac{y}{\sqrt{xy} - x} - \dfrac{x + y}{\sqrt{xy}}.$$

*Một bạn học sinh rất nhanh xung phong làm bài như sau:*

ĐKXĐ $$xy > 0, x \ne y$$.

$$\begin{aligned}
P &= \dfrac{x}{\sqrt{y}(\sqrt{x} + \sqrt{y})} + \dfrac{y}{\sqrt{x}(\sqrt{y} - \sqrt{x})} - \dfrac{x + y}{\sqrt{xy}} \\
&= \dfrac{x}{\sqrt{y}(\sqrt{x} + \sqrt{y})} - \dfrac{y}{\sqrt{x}(\sqrt{x} - \sqrt{y})} - \dfrac{x + y}{\sqrt{xy}} \\
&= \dfrac{x\sqrt{x}(\sqrt{x} - \sqrt{y}) - y\sqrt{y}(\sqrt{x} + \sqrt{y}) - (x + y)(x - y)}{\sqrt{xy}(\sqrt{x} + \sqrt{y})(\sqrt{x} - \sqrt{y})} \\
&= \dfrac{x^2 - x\sqrt{xy} - y\sqrt{xy} - y^2 - x^2 + y^2}{\sqrt{xy}(\sqrt{x} + \sqrt{y})(\sqrt{x} - \sqrt{y})} \\
&= \dfrac{-\sqrt{xy}(x + y)}{\sqrt{xy}(x - y)} = \dfrac{x + y}{y - x}.
\end{aligned}$$

*Các bạn có ý kiến gì về lời giải trên không?*

## Kết quả: Lời giải đã đúng chưa? *(TTT2 số 194)*

**Nhận xét.** Lời giải đã cho còn thiếu trường hợp $$x_1 = -m$$, $$x_2 = m - 6$$ và kết luận $$m = \{7; 12\}$$ là cách viết không đúng.

*Lời giải đúng như sau:*

**Cách 1.** Ta có $$\Delta' = 9 - 6m + m^2 = (m - 3)^2$$.

Phương trình (1) có hai nghiệm phân biệt khi và chỉ khi $$\Delta' > 0 \Leftrightarrow m \ne 3$$.

Khi đó phương trình có hai nghiệm phân biệt là $$-3 + m - 3 = m - 6$$ và $$-3 - m + 3 = -m$$.

- **TH1.** $$x_1 = m - 6$$; $$x_2 = -m$$.

  Thay vào đẳng thức $$x_1^2 - 8x_1 = x_2$$ ta được

  $$(m - 6)^2 - 8(m - 6) = -m \Leftrightarrow m^2 - 19m + 84 = 0 \Leftrightarrow \left[\begin{aligned} m &= 12 \\ m &= 7 \end{aligned}\right.$$

  (thỏa mãn $$m \ne 3$$).

- **TH2.** $$x_1 = -m$$; $$x_2 = m - 6$$.

  Thay vào đẳng thức $$x_1^2 - 8x_1 = x_2$$ ta được

  $$(-m)^2 - 8(-m) = m - 6 \Leftrightarrow m^2 + 8m - m + 6 = 0 \Leftrightarrow m^2 + 7m + 6 = 0 \Leftrightarrow (m + 1)(m + 6) = 0 \Leftrightarrow \left[\begin{aligned} m &= -1 \\ m &= -6 \end{aligned}\right.$$

  (thỏa mãn $$m \ne 3$$).

Vậy $$m \in \{7; 12; -1; -6\}$$.

*Ngoài cách giải trên ta còn có cách giải khác là áp dụng định lí Vi-ét, với cách giải này các bạn học sinh sẽ ít bị nhầm hơn.*

**Cách 2.** Ta có $$\Delta' = 9 - 6m + m^2 = (m - 3)^2$$.

Phương trình (1) có hai nghiệm phân biệt khi và chỉ khi $$\Delta' > 0 \Leftrightarrow m \ne 3$$.

Theo định lí Vi-ét ta có

$$\begin{cases} x_1 + x_2 = -6 & (2) \\ x_1 x_2 = 6m - m^2. & (3) \end{cases}$$

Ta lại có $$x_1^2 - 8x_1 = x_2$$. (4)

Cộng theo vế của (2) và (4) ta được

$$x_1^2 - 7x_1 = -6 \Leftrightarrow x_1^2 - 7x_1 + 6 = 0 \Leftrightarrow \left[\begin{aligned} x_1 &= 1 \Rightarrow x_2 = -7 \\ x_1 &= 6 \Rightarrow x_2 = -12. \end{aligned}\right.$$

Xét hai trường hợp và thay $$x_1, x_2$$ vào (3) ta được $$m \in \{7; 12; -1; -6\}$$.

*(Tài trợ bởi Văn phòng phẩm Hồng Hà)* **Nhận xét.** Các bạn sau có lời giải đúng, được thưởng kì này: *Lê Đình Văn*, 9A3, *Trần Công Hưng*, 9A4, THCS Giấy Phong Châu, Phù Ninh; *Trần Anh Vũ*, 8C, THCS Văn Lang, Việt Trì, **Phú Thọ**; *Trần Anh Vũ*, 8A, THCS Hợp Tiến, Nam Sách, **Hải Dương**.

<p class="ttt-author">VI MẠNH TƯỜNG</p>
