---
layout: ttt_article
title: "Chứng minh tam giác là tam giác cân như thế nào?"
slug: "02-chung-minh-tam-giac-la-tam-giac-can-nhu-the-nao"
issue: 196
month: 6
year: 2019
order: 20
pages: "2–3"
magazine_pages: "2–3"
section: "Giải toán thế nào?"
author: "Thái Nhật Phượng (GV. THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)"
lang: vi
permalink: /ttt/196/02-chung-minh-tam-giac-la-tam-giac-can-nhu-the-nao/
---

*Khi giải toán hình học lớp 7, chúng ta thường gặp dạng toán chứng minh một tam giác là tam giác cân. Bài viết này sẽ giới thiệu một số cách chứng minh để giúp các bạn học sinh nhanh giải tốt hơn dạng toán này.*

## Phương pháp 1. Chứng minh tam giác có hai cạnh bằng nhau hoặc hai góc bằng nhau

**Bài toán 1.** Cho tam giác $$ABC$$ cân tại $$A$$. Trên các cạnh $$AB, AC$$ thứ tự lấy các điểm $$E, F$$ sao cho $$AE = AF$$. Gọi $$D$$ là giao điểm của $$BF$$ và $$CE$$. Chứng minh rằng các tam giác $$BDC$$ và $$EDF$$ là tam giác cân.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/196/figures/chung-minh-tam-giac-can-fig1.svg" alt="Tam giác ABC cân tại A, E trên AB, F trên AC sao cho AE = AF, D là giao điểm BF và CE"><figcaption>Minh họa lời giải Bài toán 1.</figcaption></figure>

Xét $$\triangle BCF$$ và $$\triangle CBE$$ có:

- $$BC$$ chung;
- $$\widehat{BCF} = \widehat{CBE}$$ (vì $$\triangle ABC$$ cân tại $$A$$);
- $$CF = AC - AF = AB - AE = BE$$.

Suy ra $$\triangle BCF = \triangle CBE$$ (c.g.c). $$(1)$$

Từ đó suy ra $$\widehat{FBC} = \widehat{ECB}$$. Do đó $$\triangle BDC$$ cân tại $$D$$.

Từ $$(1)$$ suy ra $$BF = CE$$. Ta lại có $$DB = DC$$ (vì $$\triangle BDC$$ cân tại $$D$$).

Do đó $$DF = DE$$. Suy ra $$\triangle EDF$$ cân tại $$D$$.

- **Nhận xét.** *Nếu một tam giác có hai cạnh bằng nhau thì tam giác đó là tam giác cân.*

**Bài toán 2.** Cho tam giác $$ABC$$ vuông tại $$A$$ với đường cao $$AH$$. Kẻ tia phân giác của góc $$HAC$$ cắt $$BC$$ tại $$D$$. Chứng minh rằng $$\triangle ABD$$ là tam giác cân.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/196/figures/chung-minh-tam-giac-can-fig2.svg" alt="Tam giác ABC vuông tại A, đường cao AH, tia phân giác AD của góc HAC"><figcaption>Minh họa lời giải Bài toán 2.</figcaption></figure>

Ta có $$\widehat{ADB} = \widehat{DAC} + \widehat{ACB}$$ (vì $$\widehat{ADB}$$ là góc ngoài của tam giác $$ADC$$). $$(1)$$

Từ giả thiết ta có $$\widehat{DAH} = \widehat{DAC}$$. $$(2)$$

Ta lại có $$\widehat{ACB} = \widehat{HAB}$$ (cùng phụ với $$\widehat{ABC}$$). $$(3)$$

Từ $$(1), (2)$$ và $$(3)$$ suy ra $$\widehat{ADB} = \widehat{BAD}$$.

Suy ra $$\triangle ABD$$ cân tại $$B$$.

- **Nhận xét.** *Nếu một tam giác có hai góc bằng nhau thì tam giác đó là tam giác cân.*

**Bài toán 3.** Cho tam giác $$ABC$$. Trên các cạnh $$AB, AC$$ thứ tự lấy các điểm $$E, F$$ sao cho $$BE + CF = BC$$. Các đường phân giác trong của $$\triangle ABC$$ cắt nhau tại $$I$$. Chứng minh rằng $$\triangle EIF$$ là tam giác cân.

**Lời giải.** Trên cạnh $$BC$$ lấy điểm $$D$$ sao cho $$BD = BE$$.

<figure class="ttt-figure"><img src="/public/ttt/196/figures/chung-minh-tam-giac-can-fig3.svg" alt="Tam giác ABC có tâm nội tiếp I, E trên AB, F trên AC với BE + CF = BC, D trên BC với BD = BE"><figcaption>Minh họa lời giải Bài toán 3.</figcaption></figure>

Theo giả thiết ta có $$BE + CF = BC$$. Suy ra $$CD = CF$$.

Xét $$\triangle BID$$ và $$\triangle BIE$$ có $$BD = BE, \; \widehat{IBE} = \widehat{IBD}$$ và $$BI$$ là cạnh chung.

Suy ra $$\triangle BID = \triangle BIE$$ (c.g.c). Do đó $$ID = IE$$.

Tương tự ta có $$ID = IF$$. Suy ra $$IE = IF$$. Vậy $$\triangle EIF$$ là tam giác cân.

## Phương pháp 2. Chứng minh tam giác có hai trong các đường: đường cao, đường trung tuyến, đường phân giác trùng nhau

**Bài toán 4.** Cho tam giác $$ABC$$ vuông tại $$A$$. Gọi $$M$$ là trung điểm của cạnh huyền $$BC$$. Chứng minh rằng $$\triangle AMC$$ cân tại $$M$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/196/figures/chung-minh-tam-giac-can-fig4.svg" alt="Tam giác ABC vuông tại A, M là trung điểm BC, N là trung điểm AC"><figcaption>Minh họa lời giải Bài toán 4.</figcaption></figure>

**Bổ đề.** Cho tam giác $$ABC$$ có $$M, N$$ thứ tự là trung điểm của $$AB, AC$$ thì $$MN \parallel BC$$ và $$MN = \dfrac{BC}{2}$$.

*Bạn đọc tự chứng minh bổ đề trên.*

Quay trở lại bài toán. Gọi $$N$$ là trung điểm của $$AC$$. Theo bổ đề ta có $$MN \parallel BC$$ *(lưu ý bản gốc dùng bổ đề tương ứng cho hai trung điểm $$M, N$$ của $$BC, AC$$ nên $$MN \parallel AB$$)*.

Ta lại có $$AB \perp AC$$. Suy ra $$MN \perp AC$$.

Xét $$\triangle AMC$$ có đường cao $$MN$$ đồng thời là đường trung tuyến. Suy ra $$\triangle AMC$$ cân tại $$M$$.

- **Nhận xét.** *Trong một tam giác nếu có đồng thời hai trong ba đường: đường cao, đường trung tuyến, đường phân giác kẻ từ cùng một đỉnh trùng nhau thì tam giác đó là tam giác cân.*

**Bài toán 5.** Cho tam giác $$ABC$$ có trực tâm $$H$$. Gọi $$M$$ là trung điểm của $$BC$$. Đường thẳng đi qua $$H$$ vuông góc $$HM$$ cắt $$AB, AC$$ theo thứ tự tại $$E, F$$. Chứng minh rằng $$ME = MF$$.

<figure class="ttt-figure"><img src="/public/ttt/196/figures/chung-minh-tam-giac-can-fig5.svg" alt="Tam giác ABC có trực tâm H, trung điểm M của BC, đường qua H vuông góc HM cắt AB, AC tại E, F và điểm D đối xứng C qua H"><figcaption>Minh họa lời giải Bài toán 5.</figcaption></figure>

**Lời giải.** Lấy điểm $$D$$ sao cho $$H$$ là trung điểm của $$CD$$. Theo bổ đề ở bài toán 4 thì $$HM \parallel DB$$.

Mặt khác $$HM \perp EF$$ nên $$HE \perp BD$$.

Do đó $$E$$ là trực tâm của tam giác $$HBD$$. Gọi $$I$$ là giao điểm của $$DE$$ và $$HB$$.

Ta có $$\widehat{IDH} = \widehat{ABH}$$ (cùng phụ với góc $$\widehat{DHB}$$).

Vì $$H$$ là trực tâm của tam giác $$ABC$$ nên $$\widehat{ABH} = \widehat{FCH}$$ (cùng phụ góc $$\widehat{BAC}$$).

Như vậy ta có $$\triangle DEH = \triangle CFH$$ (g.c.g). Do đó $$HE = HF$$.

Suy ra tam giác $$MEF$$ có đường cao $$MH$$ đồng thời là đường trung tuyến. Do đó tam giác $$MEF$$ cân tại $$M$$.

Vậy $$ME = MF$$ (đpcm).

## Bài tập vận dụng

*Các bạn hãy vận dụng để giải các bài toán sau nhé.*

**Bài 1.** Cho tam giác $$ABC$$ nhọn với các đường cao $$AD, BE, CF$$ cắt nhau tại $$H$$. Đường thẳng đi qua $$H$$ song song với $$BC$$ cắt $$DE, DF$$ thứ tự tại $$I$$ và $$K$$. Chứng minh rằng $$\triangle IDK$$ là tam giác cân.

**Bài 2.** Cho tam giác $$ABC$$ với $$\widehat{BAC} = 36^\circ, \; \widehat{ABC} = 72^\circ$$. Tia phân giác của góc $$ABC$$ cắt $$AC$$ tại $$D$$. Chứng minh rằng các tam giác $$ABC, ADB, BCD$$ là tam giác cân.

**Bài 3.** Cho tam giác $$ABC$$ cân tại $$A$$. Trên cạnh $$AB$$ lấy điểm $$E$$ và trên tia đối tia $$CA$$ lấy điểm $$F$$ sao cho $$CF = BE$$. Gọi $$I$$ là giao điểm của $$EF$$ và $$BC$$. Đường thẳng vuông góc với $$EF$$ tại $$I$$ cắt $$AF$$ tại $$D$$. Chứng minh rằng $$\triangle EDF$$ là tam giác cân.
