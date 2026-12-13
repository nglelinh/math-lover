---
layout: ttt_article
title: "Lời giải đã chặt chưa? & Kết quả: Phải chăng biểu thức có hai giá trị? (TTT2 số 268)"
issue: "271"
order: 4
section: "Sai ở đâu? Sửa cho đúng"
pages: "7"
author: "Trần Thanh Hưng (Trường THCS Võ Trứ, Tuy An Bắc, Đắk Lắk); Vi Mạnh Tường"
permalink: /ttt/271/07-loi-giai-da-chat-chua/
---

## Lời giải đã chặt chưa?

*TRẦN THANH HƯNG (Trường THCS Võ Trứ, Tuy An Bắc, Đắk Lắk)*

**Bài toán.** Cho hình vuông $$ABCD$$. Trên cạnh $$BC$$ lấy điểm $$E$$, trên tia đối của tia $$AB$$ lấy điểm $$F$$ sao cho $$CE = AF$$. Gọi $$G$$ là trung điểm của $$EF$$. Đường thẳng qua $$E$$ và song song với $$CD$$ cắt $$AC, DG$$ theo thứ tự tại $$I, K$$. Gọi $$H$$ là giao điểm của $$DG$$ và $$AB$$. Xác định vị trí điểm $$E$$ để $$HI$$ đi qua trung điểm của $$KC$$.

**Lời giải.** Dễ thấy $$\triangle DAF = \triangle DCE$$ (c.g.c) nên $$DF = DE$$ và $$\widehat{ADF} = \widehat{CDE}$$, kéo theo $$\widehat{EDF} = 90^\circ$$ nên tam giác $$DEF$$ vuông cân tại $$D$$, suy ra $$DG$$ là trung trực của $$EF$$.

Từ đó ta có $$\widehat{EKH} = \widehat{FHK} = \widehat{EHK}$$, suy ra $$KE = HE = HF$$. $$(1)$$

Mặt khác, tam giác $$IEC$$ vuông cân tại $$E$$ nên $$IE = CE = AF$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$AH = KI$$ nên tứ giác $$AHIK$$ là hình bình hành, suy ra $$G$$ là trung điểm của $$KH$$.

<figure class="ttt-figure">
  <img src="/public/ttt/271/figures/07-loi-giai-da-chat-chua-fig1.svg" alt="Hình vẽ bài toán hình vuông ABCD với các điểm E, F, G, H, I, K" />
  <figcaption>Hình vẽ minh họa bài toán</figcaption>
</figure>

Tam giác $$HKC$$ có $$CG$$ là trung tuyến nên để $$HI$$ đi qua trung điểm của $$KC$$ thì $$I$$ phải là trọng tâm. Điều này có nghĩa là $$KI$$ đi qua trung điểm của $$HC$$ hay $$EI$$ đi qua trung điểm của $$HC$$. Mà $$EI \parallel BH$$ nên $$E$$ là trung điểm của cạnh $$BC$$.

*Theo bạn, lời giải trên đã chặt chưa?*

## Kết quả (TTT2 số 268): Phải chăng biểu thức có hai giá trị?

**Phân tích.** Lời giải bài toán đúng đến $$S^2 = 1$$. Tuy nhiên, với điều kiện bài toán thì thiếu bước lập luận dẫn đến $$S > 0$$ để suy ra biểu thức chỉ có một giá trị $$S = 1$$.

**Lời giải đúng.**

Điều kiện xác định: $$ab \ge -1, a^2 \ge -b, b^2 \ge -a$$.

Ta có

$$
ab + \sqrt{ab + 1} + \sqrt{a^2 + b}\sqrt{b^2 + a} = 0
$$

$$
\Leftrightarrow \sqrt{ab + 1} + \sqrt{(a^2 + b)(b^2 + a)} = -ab \Rightarrow ab < 0.
$$

Hơn nữa ta cũng có

$$
\begin{aligned}
\sqrt{(a^2 + b)(b^2 + a)} &= -\sqrt{ab + 1} - ab \\
\Rightarrow a^3 + b^3 + a^2b^2 + ab &= ab + 1 + 2ab\sqrt{ab + 1} + a^2b^2 \\
\Leftrightarrow a^3 + b^3 &= 2ab\sqrt{ab + 1} + 1.
\end{aligned}
$$

Do đó

$$
\begin{aligned}
S^2 &= \left(a\sqrt{b^2 + a} + b\sqrt{a^2 + b}\right)^2 \\
&= a^3 + b^3 + 2ab\sqrt{(a^2 + b)(b^2 + a)} + 2a^2b^2 \\
&= 2ab\sqrt{ab + 1} + 1 + 2ab\left(-\sqrt{ab + 1} - ab\right) + 2a^2b^2 = 1.
\end{aligned}
$$

Vì $$ab < 0$$ và vai trò của $$a, b$$ như nhau nên ta chỉ cần xét $$a > 0, b < 0$$.

Khi đó

$$
S = a\sqrt{b^2 + a} + b\sqrt{a^2 + b} = \sqrt{(ab)^2 + a^3} - \sqrt{(ab)^2 + b^3} > 0.
$$

Từ đó suy ra $$S = 1$$.

**Nhận xét.** Kì này chỉ có một bạn đưa ra lời giải đúng: *Vương Thị Hải Châu*, 8C, THCS Bạch Liêu, Yên Thành, **Nghệ An**.

*VI MẠNH TƯỜNG*
