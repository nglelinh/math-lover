---
layout: ttt_article
title: "Chứng minh bài toán bằng cách sử dụng đường thẳng Gauss"
issue: "180-181"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "Thái Nhật Phượng (GV. THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)"
pages: "45-46"
order: 45
---

**Đường thẳng Gauss.** *Tứ giác $$ABCD$$ có $$AB$$ cắt $$CD$$ tại $$E$$, $$AD$$ cắt $$BC$$ tại $$F$$. Khi đó các trung điểm của $$AC$$, $$BD$$ và $$EF$$ cùng thuộc một đường thẳng. Đường thẳng đó gọi là đường thẳng Gauss của tứ giác $$ABCD$$ (Gauss là tên một nhà toán học người Đức).*

Các bạn tham khảo chứng minh trên trong TTT2 số 39.

Chúng ta xét một số bài toán mà trong chứng minh có sử dụng đường thẳng Gauss.

### Bài toán 1

Cho $$\triangle ABC$$, điểm $$D$$ trên $$BC$$, điểm $$E$$ trên $$AC$$ ($$D$$ khác $$B$$ và $$C$$, $$E$$ khác $$A$$ và $$C$$). Gọi $$F$$ là giao điểm của $$AD$$ và $$BE$$, $$O$$ là giao điểm của $$CF$$ và $$DE$$. Gọi $$M, N, P, Q$$ lần lượt là trung điểm của $$FE, EC, CD$$ và $$DF$$. Gọi $$I$$ là giao điểm của $$OA$$ và $$MP$$, $$K$$ là giao điểm của $$OB$$ và $$NQ$$. Chứng minh rằng độ dài $$IK$$ không đổi khi $$D$$ di chuyển trên $$BC$$ và $$E$$ di chuyển trên $$AC$$.

<figure class="ttt-figure">
<img src="/public/ttt/180-181/figures/45-chung-minh-bai-toan-bang-cach-su-dung-duong-thang-gauss-fig1.svg" alt="Hình vẽ Bài toán 1 về đường thẳng Gauss của các tứ giác AFOE và BFOD">
<figcaption>Minh họa Bài toán 1: đường thẳng Gauss đi qua \(I, M, P\) và \(K, Q, N\).</figcaption>
</figure>

**Lời giải.**

Vì $$M$$ là trung điểm của $$FE$$, $$P$$ là trung điểm của $$CD$$ nên $$MP$$ đi qua trung điểm $$I$$ của $$OA$$ (Đường thẳng Gauss của tứ giác $$AFOE$$).

Vì $$N$$ là trung điểm của $$EC$$, $$Q$$ là trung điểm của $$DF$$ nên $$NQ$$ đi qua trung điểm $$K$$ của $$OB$$ (Đường thẳng Gauss của tứ giác $$BFOD$$).

Do đó $$IK$$ là đường trung bình của $$\triangle AOB$$, suy ra $$IK = \frac{AB}{2}$$ (không đổi).

### Bài toán 2

Cho $$\triangle ABC$$ có $$AB < AC$$. Gọi $$M, N$$ là hai điểm tương ứng trên $$AB, AC$$ sao cho $$BM = CN$$. Gọi $$D$$ là giao điểm của $$BN$$ và $$CM$$. Hỏi trung điểm $$I$$ của $$AD$$ di động trên đường nào khi $$M, N$$ di động trên $$AB, AC$$ tương ứng?

<figure class="ttt-figure">
<img src="/public/ttt/180-181/figures/45-chung-minh-bai-toan-bang-cach-su-dung-duong-thang-gauss-fig2.svg" alt="Hình vẽ Bài toán 2 với tam giác ABC, điểm M trên AB, N trên AC sao cho BM = CN, giao điểm D của BN và CM, và đường thẳng Gauss IHK">
<figcaption>Minh họa Bài toán 2: trung điểm \(I\) của \(AD\) di động trên đường thẳng \(KE\) cố định.</figcaption>
</figure>

**Lời giải.**

Gọi $$H, K$$ và $$J$$ lần lượt là trung điểm của $$MN, BC$$ và $$BN$$.

Ta có $$I, H, K$$ cùng thuộc đường thẳng Gauss của tứ giác $$AMDN$$.

Gọi $$E$$ là giao điểm của $$HI$$ và $$AC$$, $$F$$ là giao điểm của $$HJ$$ và $$AC$$.

Ta có $$JH = \frac{BM}{2}$$, $$JK = \frac{CN}{2}$$.

Mà $$BM = CN$$ nên $$JH = JK$$.

Suy ra $$\widehat{JHK} = \widehat{JKH} \Rightarrow \widehat{FHE} = \widehat{FEH} = \frac{\widehat{CFH}}{2}$$ (hai góc đối đỉnh và $$JK \parallel NC$$).

Kẻ tia phân giác $$Ax$$ của $$\widehat{BAC}$$ thì $$\widehat{FAx} = \frac{\widehat{BAC}}{2}$$.

Mà $$\widehat{CFH} = \widehat{BAC}$$ (vì $$JH \parallel BM$$) nên $$\widehat{FEH} = \widehat{FAx} \Rightarrow EK \parallel Ax$$.

Vì $$K, Ax, AC$$ cố định nên $$EK$$ cố định.

Vậy $$I$$ di động trên đường thẳng $$KE$$ cố định.

### Bài toán 3

Cho tam giác $$ABC$$ có $$AB < AC$$, đường trung tuyến $$AM$$ và đường phân giác $$AD$$. Trên cạnh $$AC$$ lấy điểm $$E$$ sao cho $$AE = AB$$. Gọi $$F$$ là giao điểm của $$AM$$ và $$BE$$. Gọi $$O, I, K$$ thứ tự là trung điểm của $$DF, CF, ME$$. Chứng minh rằng $$MO, IK$$ và $$AB$$ đồng quy.

<figure class="ttt-figure">
<img src="/public/ttt/180-181/figures/45-chung-minh-bai-toan-bang-cach-su-dung-duong-thang-gauss-fig3.svg" alt="Hình vẽ Bài toán 3 với tam giác ABC, trung tuyến AM, phân giác AD, AE = AB và ba đường đồng quy MO, IK, AB">
<figcaption>Minh họa Bài toán 3: các đường thẳng \(MO\), \(IK\) và \(AB\) đồng quy tại trung điểm của \(AB\).</figcaption>
</figure>

**Lời giải.**

Vì $$\triangle ABE$$ cân nên tia phân giác $$AD$$ đi qua trung điểm $$H$$ của $$BE$$.

Suy ra $$MH \parallel CE$$, $$MH = \frac{CE}{2}$$.

Từ đó:

$$\frac{FA}{FM} = \frac{AE}{MH} \Rightarrow \frac{FA}{AM} = \frac{AE}{MH + AE} = \frac{2AE}{CE + 2AE} = \frac{2AB}{AB + AC}. \quad (1)$$

Mặt khác $$\frac{AB}{AC} = \frac{DB}{DC}$$.

Suy ra:

$$\frac{2AB}{AB + AC} = \frac{2DB}{BC} = \frac{DB}{BM}. \quad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$\frac{FA}{AM} = \frac{DB}{BM} \Rightarrow DF \parallel AB$$.

Vì $$MH$$ đi qua trung điểm của $$AB$$ ($$MH \parallel CE$$, $$MB = MC$$) và $$DF \parallel AB$$ nên $$MH$$ đi qua trung điểm $$O$$ của $$DF$$.

Mặt khác $$I, K$$ thuộc đường thẳng Gauss của tứ giác $$MFEC$$ nên $$IK$$ đi qua trung điểm của $$AB$$.

Vậy $$MO, IK$$ và $$AB$$ đồng quy tại trung điểm của $$AB$$.

### Bài toán 4

Điểm $$O$$ nằm trong $$\triangle ABC$$. $$BO$$ cắt $$AC$$ tại $$M$$, $$CO$$ cắt $$AB$$ tại $$N$$. Dựng các hình bình hành $$OMEN$$ và $$OBFC$$. Chứng minh rằng $$\frac{AE}{AF} = \frac{AM \cdot AN}{AB \cdot AC} = \frac{OM \cdot ON}{OB \cdot OC}$$.

<figure class="ttt-figure">
<img src="/public/ttt/180-181/figures/45-chung-minh-bai-toan-bang-cach-su-dung-duong-thang-gauss-fig4.svg" alt="Hình vẽ Bài toán 4 với điểm O trong tam giác ABC, các hình bình hành OMEN, OBFC và đường thẳng Gauss IJK">
<figcaption>Minh họa Bài toán 4: ba điểm \(I, J, K\) cùng thuộc đường thẳng Gauss của tứ giác \(AMON\).</figcaption>
</figure>

**Lời giải.**

Gọi $$I$$ là trung điểm của $$OA$$, $$J$$ là giao điểm của $$OE$$ và $$MN$$, $$K$$ là giao điểm của $$OF$$ và $$BC$$. Suy ra $$I, J, K$$ cùng thuộc đường thẳng Gauss của tứ giác $$AMON$$.

Mà $$AE \parallel IJ$$ và $$EF \parallel JK$$ nên $$A, E, F$$ thẳng hàng.

Gọi $$H$$ là giao điểm của $$CF$$ và $$AB$$. Theo định lí Thales ta có:

$$\frac{AM \cdot AN}{AB \cdot AC} = \frac{AM}{AC} \cdot \frac{AN}{AB} = \frac{AB}{AH} \cdot \frac{AN}{AB} = \frac{AN}{AH} = \frac{AE}{AF}. \quad (1)$$

Mặt khác:

$$\frac{AM}{AC} \cdot \frac{AN}{AB} = \frac{S_{OAM}}{S_{OAC}} \cdot \frac{S_{OAN}}{S_{OAB}} = \frac{S_{AOM}}{S_{AOB}} \cdot \frac{S_{OAN}}{S_{OAC}} = \frac{OM}{OB} \cdot \frac{ON}{OC} = \frac{OM \cdot ON}{OB \cdot OC}. \quad (2)$$

Từ $$(1)$$, $$(2)$$ suy ra đpcm.

### Bài tập tự luyện

**Bài 1.** Cho tứ giác $$ABCD$$ có $$H, K, I, J$$ lần lượt là trung điểm của $$AB, CD, AC, BD$$. Gọi $$E$$ là giao điểm của $$AJ$$ và $$BI$$, $$F$$ là giao điểm của $$CJ$$ và $$EI$$. Chứng minh rằng $$EF \parallel HK$$.

**Bài 2.** Cho tứ giác $$ABCD$$ có $$AD = BC$$. Gọi $$O$$ là giao điểm của $$AC$$ và $$BD$$, gọi $$I$$ là giao điểm của tia phân giác của $$\widehat{ABC}$$ và $$\widehat{BAD}$$. Chứng minh rằng trung điểm của các đoạn thẳng $$AB, CD$$ và $$OI$$ cùng thuộc một đường thẳng.
