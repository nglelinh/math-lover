---
layout: ttt_article
title: "Tính tỉ số hai đoạn thẳng thông qua tỉ số diện tích của hai tam giác"
slug: "04-tinh-ti-so-hai-doan-thang"
section: "Học ra sao? Giải toán thế nào?"
author: "Nguyễn Anh Tuấn (GV THCS Hòa Hiếu 2, TX. Thái Hòa, Nghệ An)"
issue: 151
month: 9
year: 2015
magazine_pages: "4, 3"
lang: vi
permalink: /ttt/151/04-tinh-ti-so-hai-doan-thang/
---

Khi gặp một số bài toán liên quan đến tỉ số của hai đoạn thẳng chúng ta thường dùng phép phân tích ngược để tìm ra cặp tam giác đồng dạng hoặc sử dụng định lí Talét. Tuy nhiên trong một số trường hợp thì công việc đó cũng gặp rất nhiều khó khăn, thậm chí không thực hiện được. Mặt khác với học sinh lớp 6, 7 và đầu lớp 8 khi chưa học đến kiến thức về tam giác đồng dạng và định lí Talét thì sẽ không giải được bài. Chúng ta có thể giải các bài toán đó bằng phương pháp dùng tỉ số diện tích của hai tam giác. Sau đây là một số kết quả quan trọng (bạn đọc tự vẽ hình) dùng để chứng minh:

**Kết quả 1.** Cho tam giác $$ABC$$, $$M$$ là điểm tùy ý trên đường thẳng $$BC$$, khi đó ta có $$\dfrac{BM}{CM} = \dfrac{S_{ABM}}{S_{ACM}}$$.

**Kết quả 2.** Cho tam giác $$ABC$$, $$d$$ là đường thẳng đi qua $$A$$ và song song với $$BC$$, $$M$$ là một điểm tùy ý thuộc nửa mặt phẳng bờ $$BC$$ chứa điểm $$A$$, khi đó điểm $$M$$ thuộc đường thẳng $$d$$ khi và chỉ khi $$S_{MBC} = S_{ABC}$$.

*Chúng ta xét một số ví dụ minh họa.*

**Ví dụ 1.** Cho tam giác $$ABC$$ có $$AB < AC$$. Chứng minh rằng nếu một đường thẳng cắt cạnh $$AB$$ ở $$D$$, cắt cạnh $$AC$$ ở $$E$$, và cắt tia đối của tia $$CB$$ ở $$K$$ sao cho $$BD = CE$$ thì tỉ số $$\dfrac{KE}{KD}$$ không đổi.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/151/figures/p04-fig1.svg" alt="Tam giác ABC với D thuộc AB, E thuộc AC, đường thẳng DE cắt tia đối CB tại K"><figcaption>Hình vẽ minh họa Ví dụ 1.</figcaption></figure>

Ta có

$$\dfrac{KE}{KD} = \dfrac{S_{BKE}}{S_{BKD}} = \dfrac{S_{CEK}}{S_{CKD}} = \dfrac{S_{BKE} - S_{CEK}}{S_{BKD} - S_{CKD}} = \dfrac{S_{BCE}}{S_{BCD}}. \quad (1)$$

Mặt khác

$$\dfrac{S_{BCE}}{S_{BCD}} = \dfrac{S_{BCE}}{S_{BAC}} \cdot \dfrac{S_{BAC}}{S_{BCD}} = \dfrac{CE}{CA} \cdot \dfrac{AB}{BD} = \dfrac{AB}{CA} \quad (2)$$

(vì $$CE = BD$$).

Từ $$(1)$$ và $$(2)$$ suy ra $$\dfrac{KE}{KD} = \dfrac{AB}{AC}$$ (không đổi).

**Ví dụ 2.** Cho tứ giác $$ABCD$$ có $$E, F$$ lần lượt là trung điểm của các cạnh $$AD, BC$$. Đường thẳng $$EF$$ cắt các đường thẳng $$AB, CD$$ lần lượt tại $$M, N$$. Chứng minh rằng $$MA \cdot NC = MB \cdot ND$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/151/figures/p04-fig2.svg" alt="Tứ giác ABCD với E, F là trung điểm AD, BC và đường thẳng EF cắt AB, CD tại M, N"><figcaption>Hình vẽ minh họa Ví dụ 2.</figcaption></figure>

Ta có

$$\dfrac{MA}{MB} = \dfrac{S_{EAM}}{S_{EBM}} = \dfrac{S_{FAM}}{S_{FBM}} = \dfrac{S_{EAM} - S_{FAM}}{S_{EBM} - S_{FBM}} = \dfrac{S_{FAE}}{S_{EBF}}. \quad (1)$$

$$\dfrac{ND}{NC} = \dfrac{S_{EDN}}{S_{ECN}} = \dfrac{S_{FDN}}{S_{FCN}} = \dfrac{S_{EDN} - S_{FDN}}{S_{ECN} - S_{FCN}} = \dfrac{S_{FDE}}{S_{ECF}}. \quad (2)$$

Vì $$E, F$$ lần lượt là trung điểm của $$AD$$ và $$BC$$ nên ta có $$S_{FAE} = S_{FDE}$$; $$S_{EBF} = S_{ECF}$$. $$(3)$$

Từ $$(1)$$, $$(2)$$ và $$(3)$$ suy ra

$$\dfrac{MA}{MB} = \dfrac{ND}{NC} \Rightarrow MA \cdot NC = MB \cdot ND.$$

**Ví dụ 3.** Cho tứ giác $$ABCD$$ có $$M, N$$ lần lượt là trung điểm của các đường chéo $$BD, AC$$ ($$M$$ khác $$N$$). Đường thẳng $$MN$$ cắt $$AD$$ và $$BC$$ lần lượt ở $$E$$ và $$F$$. Chứng minh rằng $$AE \cdot BF = DE \cdot CF$$.

**Lời giải.** Giả sử điểm $$M$$ nằm giữa $$E$$ và $$N$$. (Nếu khác thì xét tương tự).

<figure class="ttt-figure"><img src="/public/ttt/151/figures/p03-fig1.svg" alt="Tứ giác ABCD với M, N là trung điểm các đường chéo BD, AC và đường thẳng MN cắt AD, BC tại E, F"><figcaption>Hình vẽ minh họa Ví dụ 3.</figcaption></figure>

Ta có

$$\dfrac{AE}{DE} = \dfrac{S_{NAE}}{S_{NDE}} = \dfrac{S_{MAE}}{S_{MDE}} = \dfrac{S_{NAE} - S_{MAE}}{S_{NDE} - S_{MDE}} = \dfrac{S_{MAN}}{S_{NMD}}. \quad (1)$$

$$\dfrac{CF}{BF} = \dfrac{S_{MCF}}{S_{MBF}} = \dfrac{S_{NCF}}{S_{NBF}} = \dfrac{S_{MCF} - S_{NCF}}{S_{MBF} - S_{NBF}} = \dfrac{S_{MCN}}{S_{NMB}}. \quad (2)$$

Vì $$M$$ và $$N$$ lần lượt là trung điểm của $$AD$$ và $$BC$$ nên $$S_{MAN} = S_{MNC}$$; $$S_{NMD} = S_{NMB}$$. $$(3)$$

Từ $$(1)$$, $$(2)$$ và $$(3)$$ suy ra

$$\dfrac{AE}{DE} = \dfrac{CF}{BF} \Rightarrow AE \cdot BF = DE \cdot CF.$$

## Bài tập

**Bài 1.** Cho tam giác $$ABC$$, đường trung tuyến $$AM$$, điểm $$D$$ thuộc cạnh $$AC$$. Gọi $$I$$ là giao điểm của $$AM$$ và $$BD$$. Qua $$C$$ kẻ đường thẳng song song với $$AB$$, cắt $$BD$$ ở $$K$$. Chứng minh rằng $$IB^2 = ID \cdot IK$$.

**Bài 2.** Đường thẳng $$d$$ đi qua đỉnh $$A$$ của hình bình hành $$ABCD$$ cắt $$BD, BC$$ và $$DC$$ theo thứ tự ở $$E, K, G$$. Chứng minh rằng

$$\dfrac{1}{AE} = \dfrac{1}{AK} + \dfrac{1}{AG}.$$

**Bài 3.** Cho tam giác $$ABC$$, đường trung tuyến $$AD$$, $$M$$ là trung điểm của $$AD$$. Các tia $$BM, CM$$ lần lượt cắt các cạnh $$AC, AB$$ tại $$E$$ và $$F$$. Chứng minh rằng

$$\dfrac{MF}{CM - MF} + \dfrac{ME}{BM - ME} = 1.$$

**Bài 4.** Cho tam giác $$ABC$$ đều. Trên tia $$BA$$ lấy điểm $$E$$ ($$A$$ nằm giữa $$B$$ và $$E$$). Gọi $$D$$ là điểm đối xứng với $$E$$ qua $$BC$$, $$CD$$ cắt $$AB$$ tại $$F$$. Chứng minh rằng

$$\dfrac{1}{BC} = \dfrac{1}{BD} + \dfrac{1}{BF}.$$
