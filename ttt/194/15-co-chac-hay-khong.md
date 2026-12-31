---
layout: ttt_article
title: "Có chắc hay không? & Kết quả Có hay không giá trị nhỏ nhất? (TTT2 số 191)"
issue: "194"
order: 150
pages: "15"
section: "Compa vui tính"
author: "Phạm Tuấn Khải, Vũ Đình Hòa"
---

## Kì này: Có chắc hay không?

**Bài toán.** Hồng vẽ hình thang cân $$ABCD$$ ($$BC \parallel AD$$) có $$\widehat{A} = \widehat{D} = 45^\circ$$, $$AB = BC = CD$$. Gọi $$M, N$$ lần lượt là trung điểm của $$AD$$ và $$BC$$. Tia $$MN$$ cắt tia $$AB$$ ở $$E$$. Bạn Hà khẳng định chắc chắn $$MN < 2NE$$. Hỏi Hà nói đúng hay sai? Vì sao?

*PHẠM TUẤN KHẢI (Hà Nội)*

## Kết quả: Có hay không giá trị nhỏ nhất? (TTT2 số 191)

<figure class="ttt-figure"><img src="/public/ttt/194/figures/15-co-chac-hay-khong-fig1.svg" alt="Hình minh họa kết quả Compa vui tính: Hình chữ nhật ABCD và đường tròn tâm O1 đi qua A, D tiếp xúc BC tại M"><figcaption>Hình minh họa lời giải: Hình chữ nhật \(ABCD\) và đường tròn tâm \(O_1\) đi qua \(A, D\), tiếp xúc với \(BC\) tại \(M\).</figcaption></figure>

Đặt $$AB = a$$, $$BC = b$$, ta có $$a + b = k$$.

Nối $$O_1M$$ cắt $$AD$$ tại $$H$$. Dễ thấy tứ giác $$ABMH$$ là hình chữ nhật có $$AB = a$$, $$BM = \dfrac{b}{2} = AH$$.

Trong tam giác vuông $$AHO_1$$ ta có

$$
AO_1^2 = AH^2 + O_1H^2 \Leftrightarrow R_1^2 = \frac{b^2}{4} + (R_1 - a)^2.
$$

Suy ra $$R_1 = \dfrac{b^2 + 4a^2}{8a}$$.

Tương tự ta có $$R_2 = \dfrac{a^2 + 4b^2}{8b}$$.

Từ đó suy ra

$$
\begin{aligned}
R_1 + R_2 &= \frac{b^2 + 4a^2}{8a} + \frac{a^2 + 4b^2}{8b} \\
&= \frac{a^3 + b^3 + 4ab(a + b)}{8ab} \\
&= \frac{(a + b)(a^2 + 3ab + b^2)}{8ab} \\
&= \frac{(a + b)\bigl((a - b)^2 + 5ab\bigr)}{8ab} \\
&\ge \frac{(a + b) \cdot 5ab}{8ab} = \frac{5(a + b)}{8} = \frac{5k}{8}.
\end{aligned}
$$

Đẳng thức xảy ra khi và chỉ khi $$a = b$$.

Vậy giá trị nhỏ nhất của $$R_1 + R_2$$ là $$\dfrac{5k}{8}$$ khi $$a = b = \dfrac{k}{2}$$.

**Nhận xét.** *(Quà tặng Hồng Hà)* Các bạn sau có lời giải tốt được thưởng: *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**; *Nguyễn Ngọc Phước*, 9G, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**.

*VŨ ĐÌNH HÒA*
