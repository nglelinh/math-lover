---
layout: ttt_article
title: "Vì sao thừa nghiệm?"
issue: "147-148"
order: 140
pages: "14"
section: "Sai ở đâu? Sửa cho đúng"
author: "Vũ Duy Dĩnh, Anh Kính Lúp"
---

## Kì này: Vì sao thừa nghiệm?

**Bài toán.** Giải phương trình $$\sqrt{x^2 + 3x + 5} - \sqrt{x^2 + x + 2} = 2x + 3$$.

**Lời giải.** Ta có $$x^2 + 3x + 5 = \left(x + \frac{3}{2}\right)^2 + \frac{11}{4} > 0$$, $$x^2 + x + 2 = \left(x + \frac{1}{2}\right)^2 + \frac{7}{4} > 0$$.

Do đó ĐKXĐ: $$\mathbb{R}$$. Đặt $$a = \sqrt{x^2 + 3x + 5}$$, $$b = \sqrt{x^2 + x + 2}$$.

Ta có $$a^2 - b^2 = 2x + 3$$ và $$a - b = 2x + 3$$. Suy ra $$a^2 - b^2 = a - b \Leftrightarrow (a - b)(a + b - 1) = 0$$.

**TH1.** $$a = b$$. Ta được $$\sqrt{x^2 + 3x + 5} = \sqrt{x^2 + x + 2} \Leftrightarrow x^2 + 3x + 5 = x^2 + x + 2 \Leftrightarrow x = -\frac{3}{2}$$.

**TH2.** $$a + b = 1$$. Kết hợp với $$a - b = 2x + 3$$ ta được $$a = x + 2$$ hay $$\sqrt{x^2 + 3x + 5} = x + 2$$.

Điều kiện $$x \ge -2$$.

Bình phương hai vế ta được $$x^2 + 3x + 5 = (x + 2)^2 \Leftrightarrow x^2 + 3x + 5 = x^2 + 4x + 4 \Leftrightarrow x = 1$$.

Vậy nghiệm của phương trình là $$x = -\frac{3}{2}$$; $$x = 1$$.

*Khi thử nghiệm ta thấy $$x = 1$$ không thỏa mãn. Vì sao lời giải lại thừa nghiệm?*

*Vũ Duy Dĩnh (GV. THCS Phú Thái, Kim Thành, Hải Dương)*

## Kết quả (TTT2 số 145): Đã hoàn chỉnh chưa?

**Nhận xét.** Lời giải đã cho sai ở chỗ chưa xét hết các trường hợp của $$(O), (O')$$ và vội kết luận $$A$$ nằm giữa $$B, C$$.

<figure class="ttt-figure">
  <img src="/public/ttt/147-148/figures/vi-sao-thua-nghiem-fig1.svg" alt="Trường hợp 1: A nằm giữa B và C">
  <figcaption>Trường hợp 1: \(A\) thuộc đoạn thẳng \(BC\).</figcaption>
</figure>

<figure class="ttt-figure">
  <img src="/public/ttt/147-148/figures/vi-sao-thua-nghiem-fig2.svg" alt="Trường hợp 2: A nằm ngoài đoạn thẳng BC">
  <figcaption>Trường hợp 2: \(A\) nằm ngoài đoạn thẳng \(BC\).</figcaption>
</figure>

**Lời giải đúng.** Ta xét hai trường hợp sau.

**TH1.** $$A$$ thuộc đoạn thẳng $$BC$$ thì giải như bài đã làm, ta có $$AB + AC = BC \le EF$$.

$$AB + AC = EF$$ khi và chỉ khi $$d \perp AD$$ tại $$A$$.

**TH2.** $$A$$ nằm ngoài đoạn thẳng $$BC$$.

Gọi $$M$$ là trung điểm $$BC$$.

Ta có $$AB + AC = 2AM$$.

Gọi $$I$$ là trung điểm $$EF$$.

Ta chứng minh được $$EB, FC, IM$$ cùng vuông góc với $$AB$$.

Do đó $$AM \le AI$$. Suy ra $$AB + AC = 2AM \le 2AI$$.

$$AB + AC = 2AI$$ khi và chỉ khi $$d$$ đi qua $$I$$.

Đến đây, so sánh $$EF$$ và $$2AI$$ ta dẫn đến kết luận về vị trí cần tìm của $$d$$.

**Kết luận.**

- Nếu $$\angle OAO' > 90^\circ$$ thì $$EF > 2AI$$. Khi đó $$AB + AC$$ lớn nhất bằng $$EF$$, xảy ra khi và chỉ khi $$d \perp AD$$ tại $$A$$.
- Nếu $$\angle OAO' < 90^\circ$$ thì $$EF < 2AI$$. Khi đó $$AB + AC$$ lớn nhất bằng $$2AI$$, xảy ra khi và chỉ khi $$d$$ đi qua $$I$$.
- Nếu $$\angle OAO' = 90^\circ$$ thì $$EF = 2AI$$. Khi đó $$AB + AC$$ lớn nhất bằng $$EF$$ và $$2AI$$, xảy ra khi và chỉ khi $$d \perp AD$$ tại $$A$$ hoặc $$(d)$$ đi qua $$I$$.

**Nhận xét.** Vì chưa xét kĩ các khả năng nên không bạn nào giải trọn vẹn được bài toán này. Phần thưởng kì này gác lại kì sau.

*Anh Kính Lúp*
