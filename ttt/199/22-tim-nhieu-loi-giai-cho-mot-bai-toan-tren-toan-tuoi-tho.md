---
layout: ttt_article
title: "Tìm nhiều lời giải cho một bài toán trên Toán Tuổi Thơ"
slug: "22-tim-nhieu-loi-giai-cho-mot-bai-toan-tren-toan-tuoi-tho"
issue: "199"
order: 220
pages: "22–24"
magazine_pages: "22–24"
section: "Dành cho các nhà toán học nhỏ"
author: "Đoàn Văn Trúc"
month: 10
year: 2019
lang: vi
permalink: /ttt/199/22-tim-nhieu-loi-giai-cho-mot-bai-toan-tren-toan-tuoi-tho/
---

*(GV. THCS Nguyễn Trãi, Mộ Đức, Quảng Ngãi)*

*Bài viết này chúng tôi xin giới thiệu với bạn đọc Toán Tuổi thơ 2 một số lời giải khác của Bài 2(159+160) chuyên mục Thi giải toán qua thư có lời giải đăng trên tạp chí TTT2 số 163.*

**Bài 2(159+160).** Cho tam giác $$ABC$$ vuông tại $$A$$. Kẻ $$AH$$ vuông góc với $$BC$$ tại $$H$$. Trên tia đối của tia $$HA$$ lấy điểm $$E$$ sao cho $$AH = 3HE$$. Trên cạnh $$AC$$ lấy điểm $$D$$ sao cho $$AC = 3AD$$. Tính số đo $$\widehat{BED}$$.

*(Trong bài viết này tác giả đã thay các điểm $$M, N$$ bởi các điểm $$D, E$$).*

### Cách 1. *Sử dụng định lí "Nếu một tam giác có đường trung tuyến ứng với một cạnh bằng nửa cạnh ấy thì tam giác đó là tam giác vuông".*

<figure class="ttt-figure"><img src="/public/ttt/199/figures/22-tim-nhieu-loi-giai-cho-mot-bai-toan-tren-toan-tuoi-tho-fig1.svg" alt="Hình vẽ Cách 1: dựng hình chữ nhật ABFD, tâm O và giao điểm G của AF với BC"><figcaption>Hình vẽ Cách 1.</figcaption></figure>

Dựng hình chữ nhật $$ABFD$$. Gọi $$O$$ là giao điểm của hai đường chéo $$AF$$ và $$BD$$.

Suy ra $$OA = OB = OF = OD$$.

Gọi $$G$$ là giao điểm của $$AF$$ và $$BC$$.

Theo hệ quả của định lí Thales ta có

$$\frac{GF}{GA} = \frac{BF}{AC} = \frac{AD}{AC} = \frac{1}{3} \quad (\text{vì } BF = AD; \, AC = 3AD).$$

Ta lại có $$AH = 3HE$$ nên $$\frac{HE}{HA} = \frac{1}{3}$$.

Do đó $$\frac{GF}{GA} = \frac{HE}{HA} = \frac{1}{3}$$.

Theo định lí Thales đảo thì $$EF \parallel HG$$.

Mà $$AH \perp BC$$ nên $$AE \perp EF$$.

Suy ra $$\widehat{AEF} = 90^\circ$$.

Tam giác $$AEF$$ vuông tại $$E$$ có đường trung tuyến $$EO$$ ứng với cạnh huyền $$AF$$ nên $$EO = \frac{1}{2}AF$$.

Mà $$AF = BD$$ nên $$EO = \frac{1}{2}BD$$.

Tam giác $$BED$$ có đường trung tuyến $$EO = \frac{1}{2}BD$$ nên $$\triangle BED$$ vuông tại $$E$$.

Vậy $$\widehat{BED} = 90^\circ$$.

### Cách 2. *Sử dụng định lí Pythagoras đảo.*

<figure class="ttt-figure"><img src="/public/ttt/199/figures/22-tim-nhieu-loi-giai-cho-mot-bai-toan-tren-toan-tuoi-tho-fig2.svg" alt="Hình vẽ Cách 2: kẻ DK song song BC cắt AH tại K"><figcaption>Hình vẽ Cách 2.</figcaption></figure>

Qua $$D$$ kẻ đường thẳng song song với $$BC$$ cắt $$AH$$ tại $$K$$.

Áp dụng định lí Thales ta có

$$\frac{AK}{AH} = \frac{AD}{AC} = \frac{1}{3} \Rightarrow AH = 3AK \quad (\text{vì } AC = 3AD).$$

Ta lại có $$AH = 3HE$$ nên $$AK = HE$$.

Do đó $$KE = AH$$.

Áp dụng định lí Pythagoras vào các tam giác vuông $$BHE; DKE; AHB; ADK; ABD$$ ta có

$$BE^2 + DE^2 = BH^2 + HE^2 + KE^2 + KD^2 = BH^2 + AH^2 + AK^2 + KD^2 = AB^2 + AD^2 = BD^2.$$

Theo định lí Pythagoras đảo thì tam giác $$BED$$ vuông tại $$E$$.

### Cách 3. *Sử dụng tính chất "Trong một tứ giác có hai đỉnh kề nhau cùng nhìn một cạnh dưới các góc bằng nhau thì tứ giác đó là tứ giác nội tiếp".*

<figure class="ttt-figure"><img src="/public/ttt/199/figures/22-tim-nhieu-loi-giai-cho-mot-bai-toan-tren-toan-tuoi-tho-fig3.svg" alt="Hình vẽ Cách 3: tứ giác nội tiếp ABED"><figcaption>Hình vẽ Cách 3.</figcaption></figure>

Ta có $$\frac{AD}{AC} = \frac{1}{3} = \frac{HE}{HA} \Rightarrow \frac{AD}{HE} = \frac{AC}{HA}$$. (1)

Dễ thấy $$\triangle AHC \backsim \triangle BHA$$ (g.g) $$\Rightarrow \frac{AC}{HA} = \frac{BA}{HB}$$. (2)

Từ (1) và (2) suy ra $$\frac{AD}{HE} = \frac{BA}{HB} \Rightarrow \frac{AD}{AB} = \frac{HE}{HB}$$.

Do đó $$\triangle ABD \backsim \triangle HBE$$ (c.g.c).

Suy ra $$\widehat{ADB} = \widehat{AEB}$$.

Từ đó suy ra tứ giác $$ABED$$ nội tiếp đường tròn.

Do đó $$\widehat{BED} = 180^\circ - \widehat{BAD} = 90^\circ$$.

### Cách 4. *Sử dụng tính chất về cạnh và đường cao trong tam giác vuông.*

Qua $$A$$ kẻ đường thẳng song song với $$BC$$ cắt đường thẳng $$DE$$ tại $$K$$. Gọi $$F$$ là giao điểm của $$KE$$ và $$BC$$.

<figure class="ttt-figure"><img src="/public/ttt/199/figures/22-tim-nhieu-loi-giai-cho-mot-bai-toan-tren-toan-tuoi-tho-fig4.svg" alt="Hình vẽ Cách 4: AK song song BC cắt DE tại K và F là giao điểm KE với BC"><figcaption>Hình vẽ Cách 4.</figcaption></figure>

Áp dụng hệ quả của định lí Thales ta có

$$\frac{AK}{CF} = \frac{DA}{DC} = \frac{1}{2} \Rightarrow CF = 2AK \quad (\text{vì } AC = 3AD).$$

$$\frac{HF}{AK} = \frac{EH}{EA} = \frac{1}{4} \Rightarrow AK = 4HF \quad (\text{vì } AH = 3HE).$$

Do đó $$CF = 8HF \Rightarrow HC = 9HF$$.

Áp dụng hệ thức về cạnh và đường cao trong $$\triangle ABC$$ vuông tại $$A$$ với đường cao $$AH$$ ta có $$AH^2 = HB \cdot HC$$.

Ta lại có $$AH = 3HE$$ và $$HC = 9HF$$ nên $$9HE^2 = 9HB \cdot HF$$.

Do đó $$HE^2 = HB \cdot HF$$.

Suy ra $$\triangle HBE \backsim \triangle HEF$$ (c.g.c).

$$\Rightarrow \widehat{BEH} + \widehat{HEF} = \widehat{HFE} + \widehat{HBE}$$

$$\Rightarrow \widehat{BEF} = \widehat{BEH} + \widehat{HEF} = 90^\circ$$

$$\Rightarrow \widehat{BED} = 90^\circ.$$

### Cách 5. *Sử dụng tính chất trọng tâm của tam giác.*

<figure class="ttt-figure"><img src="/public/ttt/199/figures/22-tim-nhieu-loi-giai-cho-mot-bai-toan-tren-toan-tuoi-tho-fig5.svg" alt="Hình vẽ Cách 5: B' đối xứng B qua A và trọng tâm D của tam giác BCB'"><figcaption>Hình vẽ Cách 5.</figcaption></figure>

Gọi $$B'$$ là điểm đối xứng với $$B$$ qua $$A$$.

Khi đó $$A$$ là trung điểm của $$BB'$$.

Tam giác $$BCB'$$ có đường trung tuyến $$CA$$, $$D \in AC$$ và $$AC = 3AD$$ nên $$D$$ là trọng tâm của $$\triangle BCB'$$.

Do đó $$B'D$$ đi qua trung điểm $$F$$ của $$BC$$, từ đó suy ra $$CF = \frac{1}{2}BC$$.

Ta lại có $$AH = 3HE$$ nên $$AE = \frac{4}{3}AH$$.

Mặt khác $$AB \cdot AC = AH \cdot BC$$.

Do đó

$$AB \cdot \frac{2}{3}AC = \frac{2}{3}AH \cdot BC \Rightarrow AB \cdot CD = \frac{4}{3}AH \cdot \frac{1}{2}BC = AE \cdot CF \Rightarrow \frac{AB}{CF} = \frac{AE}{CD}.$$

Mà $$\widehat{BAE} = \widehat{FCD}$$ (cùng phụ với $$\widehat{HAC}$$).

$$\Rightarrow \triangle BAE \backsim \triangle FCD \text{ (c.g.c)} \Rightarrow \widehat{BEA} = \widehat{FDC}.$$

Ta lại có $$\widehat{ADB} = \widehat{ADB'} = \widehat{FDC} \Rightarrow \widehat{ADB} = \widehat{BEA}$$.

Suy ra tứ giác $$ABED$$ nội tiếp.

Mà $$\widehat{BAD} = 90^\circ$$, suy ra $$\widehat{BED} = 90^\circ$$.

### Cách 6. *Sử dụng tính chất: "Nếu tam giác $$ABC$$ có các góc $$A$$ và $$B$$ nhọn thỏa mãn $$\tan A = \cot B$$ thì $$\widehat{A} + \widehat{B} = 90^\circ$$".*

Hạ $$DF \perp AH$$ tại $$F$$ thì $$DF \parallel BC$$.

<figure class="ttt-figure"><img src="/public/ttt/199/figures/22-tim-nhieu-loi-giai-cho-mot-bai-toan-tren-toan-tuoi-tho-fig6.svg" alt="Hình vẽ Cách 6: hạ DF vuông góc AH tại F"><figcaption>Hình vẽ Cách 6.</figcaption></figure>

Áp dụng hệ quả của định lí Thales ta có

$$\frac{AF}{AH} = \frac{FD}{HC} = \frac{AD}{AC} = \frac{1}{3} \quad (\text{vì } AC = 3AD).$$

Suy ra $$AH = 3AF$$ và $$FD = \frac{1}{3}HC$$.

Ta lại có $$AH = 3HE$$ nên $$AF = HE$$.

Do đó $$FE = AH$$.

Xét tam giác $$BHE$$ vuông tại $$H$$ ta có

$$\tan \widehat{BEH} = \frac{HB}{HE} = HB : \frac{AH}{3} = \frac{3HB}{AH} = \frac{3HB}{\sqrt{HB \cdot HC}} = 3\sqrt{\frac{HB}{HC}}.$$

Xét tam giác $$DFE$$ vuông tại $$F$$ ta có

$$\cot \widehat{FED} = \frac{FE}{FD} = AH : \frac{HC}{3} = \frac{3AH}{HC} = \frac{3\sqrt{HB \cdot HC}}{HC} = 3\sqrt{\frac{HB}{HC}}.$$

Suy ra $$\tan \widehat{BEH} = \cot \widehat{FED}$$.

Do đó $$\widehat{BED} = \widehat{BEH} + \widehat{FED} = 90^\circ$$.

### Cách 7. *Vẽ $$DF \perp AH$$ tại $$F$$ thì $$AF = HE$$ (chứng minh trên).*

<figure class="ttt-figure"><img src="/public/ttt/199/figures/22-tim-nhieu-loi-giai-cho-mot-bai-toan-tren-toan-tuoi-tho-fig7.svg" alt="Hình vẽ Cách 7: O là trung điểm FH, DO cắt BC tại K và hình bình hành ADEK"><figcaption>Hình vẽ Cách 7.</figcaption></figure>

Gọi $$O$$ là trung điểm của $$FH$$. Kéo dài $$DO$$ cắt $$BC$$ tại $$K$$. Ta có $$\triangle FOD = \triangle HOK$$ (g.c.g).

Suy ra $$OD = OK$$. (1)

Vì $$AF = HE$$ và $$OF = OH$$ nên $$OA = OE$$. (2)

Từ (1) và (2) suy ra tứ giác $$ADEK$$ là hình bình hành.

Do đó $$AD \parallel EK$$ và $$AK \parallel ED$$.

Mà $$AD \perp AB$$ nên $$EK \perp AB$$.

Trong tam giác $$ABE$$ có $$BH \perp AE$$ và $$EK \perp AB$$ nên $$K$$ là trực tâm của tam giác $$ABE$$.

Do đó $$AK \perp BE$$.

Mà $$AK \parallel ED$$ nên $$BE \perp ED$$ hay $$\widehat{BED} = 90^\circ$$.

### Cách 8. *Sử dụng hệ trục tọa độ.*

<figure class="ttt-figure"><img src="/public/ttt/199/figures/22-tim-nhieu-loi-giai-cho-mot-bai-toan-tren-toan-tuoi-tho-fig8.svg" alt="Hình vẽ Cách 8: hệ trục tọa độ vuông góc Oxy có gốc H trùng O"><figcaption>Hình vẽ Cách 8 (Hệ trục tọa độ \(Oxy\)).</figcaption></figure>

Chọn hệ trục tọa độ vuông góc có gốc là $$H$$, trục hoành là đường thẳng $$BC$$, trục tung là đường thẳng $$HA$$ (như hình vẽ).

Vì $$AH = 3HE$$ nên không mất tính tổng quát ta chọn $$A(0; 3)$$ và $$E(0; -1)$$. Gọi $$B(b; 0)$$ (với $$b < 0$$).

Khi đó hệ số góc của đường thẳng $$AB$$ là

$$\frac{y_2 - y_1}{x_2 - x_1} = \frac{0 - 3}{b - 0} = \frac{-3}{b}.$$

Gọi hệ số góc của đường thẳng $$AC$$ là $$k$$.

Vì $$AC \perp AB$$ nên $$\frac{-3}{b} \cdot k = -1 \Rightarrow k = \frac{b}{3}$$.

Do đó phương trình của đường thẳng $$AC$$ là $$y = \frac{b}{3}x + 3$$, cắt trục hoành tại $$C\left(\frac{-9}{b}; 0\right)$$.

Vì $$AC = 3AD$$ nên theo định lí Thales ta tìm được điểm $$D\left(\frac{-3}{b}; 2\right)$$.

Hệ số góc của đường thẳng $$BE$$ là

$$k_1 = \frac{-1 - 0}{0 - b} = \frac{1}{b}.$$

Hệ số góc của đường thẳng $$DE$$ là

$$k_2 = \frac{-1 - 2}{0 - \left(\frac{-3}{b}\right)} = -b.$$

Suy ra $$k_1 k_2 = \frac{1}{b} \cdot (-b) = -1$$.

Do đó $$BE \perp DE \Rightarrow \widehat{BED} = 90^\circ$$.
