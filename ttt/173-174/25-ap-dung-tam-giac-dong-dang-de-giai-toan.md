---
layout: ttt_article
title: "Áp dụng tam giác đồng dạng để giải toán (Tiếp theo số 172)"
issue: "173-174"
slug: "ap-dung-tam-giac-dong-dang-de-giai-toan"
section: "Học ra sao? Giải toán thế nào?"
author: "Nguyễn Đức Tấn"
pages: "25"
magazine_pages: "25"
order: 250
month: 9
year: 2017
lang: vi
permalink: /ttt/173-174/ap-dung-tam-giac-dong-dang-de-giai-toan/
---

*(Tiếp theo số 172)*

*NGUYỄN ĐỨC TẤN (TP. Hồ Chí Minh)*

**Bài toán 2.** Cho tam giác $$ABC$$ vuông tại $$A$$, $$AH$$ là đường cao. Vẽ $$HD$$ vuông góc với $$AB$$ tại $$D$$, $$HE$$ vuông góc với $$AC$$ tại $$E$$. Chứng minh rằng

a) $$AB^2 = BH \cdot BC$$.

b) $$\frac{AB^3}{AC^3} = \frac{BD}{CE}$$.

c) $$AH^2 = BH \cdot CH$$.

d) $$\frac{S_{AED}}{S_{ABC}} = \frac{AH^2}{BC^2}$$.

**Lời giải.**

a) $$\triangle ABC \backsim \triangle HBA \Rightarrow \frac{AB}{BH} = \frac{BC}{AB} \Rightarrow AB^2 = BH \cdot BC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/173-174/figures/25-ap-dung-tam-giac-dong-dang-de-giai-toan-fig1.svg" alt="Tam giác ABC vuông tại A, đường cao AH, HD vuông góc AB, HE vuông góc AC">
  <figcaption>Hình minh họa Bài toán 2: Tam giác vuông \(ABC\) có đường cao \(AH\), \(HD \perp AB\) và \(HE \perp AC\).</figcaption>
</figure>

b) $$\triangle HAB \backsim \triangle HCA \Rightarrow \frac{AH}{CH} = \frac{BH}{AH} \Rightarrow AH^2 = BH \cdot CH$$.

c) Ta có $$AB^2 = BH \cdot BC$$, $$AC^2 = CH \cdot CB$$; $$BH^2 = BD \cdot AB$$, $$CH^2 = CE \cdot AC$$.

Từ đó ta có

$$
\frac{AB^4}{AC^4} = \frac{BH^2 \cdot BC^2}{CH^2 \cdot BC^2} = \frac{BH^2}{CH^2} = \frac{BD \cdot AB}{CE \cdot AC} \Rightarrow \frac{AB^3}{AC^3} = \frac{BD}{CE}.
$$

d) Do tứ giác $$AEHD$$ là hình chữ nhật nên $$DE = AH$$.

$$
\triangle AED \backsim \triangle ABC \Rightarrow \frac{S_{AED}}{S_{ABC}} = \left(\frac{DE}{BC}\right)^2 = \frac{DE^2}{BC^2}.
$$

Do vậy $$\frac{S_{AED}}{S_{ABC}} = \frac{AH^2}{BC^2}$$.

**Bài toán 3.** Cho tứ giác $$ABCD$$. Chứng minh rằng $$AB \cdot CD + BC \cdot AD \ge AC \cdot BD$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/173-174/figures/25-ap-dung-tam-giac-dong-dang-de-giai-toan-fig2.svg" alt="Tứ giác ABCD và giao điểm I của hai tia Dx, Cy">
  <figcaption>Hình minh họa Bài toán 3: Tứ giác \(ABCD\) với hai tia \(Cy, Dx\) cắt nhau tại \(I\).</figcaption>
</figure>

Trên cùng một nửa mặt phẳng có bờ chứa $$CD$$ có chứa tứ giác $$ABCD$$ vẽ các tia $$Cy, Dx$$ sao cho $$\widehat{DCy} = \widehat{ACB}, \widehat{CDx} = \widehat{BAC}$$.

Gọi $$I$$ là giao điểm của hai tia $$Dx$$ và $$Cy$$.

- Vì $$\triangle DIC \backsim \triangle ABC$$ (g.g) nên ta có $$\frac{ID}{AB} = \frac{CD}{AC} = \frac{IC}{BC}$$.

Suy ra $$AC \cdot ID = AB \cdot CD$$ và $$\frac{IC}{DC} = \frac{BC}{AC}$$.

- Vì $$\triangle IBC \backsim \triangle DAC$$ (c.g.c) nên ta có $$\frac{IB}{AD} = \frac{BC}{AC} \Rightarrow AC \cdot IB = BC \cdot AD$$.

Xét 3 điểm $$I, B, D$$ ta có $$IB + ID \ge BD$$.

Từ đó suy ra $$AC \cdot BD \le AC(IB + ID) = AC \cdot IB + AC \cdot ID = BC \cdot AD + AB \cdot CD$$.

Vậy $$AB \cdot CD + BC \cdot AD \ge AC \cdot BD$$.

### Bài tập

**Bài 1.** Cho tam giác nhọn $$ABC$$, $$BD$$ và $$CE$$ là hai đường cao cắt nhau tại $$H$$.

a) Chứng minh rằng $$\triangle HBE \backsim \triangle HCD$$, $$\triangle HED \backsim \triangle HBC$$.

b) Chứng minh rằng $$BE \cdot CD + BC \cdot DE = BD \cdot CE$$.

c) Gọi $$M$$ là điểm trên tia đối của tia $$HA$$. $$N$$ là trung điểm của cạnh $$BC$$. Đường thẳng qua $$M$$ vuông góc với $$NH$$ cắt $$AB, AC$$ lần lượt tại $$I, K$$. Chứng minh rằng $$M$$ là trung điểm của $$IK$$.
