---
layout: ttt_article
title: "Cắt giấy để được hình có diện tích lớn nhất"
issue: "180-181"
section: "Học ra sao? Giải toán thế nào?"
author: "Nguyễn Đức Tấn"
pages: "12–13"
order: 120
---

**NGUYỄN ĐỨC TẤN**  
*(TP. Hồ Chí Minh)*

*Trong thực tế cuộc sống nhiều khi chúng ta phải giải quyết vấn đề: Có một tờ giấy cho trước cần cắt để được một hình theo yêu cầu và có diện tích lớn nhất. Một số bạn thực hành theo thói quen nhưng không biết giải thích là tại sao, cũng có khi không biết mình cắt có đúng không. Bài viết này sẽ giới thiệu cùng bạn đọc một số bài toán minh họa.*

**Bài toán 1.** Cho một mảnh giấy hình tam giác nhọn. Hãy cắt mảnh giấy này để được một hình chữ nhật (các đỉnh của hình chữ nhật nằm trên cạnh của tam giác) có diện tích lớn nhất.

**Hướng dẫn.**

<figure class="ttt-figure">
  <img src="/public/ttt/180-181/figures/cat-giay-de-duoc-hinh-co-dien-tich-lon-nhat-fig1.svg" alt="Tam giác nhọn ABC với đường cao AK và hình chữ nhật nội tiếp EFGH">
  <figcaption>Hình chữ nhật \(EFGH\) nội tiếp tam giác nhọn \(ABC\).</figcaption>
</figure>

Vẽ $$AK \perp BC$$ tại $$K$$.

Tam giác $$ABK$$ có $$EH \parallel AK$$ nên $$\dfrac{EH}{AK} = \dfrac{BE}{AB}$$.

Tam giác $$ABC$$ có $$EF \parallel BC$$ nên $$\dfrac{EF}{BC} = \dfrac{AE}{AB}$$.

Do đó $$\dfrac{EH}{AK} + \dfrac{EF}{BC} = \dfrac{BE + AE}{AB} = 1$$.

Áp dụng bất đẳng thức AM-GM cho hai số không âm ta có

$$1 = \frac{EH}{AK} + \frac{EF}{BC} \ge 2\sqrt{\frac{EH}{AK} \cdot \frac{EF}{BC}} = 2\sqrt{\frac{S_{EFGH}}{2S_{ABC}}}.$$

Suy ra $$S_{EFGH} \le \dfrac{1}{2} S_{ABC}$$.

Đẳng thức xảy ra khi $$\dfrac{EH}{AK} = \dfrac{EF}{BC} \Leftrightarrow E, F, G, H$$ thứ tự là trung điểm của $$AB, AC, CK, BK$$.

Từ đó ta có cách cắt thỏa mãn đề bài.

**Bài toán 2.** Cho một mảnh giấy hình tròn. Hãy cắt mảnh giấy đã cho để được một mảnh giấy hình tam giác có diện tích lớn nhất.

**Hướng dẫn.**

*Nhận xét 1.* Hình tam giác nằm trong một hình tròn có diện tích lớn nhất thì các đỉnh của nó phải nằm trên đường tròn biên của hình tròn đó.

Thật vậy, nếu tam giác $$ABC$$ có đỉnh nằm bên trong hình tròn thì khi kéo dài một cạnh $$AB$$ về phía ngoài tam giác và cắt đường tròn biên tại $$D$$ sẽ được tam giác $$ACD$$ có diện tích lớn hơn diện tích $$\triangle ABC$$.

Trở lại bài toán. Xét $$\triangle ABC$$ nội tiếp đường tròn tâm $$O$$ bán kính $$R$$ và $$\widehat{BAC}$$ lớn nhất.

<figure class="ttt-figure">
  <img src="/public/ttt/180-181/figures/cat-giay-de-duoc-hinh-co-dien-tich-lon-nhat-fig2.svg" alt="Tam giác ABC nội tiếp đường tròn tâm O bán kính R với AH vuông góc BC và OK vuông góc BC">
  <figcaption>Tam giác \(ABC\) nội tiếp đường tròn \((O; R)\).</figcaption>
</figure>

Vẽ $$AH \perp BC$$ tại $$H$$ thuộc $$BC$$, $$OK \perp BC$$ tại $$K$$. Đặt $$OK = x$$.

Ta có $$BC = 2BK = 2\sqrt{R^2 - x^2}$$.

$$AH \le AK;\ AK \le OA + OK$$.

Do đó $$AH \le R + x$$.

Áp dụng bất đẳng thức AM-GM ta có

$$S_{ABC} = \frac{1}{2} AH \cdot BC \le (R + x)\sqrt{R^2 - x^2} = \frac{1}{\sqrt{3}}\sqrt{(R + x)(R + x)(R + x)(3R - 3x)}$$

$$\le \frac{1}{\sqrt{3}}\sqrt{\left(\frac{R + x + R + x + R + x + 3R - 3x}{4}\right)^4} = \frac{3\sqrt{3}R^2}{4}.$$

Đẳng thức xảy ra khi $$R + x = 3R - 3x$$; $$H$$ trùng với $$K$$ và $$O$$ nằm giữa $$A$$ và $$K$$ khi và chỉ khi $$\triangle ABC$$ đều.

Từ đó ta suy ra cách cắt thỏa mãn đề bài.

**Bài toán 3.** Cho một mảnh giấy hình tam giác. Hãy cắt mảnh giấy đó để được một hình tròn có diện tích lớn nhất.

**Hướng dẫn.**

*Nhận xét 2.* Hình tròn nằm trong một tam giác có diện tích lớn nhất thì hình tròn đó có (ít nhất) một điểm chung với hai cạnh của tam giác.

Chứng minh nhận xét này dành cho bạn đọc.

<figure class="ttt-figure">
  <img src="/public/ttt/180-181/figures/cat-giay-de-duoc-hinh-co-dien-tich-lon-nhat-fig3.svg" alt="Đường tròn nội tiếp (O) của tam giác ABC tiếp xúc với các cạnh tại D, E, F">
  <figcaption>Đường tròn nội tiếp \((O)\) của tam giác \(ABC\).</figcaption>
</figure>

Đường tròn $$(O)$$ có nhiều nhất một điểm chung với một cạnh của tam giác và $$OD = OE = OF$$. Do đó bán kính của hình tròn có diện tích lớn nhất bằng bán kính của đường tròn nội tiếp tam giác $$ABC$$.

Từ đó ta suy ra cách cắt thỏa mãn đề bài.

**Bài toán 4.** Cho một mảnh giấy hình tròn. Hãy cắt mảnh giấy đó để được một mảnh giấy hình tứ giác có diện tích lớn nhất.

**Hướng dẫn.** Ta có nhận xét tương tự như nhận xét 1.

Xét tứ giác $$ABCD$$ nội tiếp đường tròn tâm $$O$$ bán kính $$R$$.

<figure class="ttt-figure">
  <img src="/public/ttt/180-181/figures/cat-giay-de-duoc-hinh-co-dien-tich-lon-nhat-fig4.svg" alt="Tứ giác ABCD nội tiếp đường tròn (O) với đường cao AH, CK hạ xuống BD và L là giao điểm AC, BD">
  <figcaption>Tứ giác \(ABCD\) nội tiếp đường tròn \((O; R)\).</figcaption>
</figure>

Vẽ $$AH \perp BD$$ tại $$H$$, $$CK \perp BD$$ tại $$K$$.

Gọi $$L$$ là giao điểm của $$AC$$ và $$BD$$.

Ta có $$AH \le AL,\ CK \le CL$$.

Do đó $$AH + CK \le AC;\ AC \le 2R;\ BD \le 2R$$.

Suy ra

$$S_{ABCD} = S_{ABD} + S_{CBD} = \frac{1}{2} \cdot BD \cdot AH + \frac{1}{2} \cdot BD \cdot CK$$

$$= \frac{1}{2} \cdot BD(AH + CK) \le \frac{1}{2} BD \cdot AC \le \frac{1}{2} \cdot 2R \cdot 2R = 2R^2.$$

Đẳng thức xảy ra khi $$H, K, L$$ trùng nhau và $$AC = BD = 2R$$, tức là $$AC \perp BD$$ và $$AC = BD = 2R$$, tức là tứ giác $$ABCD$$ là hình vuông.

Từ đó ta có cách cắt thỏa mãn đề bài.

*Ta nhận thấy bài toán 3 là bài toán ngược của bài toán 2. Bạn hãy giải bài toán ngược của bài toán 1 và bài toán ngược của bài toán 4 dưới đây.*

**Bài toán 5.** Cho một mảnh giấy hình chữ nhật. Hãy cắt mảnh giấy này để được một hình tam giác có diện tích lớn nhất.

**Bài toán 6.** Cho một mảnh giấy hình tứ giác. Hãy cắt mảnh giấy này để được một mảnh giấy hình tròn có diện tích lớn nhất.

*Các bạn hãy sáng tạo các bài toán mới về cực trị hình học: cắt mảnh giấy (hình vuông, hình bình hành, ...) để được một hình có diện tích lớn nhất nhé.*
