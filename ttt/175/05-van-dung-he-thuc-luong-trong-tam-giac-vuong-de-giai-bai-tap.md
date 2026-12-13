---
layout: ttt_article
title: "Vận dụng hệ thức lượng trong tam giác vuông để giải bài tập"
slug: "van-dung-he-thuc-luong-trong-tam-giac-vuong-de-giai-bai-tap"
issue: "175"
order: 50
pages: "5"
section: "Học ra sao? Giải toán thế nào?"
author: "Trương Quang An"
lang: vi
permalink: /ttt/175/van-dung-he-thuc-luong-trong-tam-giac-vuong-de-giai-bai-tap/
---

*TRƯƠNG QUANG AN (GV. THCS Nghĩa Thắng, Tư Nghĩa, Quảng Ngãi)*

*Trong chương trình hình học nói chung và hình học lớp 9 nói riêng phần kiến thức áp dụng các hệ thức lượng trong tam giác vuông để giải toán khá hay và quan trọng. Sau đây tôi xin giới thiệu một số bài toán dùng hệ thức lượng trong tam giác vuông để giải.*

## A. Kiến thức cần nhớ

Hệ thức lượng trong tam giác vuông:

Cho tam giác $$ABC$$ vuông tại $$A$$ có $$AB = c$$; $$AC = b$$; $$BC = a$$, đường cao $$AH = h$$. Gọi $$b'$$; $$c'$$ lần lượt là hình chiếu của $$AC$$; $$AB$$ trên cạnh $$BC$$. Khi đó ta có

- $$b^2 = ab'$$; $$c^2 = ac'$$. (1)
- $$h^2 = b'c'$$. (2)
- $$a^2 = b^2 + c^2$$. (3)
- $$ah = bc$$. (4)
- $$\frac{1}{h^2} = \frac{1}{b^2} + \frac{1}{c^2}$$. (5)

<figure class="ttt-figure">
  <img src="/public/ttt/175/figures/van-dung-he-thuc-luong-trong-tam-giac-vuong-de-giai-bai-tap-fig1.svg" alt="Tam giác vuông ABC với đường cao AH">
  <figcaption>Tam giác vuông \(ABC\) tại \(A\) với đường cao \(AH = h\).</figcaption>
</figure>

## B. Một số ví dụ

**Ví dụ 1.** Cho $$\triangle ABC$$ có $$\widehat{A} = 90^\circ$$, đường cao $$AH = 48$$; $$BC = 100$$. Tính $$AB, AC, BH, CH$$.

*Lời giải.* Áp dụng hệ thức (4) ta có $$AC \cdot AB = BC \cdot AH$$. Từ đó suy ra $$AB \cdot AC = 100 \cdot 48 = 4800$$. (6)

Áp dụng hệ thức (3) ta có $$BC^2 = AC^2 + AB^2$$.

$$AC^2 + AB^2 = 100^2 = 10000. \quad (7)$$

Từ (6) và (7) ta có

$$AC^2 + AB^2 + 2AB \cdot AC = (AC + AB)^2 = 19600$$

$$\Rightarrow AC + AB = 140. \quad (8)$$

Từ (6) và (8) suy ra

$$\begin{cases} AC = 80 \\ AB = 60 \end{cases} \quad \text{hoặc} \quad \begin{cases} AC = 60 \\ AB = 80. \end{cases}$$

Do đó

$$\begin{cases} CH = 64 \\ BH = 36 \end{cases} \quad \text{hoặc} \quad \begin{cases} CH = 36 \\ BH = 64. \end{cases}$$

**Ví dụ 2.** Cho $$\triangle ABC$$ nhọn, kẻ hai đường cao $$BB', CC'$$. Trên 2 đường cao lấy $$M$$ thuộc $$BB'$$, $$N$$ thuộc $$CC'$$ sao cho $$\widehat{AMC} = \widehat{ANB} = 90^\circ$$. Chứng minh $$AM = AN$$.

*Lời giải.* Ta có $$\triangle AMC$$ và $$\triangle ANB$$ là các tam giác vuông.

<figure class="ttt-figure">
  <img src="/public/ttt/175/figures/van-dung-he-thuc-luong-trong-tam-giac-vuong-de-giai-bai-tap-fig2.svg" alt="Tam giác nhọn ABC với hai đường cao BB' và CC'">
  <figcaption>Hình vẽ Ví dụ 2: Tam giác nhọn \(ABC\) với các đường cao \(BB', CC'\).</figcaption>
</figure>

Áp dụng hệ thức (1) vào các tam giác vuông $$AMC$$ và $$ANB$$ ta có $$AM^2 = AB' \cdot AC$$ (9); $$AN^2 = AC' \cdot AB$$ (10). *(Lưu ý: bản in ghi nhầm là hệ thức (4).)*

Dễ dàng chứng minh được $$\triangle ABB' \sim \triangle ACC'$$ (g.g) nên suy ra $$AB' \cdot AC = AC' \cdot AB$$. (11)

Từ (9), (10) và (11) suy ra $$AM^2 = AN^2 \Rightarrow AM = AN$$.

**Ví dụ 3.** Cho hình vuông $$ABCD$$ có cạnh $$a$$, đường thẳng $$d$$ qua $$A$$ cắt $$BC, CD$$ lần lượt tại $$I, J$$. Chứng minh rằng

$$\frac{1}{AI^2} + \frac{1}{AJ^2} = \frac{1}{a^2}.$$

*Lời giải.* Kẻ $$AE \perp AI$$ ($$E \in CD$$).

<figure class="ttt-figure">
  <img src="/public/ttt/175/figures/van-dung-he-thuc-luong-trong-tam-giac-vuong-de-giai-bai-tap-fig3.svg" alt="Hình vuông ABCD và đường thẳng d qua A cắt BC, CD tại I, J">
  <figcaption>Hình vẽ Ví dụ 3: Hình vuông \(ABCD\) cạnh \(a\) và \(AE \perp AI\).</figcaption>
</figure>

Ta có $$\triangle ABI = \triangle ADE$$ (g.c.g) suy ra $$AI = AE$$. (12)

Áp dụng hệ thức (5) vào tam giác vuông $$EAJ$$ ta có

$$\frac{1}{AE^2} + \frac{1}{AJ^2} = \frac{1}{AD^2}. \quad (13)$$

Từ (12) và (13) suy ra

$$\frac{1}{AI^2} + \frac{1}{AJ^2} = \frac{1}{a^2}.$$
