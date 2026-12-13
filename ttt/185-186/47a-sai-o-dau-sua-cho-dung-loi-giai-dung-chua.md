---
layout: ttt_article
title: "Lời giải đúng chưa?"
issue: "185-186"
section: "Sai ở đâu? Sửa cho đúng"
author: "ThS. Đinh Văn Thư (GV. CĐSP Thái Bình, TP. Thái Bình, Thái Bình)"
pages: "47"
order: 470
---

**Bài toán.** Cho đường tròn tâm $$O$$, bán kính $$R$$ và điểm $$P$$ nằm bên trong đường tròn đó ($$P$$ không trùng $$O$$). Gọi $$d$$ là đường thẳng đi qua $$P$$ cắt đường tròn tại hai điểm phân biệt $$A, B$$ ($$d$$ không qua đi tâm $$O$$). Tìm diện tích lớn nhất của tam giác $$AOB$$ khi đường thẳng $$d$$ di động nhưng luôn đi qua $$P$$.

<figure class="ttt-figure">
  <img src="/public/ttt/185-186/figures/47a-sai-o-dau-sua-cho-dung-loi-giai-dung-chua-fig1.svg" alt="Đường tròn tâm O, đường thẳng d đi qua P cắt đường tròn tại A, B, OH vuông góc d" />
  <figcaption>Hình vẽ minh họa bài toán</figcaption>
</figure>

**Lời giải.** Gọi $$H$$ là hình chiếu vuông góc của điểm $$O$$ lên đường thẳng $$d$$. Ta có $$H$$ là trung điểm của đoạn thẳng $$AB$$, suy ra $$AH = HB = \frac{AB}{2}$$.

Xét tam giác vuông $$AHO$$ có

$$OH^2 = OA^2 - AH^2 = OA^2 - \left(\frac{AB}{2}\right)^2 = R^2 - \frac{AB^2}{4} \Rightarrow OH = \sqrt{R^2 - \frac{AB^2}{4}}.$$

Vậy diện tích của tam giác $$AOB$$ là

$$S_{AOB} = \frac{1}{2} OH \cdot AB = \frac{1}{2} AB \cdot \sqrt{R^2 - \frac{AB^2}{4}}.$$

Theo bất đẳng thức Cauchy ta có

$$S_{AOB} = \frac{1}{2} AB \cdot \sqrt{R^2 - \frac{AB^2}{4}} = \frac{AB}{2} \sqrt{R^2 - \frac{AB^2}{4}} \le \frac{1}{2} \cdot \left(\frac{AB^2}{4} + R^2 - \frac{AB^2}{4}\right) = \frac{R^2}{2}.$$

Suy ra $$S_{AOB} \le \frac{R^2}{2}$$.

Đẳng thức xảy ra khi và chỉ khi

$$\frac{AB}{2} = \sqrt{R^2 - \frac{AB^2}{4}} \Leftrightarrow \frac{AB^2}{4} = R^2 - \frac{AB^2}{4} \Leftrightarrow AB = R\sqrt{2}.$$

Suy ra diện tích lớn nhất của $$\triangle AOB$$ là $$\frac{R^2}{2}$$ khi tam giác $$AOB$$ vuông tại $$O$$.

*Theo bạn, lời giải trên đã hợp lí chưa? Tòa soạn đợi thư của bạn.*
