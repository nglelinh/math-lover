---
layout: ttt_article
title: "Chứng minh đường tròn đi qua điểm cố định"
issue: "278-279"
section: "Học ra sao?"
author: "Nguyễn Đức Trường (Trường THCS Đa Tốn, Bát Tràng, Hà Nội)"
pages: "37-42"
permalink: /ttt/278-279/37-chung-minh-duong-tron-di-qua-diem-co-dinh/
---

Bài toán về chứng minh đường tròn đi qua điểm cố định là bài toán khó, cần phải có kỹ năng phân tích bài toán, tìm tòi một cách sâu sắc để tìm ra được lời giải. Thông thường đối với dạng toán này, chúng ta suy luận theo các bước như sau:

**Bước 1. Tìm hiểu đề toán.**
- Xác định yếu tố cố định: điểm, đường,...
- Xác định yếu tố chuyển động: điểm, đường,...
- Xác định yếu tố không đổi: độ dài đoạn thẳng, số đo góc,...
- Xác định các quan hệ không đổi: song song, vuông góc, thẳng hàng, đồng quy,...

**Bước 2. Dự đoán, xác định điểm cố định.**
Để xác định điểm cố định, ta chọn một vài vị trí đặc biệt và tìm giao điểm $$S$$ của chúng. Dự đoán điểm cố định là $$S$$.

**Bước 3. Tìm hướng giải.**
Dựa vào giả thiết để tìm mối quan hệ giữa điểm cố định $$S$$ (dự đoán) và các yếu tố khác của đề bài. Điểm cố định $$S$$ của bài thông thường thuộc một đường cố định, cách một điểm cố định (đã có) một khoảng cách không đổi,...

## Ví dụ 1

Cho đường tròn tâm $$O$$ đường kính $$AD$$. Kẻ hai dây cung $$AC$$ và $$DB$$ thay đổi, sao cho chúng cắt nhau tại điểm $$H$$ nằm trong đường tròn. Gọi $$E$$ là hình chiếu vuông góc của $$H$$ xuống $$AD$$. Chứng minh rằng đường tròn ngoại tiếp tam giác $$BCE$$ luôn đi qua một điểm cố định.

**Tìm hiểu đề toán**
- Yếu tố cố định: Đường tròn $$(O)$$, các điểm $$A, O, D$$.
- Yếu tố di động: Các điểm $$B, C$$, kéo theo điểm $$H, E$$ cũng di động.
- Quan hệ không đổi: $$AB \perp BD,\ AC \perp CD,\ HE \perp AD$$.

**Dự đoán điểm cố định**
Khi vẽ đường tròn ngoại tiếp tam giác $$BCE$$, nhận thấy đường tròn này có vẻ đi qua $$O$$, suy ra dự đoán điểm $$O$$ là điểm cố định mà đường tròn ngoại tiếp tam giác $$BCE$$ đi qua.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/chung-minh-duong-tron-di-qua-diem-co-dinh-fig1.svg" alt="Hình vẽ Ví dụ 1" />
  <figcaption>Hình vẽ Ví dụ 1: Đường tròn ngoại tiếp tam giác \(BCE\) đi qua điểm cố định \(O\).</figcaption>
</figure>

**Tìm hướng giải**
Suy luận tự nhiên, chúng ta cần chứng minh tứ giác $$BCEO$$ nội tiếp.

**Lời giải.** Các tứ giác $$ABHE,\ CDEH,\ ABCD$$ nội tiếp nên ta có $$\widehat{BEH} = \widehat{BAH} = \widehat{CDH} = \widehat{CEH}$$, suy ra $$\widehat{BEC} = \widehat{BEH} + \widehat{CEH} = 2\widehat{BAC} = \widehat{BOC}$$.

Do đó tứ giác $$BCEO$$ nội tiếp.

Vậy đường tròn ngoại tiếp tam giác $$BCE$$ luôn đi qua điểm $$O$$ cố định.

**Nhận xét.** Bản chất của bài toán là chứng minh tứ giác $$BCEO$$ nội tiếp. Kinh nghiệm nhận thấy: Để chứng minh đường tròn đi qua điểm cố định, thông thường đưa về chứng minh một tứ giác nội tiếp, trong đó có một đỉnh là điểm cố định.

## Ví dụ 2

Cho điểm $$M$$ cố định nằm ngoài đường tròn $$(O; R)$$ sao cho $$OM = 2R$$. Vẽ đường kính $$AB$$ thay đổi của đường tròn $$(O; R)$$ sao cho $$A, B, M$$ không thẳng hàng. Chứng minh rằng đường tròn ngoại tiếp tam giác $$MAB$$ luôn đi qua một điểm cố định.

**Tìm hiểu đề toán**
- Yếu tố cố định: Điểm $$M$$, đường tròn $$(O; R)$$.
- Yếu tố di động: Đường kính $$AB$$.
- Quan hệ không đổi: $$AB = OM = 2R$$.

**Dự đoán điểm cố định**
Vẽ hai vị trí của đường kính $$AB$$ và $$A_1B_1$$, vẽ đường tròn ngoại tiếp của các tam giác $$MAB$$ và $$MA_1B_1$$, chúng giao nhau tại $$S$$. Dự đoán $$S$$ là điểm cố định.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/chung-minh-duong-tron-di-qua-diem-co-dinh-fig2.svg" alt="Hình vẽ dự đoán điểm cố định Ví dụ 2" />
  <figcaption>Dự đoán điểm cố định \(S\) ở Ví dụ 2 qua hai vị trí đường kính \(AB, A_1B_1\).</figcaption>
</figure>

**Tìm hướng giải**
Quan sát hình vẽ, dự đoán ba điểm $$M, O, S$$ thẳng hàng. Vậy cần chỉ ra ba điểm $$M, O, S$$ thẳng hàng, sau đó tính độ dài $$OS$$ theo $$R$$.

**Lời giải.** Gọi $$S$$ là giao điểm của đường tròn ngoại tiếp tam giác $$MAB$$ và đường thẳng $$OM$$.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/chung-minh-duong-tron-di-qua-diem-co-dinh-fig3.svg" alt="Hình vẽ lời giải Ví dụ 2" />
  <figcaption>Hình vẽ lời giải Ví dụ 2: Tứ giác \(ASBM\) nội tiếp, suy ra \(OS = R/2\).</figcaption>
</figure>

Tứ giác $$ASBM$$ nội tiếp nên ta có

$$
OS = \frac{OA \cdot OB}{OM} = \frac{R^2}{2R} = \frac{R}{2}.
$$

Mà đường thẳng $$OM$$ cố định nên $$S$$ cố định.

Vậy đường tròn ngoại tiếp tam giác $$MAB$$ luôn đi qua điểm $$S$$ cố định.

**Nhận xét.** Có thể thay đổi câu hỏi của đề bài: Khi $$AB$$ thay đổi thì tâm đường tròn ngoại tiếp tam giác $$MAB$$ luôn nằm trên một đường thẳng cố định.

## Ví dụ 3

Cho nửa đường tròn tâm $$O$$ đường kính $$AB = 2R$$. $$C$$ là trung điểm của đoạn thẳng $$AO$$. Đường thẳng $$Cx$$ vuông góc với đường thẳng $$AB$$ và cắt nửa đường tròn trên tại $$I$$. $$K$$ là một điểm bất kì nằm trên đoạn thẳng $$CI$$ ($$K$$ khác $$C$$, $$K$$ khác $$I$$). Tia $$AK$$ cắt nửa đường tròn đã cho tại $$M$$, tia $$BM$$ cắt $$Cx$$ tại $$D$$. Chứng minh rằng khi $$K$$ di động trên đoạn thẳng $$CI$$ thì đường tròn ngoại tiếp tam giác $$AKD$$ luôn đi qua một điểm cố định khác điểm $$A$$.

**Tìm hiểu đề toán**
- Yếu tố cố định: Điểm $$A, B, C, I$$, nửa đường tròn $$(O; R)$$.
- Yếu tố di động: Điểm $$K$$, kéo theo điểm $$M, D$$.
- Quan hệ không đổi: $$AM \perp BM,\ AC \perp CD$$.

**Dự đoán điểm cố định**
Vẽ hai vị trí của $$K_1, K_2$$ ta được hai điểm $$D_1, D_2$$. Vẽ đường tròn ngoại tiếp của các tam giác $$AK_1D_1,\ AK_2D_2$$ chúng giao nhau tại $$S$$. Dự đoán $$S$$ là điểm cố định.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/chung-minh-duong-tron-di-qua-diem-co-dinh-fig4.svg" alt="Hình vẽ dự đoán điểm cố định Ví dụ 3" />
  <figcaption>Dự đoán điểm cố định \(S\) ở Ví dụ 3 qua hai vị trí \(K_1, K_2\).</figcaption>
</figure>

**Tìm hướng giải**
Quan sát hình vẽ, dự đoán $$S, A, C, B$$ thẳng hàng. Vậy cần tạo ra $$S$$ là giao điểm của đường tròn ngoại tiếp tam giác $$AKD$$ với đường thẳng $$AB$$, sau đó tính độ dài $$AS$$ hoặc $$CS, OS, BS$$ theo $$R$$.

**Lời giải.** Gọi $$S$$ là giao điểm của đường tròn ngoại tiếp $$AKD$$ với đường thẳng $$AB$$.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/chung-minh-duong-tron-di-qua-diem-co-dinh-fig5.svg" alt="Hình vẽ lời giải Ví dụ 3" />
  <figcaption>Hình vẽ lời giải Ví dụ 3: Tam giác \(DSB\) cân tại \(D\), suy ra \(CS = CB = 3R/2\).</figcaption>
</figure>

Các tứ giác $$AKDS$$ và $$BCKM$$ nội tiếp nên ta có $$\widehat{ASD} = \widehat{AKC} = \widehat{CBM}$$, suy ra tam giác $$DSB$$ cân tại $$D$$ nên $$CS = CB = \frac{3R}{2}$$.

Vậy $$S$$ là điểm cố định.

**Nhận xét.** Có thể thay đổi câu hỏi của đề bài: Khi $$K$$ di động thì tâm đường tròn ngoại tiếp tam giác $$AKD$$ luôn nằm trên một đường thẳng cố định. Câu hỏi chứng minh đường tròn cố định liên quan mật thiết với câu hỏi chứng minh tâm đường tròn ngoại tiếp nằm trên đường thẳng cố định.

## Ví dụ 4

Cho đường tròn tâm $$O$$ đường kính $$AB$$. Trên $$(O)$$ lấy điểm $$C$$ sao cho $$AC < BC$$. Trên đoạn thẳng $$OB$$ lấy điểm $$I$$ cố định ($$I$$ khác $$O, B$$). Đường thẳng qua $$I$$ vuông góc với $$AB$$ cắt $$BC, AC$$ theo thứ tự tại $$E, F$$. Chứng minh rằng khi $$C$$ di chuyển trên đường tròn $$(O)$$ thì đường tròn ngoại tiếp tam giác $$AEF$$ luôn đi qua một điểm cố định khác điểm $$A$$.

**Tìm hiểu đề toán**
- Yếu tố cố định: Đường tròn $$(O)$$, các điểm $$A, B, I$$, đường thẳng qua $$I$$ vuông góc với $$AB$$.
- Yếu tố di động: Điểm $$C$$, kéo theo các điểm $$E, F$$.
- Quan hệ không đổi: $$AB \perp IE,\ AC \perp BC$$.

**Dự đoán điểm cố định**
Vẽ hai vị trí của $$C$$ là $$C_1, C_2$$ ta được các điểm $$E_1, E_2$$ và $$F_1, F_2$$. Vẽ đường tròn ngoại tiếp của các tam giác $$AE_1F_1,\ AE_2F_2$$ chúng giao nhau tại $$S$$. Dự đoán $$S$$ là điểm cố định.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/chung-minh-duong-tron-di-qua-diem-co-dinh-fig6.svg" alt="Hình vẽ dự đoán điểm cố định Ví dụ 4" />
  <figcaption>Dự đoán điểm cố định \(S\) ở Ví dụ 4 qua hai vị trí \(C_1, C_2\).</figcaption>
</figure>

**Tìm hướng giải**
Quan sát hình vẽ, dự đoán $$S$$ thuộc đường kính $$AB$$. Vậy cần tạo ra $$S$$ là giao điểm của đường tròn ngoại tiếp tam giác $$AEF$$ với đường thẳng $$AB$$, sau đó tính độ dài $$BS$$ hoặc $$IS, OS, AS$$ theo $$R$$ và $$BI$$ hoặc $$AI$$.

**Lời giải.** Gọi $$S$$ là giao điểm của đường tròn ngoại tiếp tam giác $$AEF$$ với đường thẳng $$AB$$.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/chung-minh-duong-tron-di-qua-diem-co-dinh-fig7.svg" alt="Hình vẽ lời giải Ví dụ 4" />
  <figcaption>Hình vẽ lời giải Ví dụ 4: Tam giác \(ESB\) cân tại \(E\), suy ra \(IS = IB\).</figcaption>
</figure>

Tứ giác $$AFES$$ nội tiếp nên $$\widehat{ESB} = \widehat{AFI}$$.

Mà $$\widehat{AFI} = \widehat{EBS}$$ (cùng phụ với góc $$BAC$$) nên $$\widehat{ESB} = \widehat{EBS}$$, suy ra tam giác $$ESB$$ cân tại $$E$$ nên $$IS = IB$$.

Do đường kính $$AB$$ cố định, các điểm $$I, B$$ cố định nên $$S$$ cố định.

Vậy khi $$C$$ di chuyển trên đường tròn $$(O)$$ thì đường tròn ngoại tiếp tam giác $$AEF$$ luôn đi qua một điểm cố định $$S$$ khác điểm $$A$$.

**Nhận xét.** Có thể thay đổi câu hỏi của đề bài: Khi $$C$$ di động thì tâm đường tròn ngoại tiếp tam giác $$AEF$$ luôn nằm trên một đường thẳng cố định.

## Ví dụ 5

Cho đường tròn $$(O; R)$$ có dây $$BC$$ cố định. Điểm $$A$$ di động trên cung lớn $$BC$$ sao cho tam giác $$ABC$$ nhọn và $$AB \neq AC$$. Gọi $$AD, BE, CF$$ là các đường cao của tam giác $$ABC$$. Chứng minh rằng khi $$A$$ di động trên cung lớn $$BC$$ và thỏa mãn điều kiện đề bài thì đường tròn ngoại tiếp tam giác $$DEF$$ luôn đi qua một điểm cố định.

**Tìm hiểu đề toán**
- Yếu tố cố định: Đường tròn $$(O)$$, các điểm $$B, C$$.
- Yếu tố di động: Điểm $$A$$, kéo theo các điểm $$D, E, F$$.
- Quan hệ không đổi: $$AD \perp BC,\ BE \perp AC,\ CF \perp AB$$.

**Dự đoán điểm cố định**
Vẽ hai vị trí của $$A$$ là $$A_1, A_2$$ ta được hai tam giác $$D_1E_1F_1,\ D_2E_2F_2$$. Vẽ đường tròn ngoại tiếp hai tam giác này, chúng cắt nhau tại $$S$$, dự đoán $$S$$ là điểm cố định.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/chung-minh-duong-tron-di-qua-diem-co-dinh-fig8.svg" alt="Hình vẽ dự đoán điểm cố định Ví dụ 5" />
  <figcaption>Dự đoán điểm cố định \(S\) ở Ví dụ 5 qua hai vị trí \(A_1, A_2\).</figcaption>
</figure>

**Tìm hướng giải**
Quan sát hình vẽ, dự đoán $$S$$ là trung điểm cạnh $$BC$$. Do đó, suy luận tự nhiên, chúng ta gọi $$S$$ là trung điểm cạnh $$BC$$, sau đó chứng minh tứ giác $$DFES$$ nội tiếp.

**Lời giải.** Giả sử $$AB < AC$$. Gọi $$H$$ là trực tâm của tam giác $$ABC$$, $$S$$ là trung điểm cạnh $$BC$$ mà $$B, C$$ cố định nên $$S$$ cố định.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/chung-minh-duong-tron-di-qua-diem-co-dinh-fig9.svg" alt="Hình vẽ lời giải Ví dụ 5" />
  <figcaption>Hình vẽ lời giải Ví dụ 5: Tứ giác \(DSEF\) nội tiếp với \(S\) là trung điểm \(BC\).</figcaption>
</figure>

Các tứ giác $$CDHE,\ ACDF,\ AEHF$$ nội tiếp nên ta có $$\widehat{DEH} = \widehat{DCH} = \widehat{DAF} = \widehat{FEH}$$, suy ra $$\widehat{DEF} = 2\widehat{DCH}$$. (1)

Tam giác $$BCF$$ vuông tại $$F$$ có $$FS$$ là trung tuyến nên tam giác $$SCF$$ cân tại $$S$$, suy ra $$\widehat{DSF} = 2\widehat{SCF}$$. (2)

Từ (1) và (2) suy ra $$\widehat{DEF} = \widehat{DSF}$$ nên tứ giác $$DSEF$$ nội tiếp.

Vậy đường tròn ngoại tiếp tam giác $$DEF$$ luôn đi qua điểm $$S$$ cố định.

**Nhận xét.** Thực chất đây là hình ảnh của bài toán chín điểm cùng thuộc một đường tròn (Đường tròn Euler). Do vậy, chúng ta có thể sáng tạo bài toán mới từ một bài toán cũ.

## Ví dụ 6

Cho ba điểm cố định $$A, B, C$$ thẳng hàng theo thứ tự đó. Một đường tròn $$(O)$$ thay đổi nhưng luôn qua $$B$$ và $$C$$. Từ điểm $$A$$, kẻ các tiếp tuyến $$AM, AN$$ đến đường tròn. Đường thẳng $$MN$$ cắt $$AO$$ và $$AC$$ lần lượt tại $$H$$ và $$K$$. Chứng minh đường tròn ngoại tiếp tam giác $$OHK$$ luôn đi qua hai điểm cố định.

**Tìm hiểu đề toán**
- Yếu tố cố định: Điểm $$A, B, C$$.
- Yếu tố di động: Đường tròn $$(O)$$ thay đổi, kéo theo các điểm $$M, N, H$$.
- Quan hệ không đổi: $$AM \perp OM,\ AN \perp ON$$, điểm $$O$$ luôn nằm trên đường trung trực của $$BC$$, $$MN \perp OA$$.

**Dự đoán điểm cố định**
Lấy hai vị trí tâm $$O$$ là $$O_1, O_2$$ ta được các điểm $$M_1, M_2$$ và $$N_1, N_2$$. Nối $$M_1N_1,\ M_2N_2$$ chúng cắt $$AB$$ tại điểm $$K$$ (cùng cắt tại một điểm, dựa vào hình vẽ). Vẽ hai đường tròn ngoại tiếp các tam giác $$O_1H_1K,\ O_2H_2K$$ nhận thấy chúng cắt nhau tại $$K$$ và $$I$$, dự đoán hai điểm cố định là $$K$$ và $$I$$.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/chung-minh-duong-tron-di-qua-diem-co-dinh-fig10.svg" alt="Hình vẽ dự đoán hai điểm cố định Ví dụ 6" />
  <figcaption>Dự đoán hai điểm cố định \(K, I\) ở Ví dụ 6 qua hai vị trí tâm \(O_1, O_2\).</figcaption>
</figure>

**Tìm hướng giải**
Dựa vào hình vẽ, dự đoán điểm cố định $$I$$ là trung điểm của $$BC$$. Vì $$A, B, C$$ cố định, nên để chứng tỏ $$K$$ cố định, chúng ta cần biểu thị $$AK$$ theo các đoạn thẳng cố định.

**Lời giải.** Gọi $$I$$ là trung điểm $$BC$$ thì $$I$$ cố định và $$OI \perp BC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/chung-minh-duong-tron-di-qua-diem-co-dinh-fig11.svg" alt="Hình vẽ lời giải Ví dụ 6" />
  <figcaption>Hình vẽ lời giải Ví dụ 6: Tứ giác \(OIKH\) nội tiếp và \(AK \cdot AI = AB \cdot AC\).</figcaption>
</figure>

Các tam giác $$AHK$$ và $$AIO$$ đồng dạng nên $$AH \cdot AO = AK \cdot AI$$.

Lại có $$AH \cdot AO = AM^2 = AB \cdot AC$$.

Do đó $$AK \cdot AI = AB \cdot AC$$, suy ra

$$
AK = \frac{AB \cdot AC}{AI}.
$$

Mà $$AB, AC, AI$$ cố định nên $$AK$$ không đổi, suy ra $$K$$ cố định.

Tứ giác $$OIKH$$ nội tiếp nên đường tròn ngoại tiếp tam giác $$OHK$$ luôn đi qua $$K$$ và $$I$$ cố định.

**Nhận xét.** Ngoài điểm dễ phán đoán, điểm còn lại ta thường chứng minh điểm đó nằm trên một đường thẳng cố định và cách điểm cố định một khoảng cách không đổi. Đẳng thức tích là một công cụ hữu hiệu.

Có thể thay đổi yêu cầu bài toán: Chứng minh rằng khi đường tròn $$(O)$$ thay đổi vẫn thỏa mãn yêu cầu đề bài thì tâm đường tròn ngoại tiếp tam giác $$OHK$$ luôn nằm trên một đường thẳng cố định. Bản chất của bài toán chứng minh tâm đường tròn ngoại tiếp tam giác luôn nằm trên một đường thẳng cố định là chứng minh đường tròn ngoại tiếp tam giác luôn đi qua hai điểm cố định.

## Một số bài toán vận dụng

**Bài 1.** Cho $$BC$$ là dây cung cố định khác đường kính của đường tròn $$(O; R)$$, $$A$$ là điểm di động trên cung lớn $$BC$$ ($$A$$ không trùng $$B, C$$). Gọi $$AD, BE, CF$$ là các đường cao của tam giác $$ABC$$; $$EF$$ cắt $$BC$$ tại $$P$$. Qua $$D$$ kẻ đường thẳng song song với $$EF$$ cắt $$AC$$ tại $$Q$$ và cắt $$AB$$ tại $$R$$.
- a) Chứng minh tứ giác $$BQCR$$ nội tiếp.
- b) Gọi $$M$$ là trung điểm cạnh $$BC$$. Chứng minh các tam giác $$EPM$$ và $$DEM$$ đồng dạng.
- c) Chứng minh rằng đường tròn ngoại tiếp tam giác $$PQR$$ luôn đi qua một điểm cố định.

*(Thi học sinh giỏi lớp 9, tỉnh Phú Thọ, năm học 2014 - 2015)*

**Bài 2.** Cho tam giác $$ABC$$ nội tiếp đường tròn $$\omega$$ và điểm $$I$$ là tâm đường tròn nội tiếp của tam giác đó. Các điểm $$A', B', C'$$ lần lượt là giao của $$AI, BI, CI$$ với $$\omega$$. Trên cung $$AC$$ của $$\omega$$ không chứa đỉnh $$B$$, lấy điểm $$D$$ bất kì. Gọi $$E$$ là giao của $$DC'$$ với $$AA'$$, $$F$$ là giao của $$DA'$$ với $$CC'$$. Chứng minh rằng:
- a) $$I$$ là trực tâm của tam giác $$A'B'C'$$.
- b) Tứ giác $$DEIF$$ nội tiếp một đường tròn.
- c) Tâm đường tròn ngoại tiếp tam giác $$DEF$$ luôn thuộc một đường thẳng cố định.

**Bài 3.** Cho đường tròn $$(O; R)$$ và đường thẳng $$d$$ không đi qua $$O$$ cắt đường tròn $$(O)$$ tại hai điểm $$A$$ và $$B$$. Từ một điểm $$M$$ tùy ý trên đường thẳng $$d$$ và ở ngoài đường tròn $$(O)$$ vẽ hai tiếp tuyến $$MN$$ và $$MP$$ với đường tròn $$(O)$$ ($$N, P$$ là hai tiếp điểm).
- a) Chứng minh rằng $$MN^2 = MP^2 = MA \cdot MB$$.
- b) Dựng vị trí điểm $$M$$ trên đường thẳng $$d$$ sao cho tứ giác $$MNOP$$ là hình vuông.
- c) Chứng minh rằng tâm của đường tròn nội tiếp và tâm của đường tròn ngoại tiếp tam giác $$MNP$$ lần lượt chạy trên hai đường cố định khi $$M$$ di động trên đường thẳng $$d$$.

**Bài 4.** Cho đường tròn tâm $$(O)$$ và điểm $$A$$ khác $$O$$ nằm trong đường tròn. Một đường thẳng thay đổi đi qua $$A$$ nhưng không đi qua $$O$$ cắt đường tròn tại $$M, N$$. Chứng minh rằng đường tròn ngoại tiếp tam giác $$OMN$$ luôn đi qua một điểm cố định khác $$O$$.

**Bài 5.** Cho đường tròn $$(O; R)$$ và điểm $$A$$ cố định với $$OA = 2R$$. Đường kính $$BC$$ quay quanh $$O$$ sao cho ba điểm $$A, B, C$$ không thẳng hàng. Đường tròn ngoại tiếp tam giác $$ABC$$ cắt đường thẳng $$OA$$ tại điểm thứ hai là $$I$$. Đường thẳng $$AB, AC$$ lại cắt đường tròn $$(O; R)$$ lần lượt tại $$D$$ và $$E$$. Nối $$DE$$ cắt đường thẳng $$OA$$ tại $$K$$. Chứng minh rằng đường tròn ngoại tiếp tam giác $$ADE$$ luôn đi qua một điểm cố định khác $$A$$ khi $$BC$$ quay quanh $$O$$.

**Bài 6.** Cho tam giác $$ABC$$ vuông tại $$C$$ và $$BC < AC$$. Gọi $$I$$ là điểm trên $$AB$$ và $$IB < IA$$. Kẻ đường thẳng $$d$$ đi qua $$I$$ và vuông góc với $$AB$$. Gọi giao điểm của $$d$$ với $$AC, BC$$ là $$F$$ và $$E$$. Cho $$C$$ thay đổi sao cho $$\widehat{BCA} = 90^\circ$$. Chứng minh rằng đường tròn ngoại tiếp tam giác $$AEF$$ luôn đi qua hai điểm cố định và tâm đường tròn nằm trên đường thẳng cố định.

**Bài 7.** Cho đường tròn $$(O)$$, $$AB$$ là một dây cung cố định và $$E$$ là trung điểm của $$AB$$. Một đường thẳng thay đổi qua $$A$$ cắt đường tròn tâm $$O$$ bán kính $$OE$$ tại $$P$$ và $$Q$$. Chứng minh rằng tích $$AP \cdot AQ$$ không đổi và đường tròn ngoại tiếp tam giác $$BPQ$$ luôn đi qua một điểm cố định.

**Bài 8.** Từ điểm $$A$$ nằm ngoài đường tròn $$(O)$$ vẽ cát tuyến $$ABC$$ ($$B, C$$ thuộc $$(O)$$). Chứng minh rằng khi cát tuyến thay đổi thì tâm đường tròn ngoại tiếp tam giác $$OBC$$ luôn thuộc một đường thẳng cố định.

**Bài 9.** Cho đường tròn $$(O)$$ và một điểm $$S$$ cố định nằm ngoài đường tròn. $$AB$$ là đường kính thay đổi. $$SA, SB$$ cắt $$(O)$$ tại $$C$$ và $$D$$.
- a) Chứng minh đường tròn ngoại tiếp tam giác $$SAB$$ luôn đi qua một điểm cố định.
- b) Chứng minh $$CD$$ luôn đi qua một điểm cố định.
