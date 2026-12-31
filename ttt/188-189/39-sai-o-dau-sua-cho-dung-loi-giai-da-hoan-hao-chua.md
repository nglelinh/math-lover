---
layout: ttt_article
title: "Sai ở đâu? Sửa cho đúng: Lời giải đã hoàn hảo chưa? và Kết quả Lời giải đúng chưa? (TTT2 số 185+186)"
issue: "188-189"
section: "Sai ở đâu? Sửa cho đúng"
author: "Cao Ngọc Toản (GV. THPT Tam Giang, Phong Điền, Thừa Thiên - Huế); Vi Mạnh Tường"
pages: "39"
order: 390
---

## Lời giải đã hoàn hảo chưa?

*CAO NGỌC TOẢN (GV. THPT Tam Giang, Phong Điền, Thừa Thiên - Huế)*

**Bài toán.** Cho hình bình hành $$ABCD$$, gọi $$O$$ là giao điểm của $$AC$$ và $$BD$$. Đường tròn tâm $$O$$ bán kính $$R$$ cắt $$OB, OD$$ theo thứ tự tại $$E$$ và $$F$$. Chứng minh rằng $$BF = DE$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/39-sai-o-dau-sua-cho-dung-loi-giai-da-hoan-hao-chua-fig1.svg" alt="Hình bình hành ABCD và đường tròn tâm O bán kính R">
  <figcaption>Hình vẽ bài toán Lời giải đã hoàn hảo chưa?</figcaption>
</figure>

Ta có $$OB = OE + EB$$; $$OD = OF + FD$$.

Mà $$OB = OD$$ nên $$BE = DF$$. $$(1)$$

Ta có

$$BF = BE + EF$$. $$(2)$$

$$DE = DF + FE$$. $$(3)$$

Từ $$(1)$$; $$(2)$$ và $$(3)$$ suy ra $$BF = DE$$.

*Theo bạn, lời giải trên đã hoàn hảo chưa?*

## Kết quả (TTT2 số 185+186): Lời giải đúng chưa?

**Lời bàn.** Lời giải đã đăng chỉ đúng khi $$OP \ge \dfrac{R}{\sqrt{2}}$$. Thật vậy vì diện tích lớn nhất của tam giác $$AOB$$ là $$\dfrac{R^2}{2}$$, khi $$OH = \dfrac{R}{\sqrt{2}}$$, nhưng $$OP \ge OH$$. Do đó khi $$OP < \dfrac{R}{\sqrt{2}}$$ thì $$OH < \dfrac{R}{\sqrt{2}}$$, như vậy $$AB > R\sqrt{2}$$, nên đẳng thức như lời giải không thể xảy ra.

Gọi $$H$$ là hình chiếu vuông góc của điểm $$O$$ lên đường thẳng $$d$$. Vì đường thẳng $$d$$ không đi qua tâm $$O$$ của đường tròn nên $$H$$ là trung điểm của đoạn thẳng $$AB$$, suy ra $$AH = BH = \dfrac{AB}{2}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/39-sai-o-dau-sua-cho-dung-loi-giai-da-hoan-hao-chua-fig2.svg" alt="Đường thẳng d cắt đường tròn tâm O tại A, B">
  <figcaption>Hình vẽ minh họa lời bàn</figcaption>
</figure>

- **TH1.** $$OP \ge \dfrac{R}{\sqrt{2}}$$ (Lời giải như TTT2 số 185+186).
- **TH2.** $$OP < \dfrac{R}{\sqrt{2}}$$.

Khi đó $$OH \le OP < \dfrac{R}{\sqrt{2}} \Rightarrow OH < \dfrac{R}{\sqrt{2}}$$.

Ta sẽ chứng minh

$$
S_{AOB} \le OP \cdot \sqrt{R^2 - OP^2}. \quad (1)
$$

Thật vậy:

$$
(1) \Leftrightarrow OH\sqrt{R^2 - OH^2} \le OP \cdot \sqrt{R^2 - OP^2}
$$

$$
\Leftrightarrow OH^2(R^2 - OH^2) \le OP^2(R^2 - OP^2)
$$

$$
\Leftrightarrow R^2(OH^2 - OP^2) - (OH^2 - OP^2)(OH^2 + OP^2) \le 0
$$

$$
\Leftrightarrow (OH^2 - OP^2)(R^2 - OH^2 - OP^2) \le 0. \quad (2)
$$

Vì $$OP < \dfrac{R}{\sqrt{2}}, OH < \dfrac{R}{\sqrt{2}}$$ nên $$OP^2 + OH^2 < R^2$$.

Từ đó suy ra $$R^2 - OP^2 - OH^2 > 0$$.

Vậy bất đẳng thức $$(2)$$ đúng.

Do đó $$S_{AOB} \le OP \cdot \sqrt{R^2 - OP^2}$$.

Suy ra diện tích tam giác $$AOB$$ lớn nhất là $$OP \cdot \sqrt{R^2 - OP^2}$$ khi tam giác $$AOB$$ cân tại $$O$$ và $$P$$ là trung điểm của $$AB$$.

**Nhận xét.** Đây là bài toán hay và khó, rất tiếc không có bạn nào phát hiện và giải quyết được trường hợp 2. Phần thưởng xin dồn vào kì sau.

**VI MẠNH TƯỜNG**
