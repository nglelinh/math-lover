---
layout: ttt_article
title: "Sử dụng bài toán gốc trong chứng minh bài toán hình học"
slug: su-dung-bai-toan-goc-trong-chung-minh-bai-toan-hinh-hoc
section: "Học ra sao? Giải toán thế nào?"
author: "Hà Văn Nhân (GV. THCS Hoằng Xuân, Hoằng Hóa, Thanh Hóa)"
issue: "168-169"
month: 2
year: 2017
magazine_pages: "30-31"
lang: vi
permalink: /ttt/168-169/su-dung-bai-toan-goc-trong-chung-minh-bai-toan-hinh-hoc/
---

*Nhiều bài toán hình học hay và khó được phát triển từ bài toán gốc. Để giải các bài toán đó ta cần biết vận dụng bài toán gốc một cách hợp lí. Bài viết này chúng tôi sẽ đưa ra một số bài toán được sáng tác từ bài toán gốc và cách vận dụng bài toán gốc để giải các bài toán đó.*

**Bài toán 1.** Cho các đoạn thẳng $$AC$$ và $$BD$$ cắt nhau ở $$O$$ sao cho $$AB$$ song song với $$CD$$. Đường thẳng qua $$O$$ song song với $$AB$$ cắt $$BC$$ ở $$E$$. Chứng minh rằng

$$\frac{1}{OE} = \frac{1}{AB} + \frac{1}{CD}.$$

<figure class="ttt-figure">
  <img src="/public/ttt/168-169/figures/su-dung-bai-toan-goc-trong-chung-minh-bai-toan-hinh-hoc-fig1.svg" alt="Hình vẽ Bài toán 1 với AB song song CD song song OE">
  <figcaption>Hình vẽ Bài toán 1</figcaption>
</figure>

*Lời giải.* Ta có $$AB \parallel CD \parallel OE$$ và $$EB + EC = BC$$.

Theo định lí Thales ta có

$$\frac{OE}{AB} = \frac{EC}{BC} \quad (1); \qquad \frac{OE}{CD} = \frac{EB}{BC}. \quad (2)$$

Cộng vế theo vế của $$(1)$$ và $$(2)$$ ta có

$$\frac{OE}{AB} + \frac{OE}{CD} = \frac{EC}{BC} + \frac{EB}{BC} = \frac{EC + EB}{BC} = \frac{BC}{BC} = 1$$

$$\Rightarrow OE\left(\frac{1}{AB} + \frac{1}{CD}\right) = 1 \Rightarrow \frac{1}{OE} = \frac{1}{AB} + \frac{1}{CD}.$$

**Bài toán 2.** Cho hình thang $$ABCD$$ có $$AB \parallel CD$$. Gọi $$O$$ là giao điểm của $$AC$$ và $$BD$$. Đường thẳng qua $$O$$ song song với $$DC$$ cắt $$AD$$ và $$BC$$ thứ tự tại $$E$$ và $$F$$. Chứng minh rằng $$O$$ là trung điểm của $$EF$$.

<figure class="ttt-figure">
  <img src="/public/ttt/168-169/figures/su-dung-bai-toan-goc-trong-chung-minh-bai-toan-hinh-hoc-fig2.svg" alt="Hình thang ABCD với giao điểm O của hai đường chéo và EF song song DC qua O">
  <figcaption>Hình vẽ Bài toán 2</figcaption>
</figure>

*Lời giải.* Áp dụng bài toán 1 ta có

$$\frac{1}{OE} = \frac{1}{AB} + \frac{1}{CD} \quad (3); \qquad \frac{1}{OF} = \frac{1}{AB} + \frac{1}{CD}. \quad (4)$$

Từ $$(3)$$ và $$(4)$$ suy ra $$\frac{1}{OE} = \frac{1}{OF} \Rightarrow OE = OF$$.

Vậy $$O$$ là trung điểm của $$EF$$.

**Bài toán 3.** Cho tam giác $$ABC$$. Gọi $$M$$ và $$N$$ là hai điểm bất kì thứ tự thuộc cạnh $$AB$$ và $$AC$$ sao cho $$MN$$ song song với $$BC$$. Gọi $$O$$ là giao điểm của $$BN$$ và $$CM$$, $$P$$ là giao điểm của $$AO$$ và $$BC$$. Chứng minh rằng $$PB = PC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/168-169/figures/su-dung-bai-toan-goc-trong-chung-minh-bai-toan-hinh-hoc-fig3.svg" alt="Tam giác ABC với MN song song BC, giao điểm O của BN và CM, và EF song song BC qua O">
  <figcaption>Hình vẽ Bài toán 3</figcaption>
</figure>

*Nhận xét.* Trong bài toán này ta đã có hai đoạn thẳng song song là $$MN$$ và $$BC$$. Để sử dụng bài toán 1 và 2 ta phải tạo ra đường thẳng song song với $$MN$$ và $$BC$$ đi qua giao điểm $$O$$ của $$BN$$ và $$CM$$.

*Lời giải.* Qua $$O$$ vẽ đường thẳng song song với $$BC$$, đường thẳng này cắt $$AB$$ và $$AC$$ lần lượt tại $$E$$ và $$F$$.

Theo bài toán 2, xét hình thang $$MNCB$$, ta có $$OE = OF$$.

Theo định lí Thales ta có

$$\frac{OE}{PB} = \frac{AO}{AP} \quad (5); \qquad \frac{OF}{PC} = \frac{AO}{AP}. \quad (6)$$

Từ $$(5)$$ và $$(6)$$ suy ra $$\frac{OE}{PB} = \frac{OF}{PC} \Rightarrow PB = PC$$.

**Bài toán 4.** Cho góc nhọn $$\widehat{xOy}$$. Gọi $$M$$ là điểm bất kì nằm trong góc đó. Xác định vị trí của đường thẳng $$d$$ đi qua $$M$$ cắt $$Ox$$ và $$Oy$$ lần lượt tại hai điểm $$A$$ và $$B$$ sao cho $$\frac{1}{MA} + \frac{1}{MB}$$ lớn nhất.

*Phân tích.* Trong bài toán này ta đã thấy để sử dụng bài toán 1 thì ta phải tạo ra hai đoạn thẳng song song là $$AM \parallel ON$$ và $$AO$$ cắt $$MN$$ tại $$D$$ (trong đó $$ON = MB$$). Từ $$D$$ vẽ $$DH \parallel MA \parallel ON$$ ($$H$$ thuộc $$OM$$).

*Lời giải.*

<figure class="ttt-figure">
  <img src="/public/ttt/168-169/figures/su-dung-bai-toan-goc-trong-chung-minh-bai-toan-hinh-hoc-fig4.svg" alt="Hình vẽ Bài toán 4 với góc nhọn xOy, điểm M và đường thẳng d">
  <figcaption>Hình vẽ Bài toán 4</figcaption>
</figure>

Qua $$M$$ kẻ đường thẳng song song với $$Oy$$ cắt $$Ox$$ tại $$D$$, qua $$O$$ kẻ đường thẳng song song với $$AB$$ cắt $$DM$$ tại $$N$$.

Ta có tứ giác $$MNOB$$ là hình bình hành nên $$MB = NO$$.

Đường thẳng qua $$D$$ song song với $$AB$$ cắt $$OM$$ tại $$H$$. Hạ $$DK$$ vuông góc với $$OM$$ tại $$K$$.

Ta có đoạn thẳng $$DK$$ không đổi (vì $$M$$ cố định nên $$D$$ và $$K$$ cố định).

Theo bài toán 1 ta có

$$\frac{1}{MA} + \frac{1}{MB} = \frac{1}{MA} + \frac{1}{ON} = \frac{1}{DH} \le \frac{1}{DK}.$$

Suy ra $$\frac{1}{MA} + \frac{1}{MB}$$ lớn nhất khi $$H$$ trùng với $$K$$.

Vậy khi $$d \perp OM$$ thì $$\frac{1}{MA} + \frac{1}{MB} = \frac{1}{DK}$$ lớn nhất.

**Bài toán 5.** Cho góc $$\widehat{xOy}$$ có tia phân giác $$Oz$$. Gọi $$M$$ là điểm cố định trên tia $$Oz$$. Một đường thẳng $$d$$ thay đổi qua $$M$$ cắt các tia $$Ox$$ và $$Oy$$ lần lượt tại $$A$$ và $$B$$. Chứng minh rằng $$\frac{1}{OA} + \frac{1}{OB}$$ không đổi.

<figure class="ttt-figure">
  <img src="/public/ttt/168-169/figures/su-dung-bai-toan-goc-trong-chung-minh-bai-toan-hinh-hoc-fig5.svg" alt="Góc xOy có tia phân giác Oz, điểm M trên Oz và các đoạn song song AC, MD">
  <figcaption>Hình vẽ Bài toán 5</figcaption>
</figure>

*Lời giải.* Qua $$A$$ vẽ đường thẳng song song với tia $$Oy$$ cắt tia $$Oz$$ tại $$C$$. Đường thẳng qua $$M$$ song song với $$AC$$ cắt tia $$Ox$$ tại $$D$$.

Ta có $$\widehat{xOz} = \widehat{yOz} = \widehat{OCA}$$.

Suy ra $$\triangle AOC$$ cân tại $$A$$, từ đó $$OA = AC$$.

Áp dụng bài toán 1 ta có

$$\frac{1}{OA} + \frac{1}{OB} = \frac{1}{AC} + \frac{1}{OB} = \frac{1}{MD}.$$

Vì điểm $$M$$ cố định và $$MD \parallel Oy$$ nên điểm $$D$$ cố định, từ đó $$MD$$ không đổi.

Vậy $$\frac{1}{OA} + \frac{1}{OB}$$ không đổi.

## Bài tập

**Bài 1.** Cho đoạn thẳng $$AB$$ và đường thẳng $$d$$ song song với $$AB$$. Hãy xác định trung điểm $$M$$ của $$AB$$ mà chỉ dùng thước thẳng.

**Bài 2.** Cho nửa đường tròn tâm $$O$$ đường kính $$AB$$. Kẻ hai tiếp tuyến $$Ax$$ và $$By$$ của nửa đường tròn thuộc cùng nửa mặt phẳng bờ $$AB$$ chứa nửa đường tròn. Tiếp tuyến tại $$M$$ của nửa đường tròn cắt $$Ax$$ và $$By$$ thứ tự tại $$D$$ và $$C$$. $$AC$$ cắt $$BD$$ tại $$I$$, $$MI$$ cắt $$AB$$ tại $$H$$. Chứng minh rằng $$I$$ là trung điểm của $$MH$$.
