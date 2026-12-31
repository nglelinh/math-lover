---
layout: ttt_article
title: "Một lời giải... như đúng & Kết quả: Đã đủ chưa? (TTT2 số 196)"
issue: "199"
order: 70
pages: "7"
section: "Sai ở đâu? Sửa cho đúng"
author: "Đỗ Quang Minh, Vi Mạnh Tường"
---

## Kì này: Một lời giải... như đúng

*Đỗ Quang Minh (GV. THCS Đinh Tiên Hoàng, An Cư, Tuy An, Phú Yên)*

**Bài toán.** Cho các số thực dương $$a, b, c$$. Tìm giá trị lớn nhất của biểu thức

$$P = \dfrac{\sqrt{bc}}{a + 2\sqrt{bc}} + \dfrac{\sqrt{ca}}{b + 2\sqrt{ca}} + \dfrac{\sqrt{ab}}{c + 2\sqrt{ab}}.$$

*Một bạn đã giải bài toán trên như sau:*

Áp dụng bất đẳng thức AM-GM ta có

$$\sqrt{bc} \le \dfrac{1}{2}(b + c); \qquad a + 2\sqrt{bc} \le a + b + c.$$

Suy ra

$$\dfrac{\sqrt{bc}}{a + 2\sqrt{bc}} \le \dfrac{\dfrac{1}{2}(b + c)}{a + b + c} = \dfrac{b + c}{2(a + b + c)}. \qquad (1)$$

Tương tự ta có

$$\dfrac{\sqrt{ca}}{b + 2\sqrt{ca}} \le \dfrac{c + a}{2(a + b + c)}; \qquad (2)$$

$$\dfrac{\sqrt{ab}}{c + 2\sqrt{ab}} \le \dfrac{a + b}{2(a + b + c)}. \qquad (3)$$

Cộng vế với vế của $$(1)$$, $$(2)$$, $$(3)$$ ta được

$$P \le \dfrac{b + c}{2(a + b + c)} + \dfrac{c + a}{2(a + b + c)} + \dfrac{a + b}{2(a + b + c)} = \dfrac{2(a + b + c)}{2(a + b + c)} = 1.$$

Đẳng thức xảy ra khi $$a = b = c$$.

Vậy $$P_{\max} = 1 \Leftrightarrow a = b = c$$.

*Các bạn hãy nhận xét xem lời giải trên có chỗ nào chưa ổn? Bạn hãy sửa lại cho đúng nhé.*

## Kết quả: Đã đủ chưa? *(TTT2 số 196)*

**Nhận xét.** Với điều kiện

$$\begin{cases}
xy > 0 \\
x \ne y
\end{cases}$$

ta chưa thể khẳng định $$x, y$$ không âm nên lời giải sai vì đã biến đổi $$\sqrt{xy} = \sqrt{x} \cdot \sqrt{y}$$.

*Sau đây là lời giải đúng.* ĐKXĐ $$xy > 0$$, $$x \ne y$$.

$$\begin{aligned}
P &= \dfrac{x(\sqrt{xy} - x) + y(\sqrt{xy} + y)}{(\sqrt{xy} - x)(\sqrt{xy} + y)} - \dfrac{x + y}{\sqrt{xy}} \\
&= \dfrac{x\sqrt{xy} - x^2 + y\sqrt{xy} + y^2}{xy + y\sqrt{xy} - x\sqrt{xy} - xy} - \dfrac{x + y}{\sqrt{xy}} \\
&= \dfrac{\sqrt{xy}(x + y) - (x - y)(x + y)}{\sqrt{xy}(y - x)} - \dfrac{x + y}{\sqrt{xy}} \\
&= \dfrac{(x + y)(\sqrt{xy} - x + y) - (x + y)(y - x)}{\sqrt{xy}(y - x)} \\
&= \dfrac{(x + y)\sqrt{xy}}{\sqrt{xy}(y - x)} = \dfrac{x + y}{y - x}.
\end{aligned}$$

Lỗi sai này khá phổ biến đối với học sinh mới học về căn bậc hai, các em thực hiện quy tắc khai phương một tích nhưng không đảm bảo điều kiện các thừa số không âm, vì thế tuy kết quả cuối cùng vẫn đúng, nhưng sai ở các bước biến đổi trung gian.

**Nhận xét.** Các bạn sau có lời giải tốt, đầy đủ và chặt chẽ, được thưởng kì này: *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**; *Trương Ngọc Tâm*, 9D, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**; *Nguyễn Phạm Thanh Nga*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Trần Huy Hoàng*, 8B, THCS Lý Tự Trọng, Bình Xuyên, **Vĩnh Phúc**.

**Các bạn sau được khen kì này:** *Võ Trần Ngọc Hữu*, 8/1, THCS Lý Tự Trọng, Tiên Kỳ, Tiên Phước, **Quảng Nam**; *Nguyễn Nhật Minh*, 9A, THPT chuyên Hà Nội - Amsterdam, Q. Cầu Giấy, **Hà Nội**; *Thân Lan Phương*, 8C, THCS Nguyễn Cao, Quế Võ, **Bắc Ninh**.

*Vi Mạnh Tường*
