---
layout: ttt_article
title: "Chứng minh đường thẳng đi qua điểm cố định"
issue: "272-273"
section: "Học ra sao?"
author: "Nguyễn Đức Trường (Trường THCS Đa Tốn, Gia Lâm, Hà Nội)"
pages: "37-42"
permalink: /ttt/272-273/37-chung-minh-duong-thang-di-qua-diem-co-dinh/
---

Bài toán về chứng minh đường thẳng đi qua điểm cố định là bài toán khó, cần phải có kỹ năng phân tích bài toán, tìm tòi một cách sâu sắc để tìm ra được lời giải. Thông thường đối với dạng toán này, chúng ta suy luận theo các bước như sau:

**Bước 1. Tìm hiểu đề toán.**
- Xác định yếu tố cố định: điểm, đường,...
- Xác định yếu tố chuyển động: điểm, đường,...
- Xác định yếu tố không đổi: độ dài đoạn thẳng, số đo góc,...
- Xác định các quan hệ không đổi: song song, vuông góc, thẳng hàng, đồng quy,...

**Bước 2. Dự đoán, xác định điểm cố định.**
Để xác định điểm cố định, ta lấy hai đường thẳng của họ (thường chọn vị trí đặc biệt) và tìm giao điểm $$S$$ của chúng. Dự đoán điểm cố định là $$S$$. Ngoài ra, chúng ta có thể phán đoán, xác định điểm cố định bằng phần mềm Sketchpad bằng cách cho hoạt náo điểm di động.

**Bước 3. Tìm hướng giải.**
Dựa vào giả thiết để tìm mối quan hệ giữa điểm cố định $$S$$ (dự đoán) và các yếu tố khác của đề bài.

Điểm cố định $$S$$ của bài thông thường thuộc một đường cố định, cách một điểm cố định (đã có) một khoảng cách không đổi,...

## Ví dụ 1

Trên đường tròn $$(O)$$ lấy một điểm $$A$$ cố định và một điểm $$B$$ thay đổi. Đường thẳng vuông góc với $$AB$$ tại $$A$$ cắt đường tròn $$(O)$$ tại $$C$$. Gọi $$M$$ là trung điểm của $$AB$$. Chứng minh $$CM$$ luôn đi qua một điểm cố định.

**Tìm hiểu đề toán**
- Yếu tố cố định: Các điểm $$O, A$$.
- Yếu tố chuyển động: Điểm $$B$$, kéo theo điểm $$C, M$$.
- Quan hệ không đổi: $$AB \perp AC,\ MB = MC$$.

**Dự đoán điểm cố định**
Lấy một vị trí đặc biệt của $$B$$ là $$B'$$ sao cho $$A, O, B'$$ thẳng hàng. Khi $$B \equiv B'$$ thì $$M \equiv O$$ và $$C \equiv A$$. Đường thẳng $$CM$$ trở thành đường thẳng $$AO$$. Gọi $$I$$ là giao điểm của $$CM$$ và $$AO$$, dự đoán $$I$$ là điểm cố định.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/chung-minh-duong-thang-di-qua-diem-co-dinh-fig1.svg" alt="Hình vẽ Ví dụ 1" />
  <figcaption>Hình vẽ Ví dụ 1: Đường thẳng \(CM\) luôn đi qua trọng tâm \(I\) của tam giác \(ABC\).</figcaption>
</figure>

**Tìm hướng giải**
Căn cứ vào hình vẽ, ta nhận thấy $$I$$ là giao điểm các đường trung tuyến của tam giác $$ABC$$.

**Lời giải.** Nối $$OA$$ cắt $$CM$$ tại $$I$$. Do $$AB \perp AC$$ nên $$B, O, C$$ thẳng hàng, suy ra $$I$$ là trọng tâm của tam giác $$ABC$$, mà $$O, A$$ cố định nên $$I$$ cố định.

Vậy $$CM$$ đi qua $$I$$ là điểm cố định thuộc trung tuyến $$OA$$ thỏa mãn $$IA = 2IO$$.

**Nhận xét.**
- Để xác định điểm cố định, ta nên lấy điểm đặc biệt (nếu có thể). Do đó ta lấy điểm $$B'$$ là một điểm đặc biệt. Từ đó dễ phán đoán ra điểm cố định.
- Điểm cố định thông thường sẽ nằm trên đường cố định. Do đó, dễ dàng dự đoán điểm cố định thuộc đường thẳng $$OA$$.

## Ví dụ 2

Cho đường tròn $$(O)$$ và một đường thẳng $$d$$ cắt $$(O)$$ tại $$C, D$$. Điểm $$M$$ di động trên $$d$$ sao cho $$MC > MD$$ và ở ngoài đường tròn $$(O)$$. Qua $$M$$ kẻ hai tiếp tuyến $$MA, MB$$ với đường tròn $$(O)$$ ($$A, B$$ là tiếp điểm). Chứng minh đường thẳng $$AB$$ luôn đi qua một điểm cố định.

**Tìm hiểu bài toán**
- Yếu tố cố định: Đường tròn $$(O)$$, đường thẳng $$d$$, kéo theo điểm $$C, D$$ cố định.
- Yếu tố chuyển động: Điểm $$M$$ di động, kéo theo điểm $$A, B$$ di động.
- Quan hệ không đổi: $$MA \perp OA,\ MB \perp OB,\ OM \perp AB$$.

**Dự đoán điểm cố định**
Lấy hai vị trí của điểm $$M$$ là $$M_1$$ và $$M_2$$ khi đó ta được hai đường thẳng $$A_1B_1$$ và $$A_2B_2$$ cắt nhau tại $$S$$, dự đoán $$S$$ là điểm cố định.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/chung-minh-duong-thang-di-qua-diem-co-dinh-fig2.svg" alt="Hình vẽ dự đoán điểm cố định Ví dụ 2" />
  <figcaption>Dự đoán điểm cố định \(S\) ở Ví dụ 2 qua hai vị trí \(M_1, M_2\).</figcaption>
</figure>

**Tìm hướng giải**
Quan sát hình vẽ, dự đoán $$OS \perp CD$$.

Do $$CD$$ và $$O$$ là yếu tố cố định, nên đường thẳng kẻ từ $$O$$ vuông góc với $$CD$$ là đường thẳng cố định. Vậy ta cần tính $$OS$$, để chứng tỏ $$S$$ cách $$O$$ một khoảng cách không đổi, từ đó suy ra $$S$$ là điểm cố định.

**Lời giải.** Gọi $$H$$ là giao điểm của $$AB$$ và $$OM$$. Qua $$O$$ kẻ đường thẳng vuông góc với $$CD$$ tại $$I$$ và cắt $$AB$$ tại $$S$$, khi đó $$I$$ là điểm cố định.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/chung-minh-duong-thang-di-qua-diem-co-dinh-fig3.svg" alt="Hình vẽ lời giải Ví dụ 2" />
  <figcaption>Hình vẽ lời giải Ví dụ 2: \(OI \cdot OS = OH \cdot OM = OA^2\).</figcaption>
</figure>

Các tam giác $$OIM$$ và $$OHS$$ đồng dạng nên $$OI \cdot OS = OH \cdot OM$$.

Tam giác $$OAM$$ vuông tại $$A$$ có $$AH$$ là đường cao, suy ra $$OA^2 = OH \cdot OM$$.

Suy ra $$OI \cdot OS = OA^2$$, dẫn đến $$OS = \frac{OA^2}{OI}$$ không đổi. Do đó $$S$$ là điểm cố định.

**Nhận xét.**
- Từ một điểm cố định kẻ đường thẳng vuông góc với đường thẳng cố định là một đường cố định. Do đó ta tìm được điểm cố định $$S$$ thuộc đường thẳng $$OI$$.
- Có thể thay đổi giả thiết thì điểm cố định cũng thay đổi. Chẳng hạn: Cho $$C, D, M$$ cố định. Đường tròn $$(O)$$ thay đổi nhưng luôn qua $$C$$ và $$D$$. Chứng minh rằng đường thẳng $$AB$$ luôn đi qua một điểm cố định.
- Có thể chứng minh được tứ giác $$CDOH$$ nội tiếp, mà $$C, O, D$$ cố định nên ta có câu hỏi sau: Chứng minh khi $$M$$ di động thì điểm $$H$$ thuộc một đường tròn cố định.

## Ví dụ 3

Cho đường tròn $$(O; R)$$ có dây $$BC < 2R$$ cố định. Gọi $$A$$ là điểm di động trên cung lớn $$BC$$. $$BD$$ và $$CE$$ là các đường cao của tam giác $$ABC$$. Chứng minh rằng khi $$A$$ di động thì đường thẳng qua $$A$$ và vuông góc với $$DE$$ luôn đi qua một điểm cố định.

**Tìm hiểu đề toán**
- Yếu tố cố định: Đường tròn $$(O; R)$$ và các điểm $$B, C$$.
- Yếu tố chuyển động: Điểm $$A$$ di động, kéo theo các điểm $$D, E$$ di động.
- Quan hệ không đổi: $$BD \perp AC,\ CE \perp AB$$.

**Dự đoán điểm cố định**
Khi vẽ thì đường thẳng qua $$A$$ và vuông góc với $$DE$$, nhận thấy đường thẳng này có thể đi qua $$O$$ cố định.

**Tìm hướng giải**
Căn cứ vào dự đoán, ta chứng minh $$AO \perp DE$$.

**Lời giải.** Kẻ $$Ax$$ là tiếp tuyến của đường tròn $$(O)$$ tại $$A$$ thì $$Ax \perp AO$$ và $$\widehat{CAx} = \widehat{ABC}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/chung-minh-duong-thang-di-qua-diem-co-dinh-fig4.svg" alt="Hình vẽ Ví dụ 3" />
  <figcaption>Hình vẽ Ví dụ 3: Tiếp tuyến \(Ax\) song song với \(DE\), suy ra \(AO \perp DE\).</figcaption>
</figure>

Dễ thấy tứ giác $$BCDE$$ nội tiếp đường tròn đường kính $$BC$$ nên $$\widehat{ABC} = \widehat{ADE}$$.

Do đó $$\widehat{CAx} = \widehat{ADE}$$, suy ra $$Ax \parallel DE$$.

Từ đó suy ra $$AO \perp DE$$.

Vậy đường thẳng qua $$A$$ và vuông góc với $$DE$$ luôn đi qua điểm $$O$$ cố định.

**Nhận xét.** Thực chất bài toán này bắt nguồn từ bài toán chứng minh $$AO \perp DE$$. Như vậy nhiều bài toán chứng minh đi qua điểm cố định, bản chất là bài toán chứng minh quen thuộc.

- Nếu gọi $$M$$ là trung điểm của $$BC$$ thì ta có kết quả quen thuộc là $$AH \parallel OM$$. Từ đó ta có một số câu hỏi sau:
  - Chứng minh rằng khi $$A$$ di động thì đường thẳng đi qua tâm đường tròn ngoại tiếp tam giác $$ADE$$ và vuông góc với $$DE$$ luôn qua một điểm cố định.
  - Chứng minh rằng khi $$A$$ di động thì đường thẳng qua $$H$$ và vuông góc với $$DE$$ luôn đi qua một điểm cố định.
  - Tìm vị trí điểm $$A$$ để diện tích tam giác $$ADE$$ là lớn nhất.
- Ta cũng có thể mở rộng bài toán: Cho đường tròn $$(O; R)$$ có dây $$BC < 2R$$ cố định. Gọi $$A$$ là điểm di động trên cung lớn $$BC$$ và $$AH$$ là đường cao của tam giác $$ABC$$. Gọi $$M, N$$ lần lượt là hình chiếu vuông góc của $$H$$ trên $$AB, AC$$. Chứng minh rằng khi $$A$$ di động thì đường thẳng qua $$A$$ và vuông góc với $$MN$$ luôn đi qua một điểm cố định.

## Ví dụ 4

Cho đường tròn tâm $$O$$ và điểm $$P$$ cố định ở bên trong đường tròn ($$P$$ khác $$O$$). Hai dây $$AB$$ và $$CD$$ thay đổi qua $$P$$ và vuông góc với nhau. $$M$$ và $$N$$ lần lượt là trung điểm của $$AD$$ và $$BC$$. Chứng minh rằng $$MN$$ luôn đi qua một điểm cố định.

**Tìm hiểu đề toán**
- Yếu tố cố định: Điểm $$P$$ và đường tròn $$(O)$$.
- Yếu tố chuyển động: Các dây cung $$AB, CD$$.
- Quan hệ không đổi: $$AB \perp CD,\ MA = MD,\ NB = NC$$.

**Dự đoán điểm cố định**
Lấy hai vị trí của hai dây cung là $$AB \perp CD$$ và $$A'B' \perp C'D'$$ khi đó ta được hai đường thẳng $$MN$$ và $$M'N'$$ cắt nhau tại $$S$$, dự đoán $$S$$ là điểm cố định.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/chung-minh-duong-thang-di-qua-diem-co-dinh-fig5.svg" alt="Hình vẽ dự đoán điểm cố định Ví dụ 4" />
  <figcaption>Dự đoán điểm cố định \(S\) ở Ví dụ 4 qua hai vị trí của cặp dây cung vuông góc.</figcaption>
</figure>

**Tìm hướng giải**
Quan sát hình vẽ, dự đoán $$S$$ là trung điểm của $$OP$$ và $$MN$$. Vậy ta sẽ chứng minh tứ giác $$MPNO$$ là hình bình hành. Dễ dàng nhận thấy $$ON \perp BC$$ do đó ta tìm cách chứng minh $$MP \perp BC$$.

**Lời giải.** Giả sử $$MP$$ cắt $$BC$$ tại $$K$$.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/chung-minh-duong-thang-di-qua-diem-co-dinh-fig6.svg" alt="Hình vẽ lời giải Ví dụ 4" />
  <figcaption>Hình vẽ lời giải Ví dụ 4: Tứ giác \(PMON\) là hình bình hành.</figcaption>
</figure>

Ta có $$\widehat{PCK} = \widehat{PAM}$$ (hai góc nội tiếp cùng chắn cung $$BD$$).

$$\widehat{PAM} = \widehat{APM}$$ (do tam giác $$AMP$$ cân tại $$M$$).

Suy ra $$\widehat{PCK} = \widehat{APM}$$.

Do đó $$\widehat{PCK} + \widehat{CPK} = \widehat{APM} + \widehat{MPD} = 90^\circ$$, dẫn đến $$MP \perp BC$$.

Kết hợp với $$ON \perp BC$$ ta được $$MP \parallel ON$$.

Chứng minh tương tự $$NP \parallel OM$$.

Do đó tứ giác $$PMON$$ là hình bình hành, suy ra $$OP$$ và $$MN$$ cắt nhau tại trung điểm $$I$$ của $$PO$$ mà $$O, P$$ cố định nên $$I$$ cố định.

Vậy $$MN$$ luôn đi qua điểm $$I$$ cố định.

**Nhận xét.** Bài toán gốc là chứng minh $$MP$$ vuông góc với $$BC$$. Để xây dựng bài toán này, chúng ta đã tạo ra điểm $$P$$ cố định, còn $$AB, CD$$ thay đổi.

## Ví dụ 5

Cho nửa đường tròn tâm $$O$$ đường kính $$AB$$. $$M$$ là một điểm chuyển động trên nửa đường tròn $$(O)$$, $$C$$ là một điểm trên tia $$AM$$ sao cho $$AC = BM$$. Chứng minh rằng đường thẳng $$d$$ vuông góc với $$AM$$ tại $$C$$ luôn đi qua một điểm cố định.

**Tìm hiểu đề toán**
- Yếu tố cố định: Điểm $$O$$, đường kính $$AB$$.
- Yếu tố chuyển động: Điểm $$M$$, kéo theo điểm $$C$$ và đường thẳng $$d$$.
- Quan hệ không đổi: $$AM \perp BM,\ AC = BM,\ d \perp AM$$.

**Dự đoán điểm cố định**
Lấy hai vị trí của điểm $$M$$ là $$M_1$$ và $$M_2$$ khi đó ta được hai vị trí $$C_1, C_2$$. Hai đường thẳng vuông góc kẻ từ $$C_1, C_2$$ cắt nhau tại $$S$$, dự đoán $$S$$ là điểm cố định.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/chung-minh-duong-thang-di-qua-diem-co-dinh-fig7.svg" alt="Hình vẽ dự đoán điểm cố định Ví dụ 5" />
  <figcaption>Dự đoán điểm cố định \(S\) ở Ví dụ 5 qua hai vị trí \(M_1, M_2\).</figcaption>
</figure>

**Tìm hướng giải**
Quan sát hình vẽ, dự đoán $$AS \perp AB$$ và $$AS = AB$$. Do đó, rất tự nhiên ta cần chứng minh $$\triangle ACS = \triangle BMA$$ để suy ra $$AS = AB$$.

**Lời giải.** Qua $$A$$ kẻ đường thẳng $$d'$$ vuông góc với $$AB$$, cắt đường thẳng $$d$$ tại $$S$$, khi đó $$d'$$ cố định.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/chung-minh-duong-thang-di-qua-diem-co-dinh-fig8.svg" alt="Hình vẽ lời giải Ví dụ 5" />
  <figcaption>Hình vẽ lời giải Ví dụ 5: \(\triangle ACS = \triangle BMA\), suy ra \(AS = AB\).</figcaption>
</figure>

Ta có $$\triangle ACS = \triangle BMA$$ (g.c.g) nên $$AS = AB$$ (không đổi). Mà $$d'$$ cố định, $$A$$ cố định nên $$S$$ là điểm cố định.

**Nhận xét.** Bản chất của bài toán này là phép quay tâm $$A$$, góc quay $$90^\circ$$. Bài toán còn cách hỏi khác là: Khi điểm $$M$$ di động thì điểm $$C$$ chuyển động trên đường nào?

## Ví dụ 6

Cho đường tròn tâm $$O$$ và dây $$AB$$ cố định, $$M$$ là một điểm tùy ý trên cung $$AB$$. Gọi $$K$$ là trung điểm của đoạn thẳng $$MB$$. Từ $$K$$ kẻ $$KP$$ vuông góc với đường thẳng $$AM$$ tại $$P$$. Chứng minh rằng khi $$M$$ chuyển động trên cung $$AB$$ thì đường thẳng $$KP$$ luôn đi qua một điểm cố định.

**Tìm hiểu đề toán**
- Yếu tố cố định: Đường tròn $$(O)$$, dây cung $$AB$$.
- Yếu tố chuyển động: Điểm $$M$$ di động, kéo theo các điểm $$K, P$$ di động.
- Quan hệ không đổi: $$KB = KM,\ KP \perp AM$$.

**Dự đoán điểm cố định**
Lấy hai vị trí của điểm $$M$$ là $$M_1$$ và $$M_2$$ ta được đường thẳng $$K_1P_1$$ và $$K_2P_2$$ cắt nhau tại $$S$$, dự đoán $$S$$ là điểm cố định.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/chung-minh-duong-thang-di-qua-diem-co-dinh-fig9.svg" alt="Hình vẽ dự đoán điểm cố định Ví dụ 6" />
  <figcaption>Dự đoán điểm cố định \(S\) ở Ví dụ 6 qua hai vị trí \(M_1, M_2\).</figcaption>
</figure>

**Tìm hướng giải**
Quan sát hình vẽ, dự đoán $$BS \perp BA$$. Suy luận tự nhiên, ta kẻ đường kính $$AC$$, dự đoán $$S$$ là trung điểm của $$BC$$.

**Lời giải.** Kẻ đường kính $$AC$$ của đường tròn $$(O)$$. Gọi $$S$$ là giao điểm của $$KP$$ và $$BC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/chung-minh-duong-thang-di-qua-diem-co-dinh-fig10.svg" alt="Hình vẽ lời giải Ví dụ 6" />
  <figcaption>Hình vẽ lời giải Ví dụ 6: \(KS\) là đường trung bình của tam giác \(BCM\).</figcaption>
</figure>

Dễ thấy $$PK \parallel MC$$ (do cùng vuông góc với $$AM$$), suy ra $$KS$$ là đường trung bình của tam giác $$BCM$$ nên $$SB = SC$$.

Do các điểm $$A, O$$ cố định nên điểm $$C$$ cố định.

Do các điểm $$B, C$$ cố định nên trung điểm $$S$$ của $$BC$$ cố định.

Vậy đường thẳng $$KP$$ luôn đi qua điểm $$S$$ cố định.

**Nhận xét.** Có thể thay đổi đề bài chẳng hạn như:
- Chứng minh rằng khi $$M$$ chuyển động trên cung $$AB$$ thì $$P$$ luôn nằm trên một đường tròn cố định.
- Tìm vị trí điểm $$M$$ để độ dài đoạn thẳng $$BP$$ là lớn nhất.

## Một số bài toán vận dụng

**Bài 1.** Cho đường tròn $$(O)$$ đường kính $$AB = 2R$$. Trên đường thẳng tiếp xúc với đường tròn $$(O)$$ tại $$A$$, lấy điểm $$C$$ sao cho $$\widehat{ACB} = 30^\circ$$. Gọi $$H$$ là giao điểm thứ hai của đường thẳng $$BC$$ với đường tròn $$(O)$$.
- a) Tính độ dài các đoạn thẳng $$AC, BC$$ và khoảng cách từ $$A$$ đến đường thẳng $$BC$$ theo $$R$$.
- b) Gọi $$M$$ là điểm di động trên đoạn thẳng $$AC$$, đường thẳng $$BM$$ cắt đường tròn $$(O)$$ tại điểm $$N$$ (khác $$B$$). Chứng minh rằng bốn điểm $$C, M, N, H$$ nằm trên cùng một đường tròn và tâm đường tròn đó luôn chạy trên một đường thẳng cố định.

**Bài 2.** Cho nửa đường tròn đường kính $$AB = 2R$$ và $$A$$ là điểm di động trên nửa đường tròn đó. Gọi $$D$$ là hình chiếu vuông góc của $$A$$ trên $$BC$$ và $$M, N$$ lần lượt là tâm đường tròn nội tiếp các tam giác $$ABD, ACD$$.
- a) Chứng minh $$CN$$ vuông góc với $$AM$$.
- b) Chứng minh các tam giác $$DMN$$ và $$DBA$$ đồng dạng.
- c) Gọi $$d$$ là đường thẳng đi qua $$A$$ và vuông góc với $$MN$$. Chứng minh rằng $$d$$ luôn đi qua một điểm cố định.
- d) Tìm vị trí của điểm $$A$$ để đoạn $$MN$$ có độ dài lớn nhất và tính độ dài lớn nhất đó theo $$R$$.

**Bài 3.** Cho đường tròn $$(O)$$ có dây cung $$BC$$ cố định và không đi qua tâm $$O$$. Gọi $$A$$ là điểm di động trên đường tròn $$(O)$$ sao cho tam giác $$ABC$$ nhọn và $$AB < AC$$. Gọi $$M$$ là trung điểm của cạnh $$BC$$ và $$H$$ là trực tâm tam giác $$ABC$$. Tia $$MH$$ cắt đường tròn $$(O)$$ tại $$K$$, đường thẳng $$AH$$ cắt cạnh $$BC$$ tại $$D$$ và $$AE$$ là đường kính của đường tròn $$(O)$$.
- a) Chứng minh $$\widehat{BAD} = \widehat{CAE}$$.
- b) Chứng minh rằng tứ giác $$BHCE$$ là hình bình hành và $$HA \cdot HD = HK \cdot HM$$.
- c) Tia $$KD$$ cắt đường tròn $$(O)$$ tại $$I$$ ($$I$$ khác $$K$$), đường thẳng đi qua $$I$$ và vuông góc với đường thẳng $$BC$$ cắt $$AM$$ tại $$J$$. Chứng minh rằng các đường thẳng $$AK, BC, HJ$$ cùng đi qua một điểm.
- d) Một đường tròn thay đổi luôn tiếp xúc với $$AK$$ tại $$A$$ và cắt các cạnh $$AB, AC$$ lần lượt tại $$P, Q$$ phân biệt. Gọi $$N$$ là trung điểm đoạn thẳng $$PQ$$. Chứng minh rằng đường thẳng $$AN$$ luôn đi qua một điểm cố định.

**Bài 4.** Cho điểm $$M$$ bất kì trên nửa đường tròn $$(O)$$ đường kính $$AB = 2R$$. Qua điểm $$H$$ cố định trong đoạn $$OB$$, vẽ đường thẳng $$d$$ vuông góc với $$AB$$. Gọi giao điểm của $$MA, MB$$ và tiếp tuyến tại $$M$$ của đường tròn $$(O)$$ với $$d$$ lần lượt là $$D, C, I$$. Gọi $$E$$ là giao điểm của $$AC$$ và đường tròn $$(O)$$. Gọi $$K$$ là giao điểm $$OI$$ và $$ME$$.
- a) Chứng minh rằng $$IE$$ là tiếp tuyến của đường tròn $$(O)$$.
- b) Cho $$M$$ di chuyển trên đường tròn ($$M$$ không trùng với $$A, B$$). Chứng minh rằng $$OI \cdot OK$$ không đổi và $$ME$$ luôn đi qua một điểm cố định.

**Bài 5.** Cho nửa đường tròn đường kính $$AB$$ và điểm $$C$$ ở trên nửa đường tròn. Dựng hình vuông $$ACDE$$ sao cho $$D$$ nằm cùng phía với điểm $$B$$ bờ là đường thẳng $$AC$$. Chứng minh rằng khi $$C$$ di động trên nửa đường tròn thì $$CE$$ luôn đi qua một điểm cố định.

**Bài 6.** Cho đường tròn $$(O)$$ và đường thẳng $$d$$ không cắt $$(O)$$. $$M$$ là một điểm thay đổi trên $$d$$. Từ $$M$$ vẽ hai tiếp tuyến $$MA$$ và $$MB$$ đến $$(O)$$ ($$A, B$$ là hai tiếp điểm). Chứng minh $$AB$$ luôn đi qua một điểm cố định.

**Bài 7.** Cho $$BC$$ là dây cung cố định của đường tròn $$(O; R)$$. Gọi $$A$$ là điểm di động trên cung lớn $$BC$$ sao cho tam giác $$ABC$$ nhọn. Các đường cao $$BD, CE$$ của tam giác $$ABC$$ cắt nhau tại $$H$$. Dựng đường tròn tâm $$H$$ bán kính $$HA$$ cắt $$AB, AC$$ lần lượt tại $$M, N$$. Chứng minh rằng:
- a) Đường thẳng qua $$A$$ vuông góc với $$MN$$ luôn đi qua một điểm cố định.
- b) Đường thẳng qua $$H$$ vuông góc với $$MN$$ luôn đi qua một điểm cố định.
