---
layout: ttt_article
title: "Từ một số bài toán quen thuộc đến bài toán thi VMO năm 2019"
slug: "22-tu-mot-so-bai-toan-quen-thuoc-den-bai-toan-thi-vmo-nam-2019"
issue: "194"
order: 220
pages: "22–23"
magazine_pages: "22–23"
section: "Dành cho các nhà toán học nhỏ"
author: "Nguyễn Đăng Khoa"
month: 4
year: 2019
lang: vi
permalink: /ttt/194/22-tu-mot-so-bai-toan-quen-thuoc-den-bai-toan-thi-vmo-nam-2019/
---

*(GV. THPT chuyên Hùng Vương, Phú Thọ)*

*Kì thi chọn học sinh giỏi cấp Quốc gia môn Toán dành cho học sinh Trung học phổ thông VMO (Vietnam Mathematical Olympiad) được tổ chức hàng năm. Kì thi năm nay được diễn ra trong hai ngày 13.01 và 14.01.2019. Trong đề thi ngày đầu tiên xuất hiện một bài hình khá thú vị, qua bài viết này chúng tôi muốn trình bày bài toán đó bằng kiến thức ở THCS. Để tìm lời giải bài toán đó trước hết ta xét các bài toán sau:*

**Bài toán 1.** Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$ có trực tâm $$H$$ và trọng tâm $$G$$. Chứng minh rằng ba điểm $$H, G, O$$ thẳng hàng và $$HG = 2GO$$ ($$G$$ nằm giữa $$O$$ và $$H$$). *(Đường thẳng Euler).*

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/194/figures/22-tu-mot-so-bai-toan-quen-thuoc-den-bai-toan-thi-vmo-nam-2019-fig1.svg" alt="Đường tròn (O) ngoại tiếp tam giác ABC, trực tâm H, trọng tâm G, đường kính AK và trung điểm M của BC"><figcaption>Hình vẽ Bài toán 1 (Đường thẳng Euler).</figcaption></figure>

Vẽ các đường cao $$AD$$ và $$BE$$ của tam giác $$ABC$$ cắt nhau tại $$H$$, vẽ đường kính $$AK$$ của đường tròn $$(O)$$. Gọi $$M$$ là trung điểm của $$BC$$.

Ta có $$\widehat{ABK} = \widehat{ACK} = 90^\circ$$.

Từ đó $$BE \perp AC$$, $$KC \perp AC$$.

Do đó $$BH \parallel KC$$.

Chứng minh tương tự ta được $$CH \parallel KB$$.

Suy ra tứ giác $$BHCK$$ là hình bình hành.

Do đó $$M$$ là trung điểm của $$HK$$.

Từ đó suy ra $$OM$$ là đường trung bình của tam giác $$AHK$$.

Do đó $$OM \parallel AH$$, $$AH = 2OM$$.

Gọi $$P$$ là giao điểm của $$OH$$ và $$AM$$.

Theo hệ quả của định lí Thales ta có

$$\frac{AP}{PM} = \frac{AH}{OM} = 2 \Rightarrow AP = 2PM \Rightarrow AP = \frac{2}{3}AM.$$

Do đó $$P$$ trùng với $$G$$.

Vậy ba điểm $$H, G, O$$ thẳng hàng và $$HG = 2GO$$.

**Bài toán 2.** Cho tam giác $$ABC$$, đường tròn nội tiếp tam giác tiếp xúc với các cạnh $$BC, AC, AB$$ lần lượt tại $$D, E, F$$. Đường tròn bàng tiếp trong các góc $$A, B, C$$ tiếp xúc với $$BC, CA, AB$$ lần lượt tại $$M, K, P$$. Chứng minh rằng $$AD, BE, CF$$ đồng quy tại $$G$$ và $$AM, BK, CP$$ đồng quy tại $$N$$ *($$G$$ gọi là điểm Gergone, $$N$$ gọi là điểm Nagel)*.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/194/figures/22-tu-mot-so-bai-toan-quen-thuoc-den-bai-toan-thi-vmo-nam-2019-fig2.svg" alt="Tam giác ABC với đường tròn nội tiếp, điểm Gergonne G và điểm Nagel N"><figcaption>Hình vẽ Bài toán 2 (Điểm Gergonne \(G\) và điểm Nagel \(N\)).</figcaption></figure>

Ta dễ dàng chứng minh $$AP = BF = BD = CM$$, $$AF = BP = AE = CK$$, $$CE = CD = BM = AK$$.

Do đó

$$\frac{AF}{BF} \cdot \frac{BD}{CD} \cdot \frac{CE}{AE} = 1; \quad \frac{AP}{BP} \cdot \frac{BM}{CM} \cdot \frac{CK}{AK} = 1.$$

Theo định lí Ceva thì $$AD, BE, CF$$ đồng quy tại $$G$$ và $$AM, BK, CP$$ đồng quy tại $$N$$.

**Bài toán 3.** Cho hình bình hành $$ABCD$$, trên cạnh $$AB, BC$$ lần lượt lấy hai điểm $$E, F$$ sao cho $$AE = CF$$. Gọi $$K$$ là giao điểm của $$AF, CE$$. Chứng minh rằng $$DK$$ là tia phân giác của $$\widehat{ADC}$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/194/figures/22-tu-mot-so-bai-toan-quen-thuoc-den-bai-toan-thi-vmo-nam-2019-fig3.svg" alt="Hình bình hành ABCD với AE = CF, giao điểm K của AF và CE, giao điểm L của AD và CE"><figcaption>Hình vẽ Bài toán 3.</figcaption></figure>

Gọi $$L$$ là giao điểm của $$AD$$ và $$CE$$.

Áp dụng định lí Thales ta có

$$\frac{LD}{DC} = \frac{LA}{AE} = \frac{LA}{CF} = \frac{LK}{KC}.$$

Từ đó suy ra $$DK$$ là tia phân giác của $$\widehat{ADC}$$.

**Bài toán 4.** Cho tam giác $$ABC$$. Gọi trung điểm của $$BC, AC, AB$$ lần lượt là $$A_1, B_1, C_1$$. Chứng minh rằng điểm Nagel của tam giác $$A_1B_1C_1$$ đồng thời là tâm đường tròn nội tiếp tam giác $$ABC$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/194/figures/22-tu-mot-so-bai-toan-quen-thuoc-den-bai-toan-thi-vmo-nam-2019-fig4.svg" alt="Tam giác ABC với tam giác trung bình A1B1C1 và điểm Nagel N đồng thời là tâm nội tiếp tam giác ABC"><figcaption>Hình vẽ Bài toán 4.</figcaption></figure>

Gọi $$X, Y, Z$$ lần lượt là tiếp điểm của các đường tròn bàng tiếp trong các góc $$A_1, B_1, C_1$$ của tam giác $$A_1B_1C_1$$ với các cạnh $$B_1C_1, A_1C_1, A_1B_1$$. Gọi $$N$$ là điểm Nagel của tam giác $$A_1B_1C_1$$.

Ta dễ dàng chứng minh $$C_1Y = B_1Z$$.

Áp dụng bài toán 3 ta có $$AN$$ là tia phân giác $$\widehat{BAC}$$.

Chứng minh tương tự thì ta được $$BN$$ là tia phân giác $$\widehat{ABC}$$.

Vậy $$N$$ là tâm đường tròn nội tiếp tam giác $$ABC$$.

**Nhận xét.** *Tam giác $$A_1B_1C_1$$ được gọi là tam giác trung bình của tam giác $$ABC$$ (tam giác median) và ngược lại tam giác $$ABC$$ là tam giác anti-median của tam giác $$A_1B_1C_1$$.*

**Bài toán 5.** Cho tam giác $$ABC$$ có tâm đường tròn nội tiếp là $$I$$, trọng tâm $$G$$ và điểm Nagel là $$N$$. Chứng minh rằng ba điểm $$I, G, N$$ thẳng hàng và $$GN = 2GI$$ ($$G$$ nằm giữa $$N$$ và $$I$$).

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/194/figures/22-tu-mot-so-bai-toan-quen-thuoc-den-bai-toan-thi-vmo-nam-2019-fig5.svg" alt="Tam giác anti-median A'B'C' của tam giác ABC với ba điểm I, G, N thẳng hàng"><figcaption>Hình vẽ Bài toán 5.</figcaption></figure>

Gọi tam giác $$A'B'C'$$ là tam giác anti-median của tam giác $$ABC$$.

Khi đó $$G, N$$ lần lượt là trọng tâm, tâm đường tròn nội tiếp của tam giác $$A'B'C'$$.

Suy ra $$\triangle AGI \backsim \triangle A'GN$$ nên ba điểm $$I, G, N$$ thẳng hàng và $$\frac{GN}{GI} = \frac{GA'}{GA} = 2$$.

*(Kì sau đăng tiếp)*
