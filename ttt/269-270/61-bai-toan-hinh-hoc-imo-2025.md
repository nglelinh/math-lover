---
layout: ttt_article
title: "Bài toán Hình học trong kì thi Olympic Toán quốc tế năm 2025"
issue: "269-270"
section: "Nhìn ra thế giới"
author: "Nguyễn Duy Khương (CLB Toán Lim - Hà Nội)"
pages: "61–62"
order: 61
permalink: /ttt/269-270/61-bai-toan-hinh-hoc-imo-2025/
---

Kì thi Olympic Toán Quốc tế lần thứ 66 được tổ chức từ ngày 10-20/7/2025 tại thành phố Sunshine Coast bang Queensland, Úc, với sự tham gia của hơn 639 thí sinh đến từ 113 đoàn đại diện cho các quốc gia và vùng lãnh thổ. Đây là lần thứ hai Úc đăng cai tổ chức IMO, sau lần đầu tiên vào năm 1988. Đoàn Việt Nam với 6 thành viên tham dự đã đạt kết quả toàn đoàn đứng thứ 9 về tổng điểm. Kết quả chi tiết bao gồm: 2 huy chương vàng, 3 huy chương bạc, 1 huy chương đồng. Đặc biệt, năm nay bài toán Hình học ở vị trí thứ hai là của Việt Nam đề xuất. Đây là lần thứ tư Việt Nam có bài toán được chọn vào đề thi chính thức của IMO, sau các năm 1977, 1982 và 1987.

**Bài toán (P2 IMO 2025).** Cho các đường tròn $$\Omega$$ và $$\Gamma$$ có tâm tương ứng là $$M$$ và $$N$$ sao cho bán kính của $$\Omega$$ nhỏ hơn bán kính của $$\Gamma$$. Giả sử các đường tròn $$\Omega$$ và $$\Gamma$$ cắt nhau tại các điểm phân biệt $$A$$ và $$B$$. Đường thẳng $$MN$$ cắt $$\Omega$$ tại điểm $$C$$ và cắt $$\Gamma$$ tại điểm $$D$$, sao cho thứ tự các điểm trên đường thẳng đó lần lượt là $$C, M, N, D$$. Gọi $$P$$ là tâm đường tròn ngoại tiếp tam giác $$ACD$$. Đường thẳng $$AP$$ cắt lại $$\Omega$$ tại điểm $$E$$ khác $$A$$. Đường thẳng $$AP$$ cắt lại $$\Gamma$$ tại điểm $$F$$ khác $$A$$. Gọi $$H$$ là trực tâm của tam giác $$PMN$$. Chứng minh rằng đường thẳng đi qua $$H$$ và song song với $$AP$$ tiếp xúc với đường tròn ngoại tiếp tam giác $$BEF$$.

**Lời giải.**

Trước hết ta chứng minh $$DF$$ song song với $$AC$$. Tam giác $$ACD$$ nội tiếp đường tròn tâm $$P$$ có $$AB$$ vuông góc với $$CD$$ nên $$\widehat{BAC} = \widehat{PAD}$$.

Kẻ đường cao $$DG$$ của tam giác $$ADF$$ ta có $$\widehat{ACD} = 90^\circ - \widehat{BAC} = 90^\circ - \widehat{PAD} = \widehat{ADG}$$.

Lại có $$\widehat{ADC} = \widehat{FDG}$$ nên $$\widehat{ADG} = \widehat{FDC}$$.

Suy ra $$\widehat{ACD} = \widehat{FDC}$$ nên $$DF$$ song song với $$AC$$.

<figure class="ttt-figure">
<img src="/public/ttt/269-270/figures/61-bai-toan-hinh-hoc-imo-2025-fig1.svg" alt="Hình vẽ chứng minh DF song song với AC trong bài P2 IMO 2025">
<figcaption>Hình 1: Chứng minh \(DF \parallel AC\).</figcaption>
</figure>

Chứng minh tương tự ta cũng có $$CE$$ song song với $$AD$$.

Quay trở lại bài toán.

Gọi $$AP$$ cắt $$MN$$ tại $$S$$.

Ta có $$\widehat{MSB} = 90^\circ - \widehat{ABS} = 90^\circ - \widehat{BAS} = \widehat{MEB}$$, suy ra các điểm $$M, S, E, B$$ cùng thuộc một đường tròn.

Gọi $$ME$$ cắt $$NF$$ tại $$K$$.

Từ $$DF \parallel AC$$ và $$CE \parallel AD$$ ta có $$NF \parallel AM$$ và $$ME \parallel AN$$. Do đó $$\widehat{EKF} = 180^\circ - \widehat{MAN}$$.

Gọi $$CD$$ cắt $$BE, BF$$ theo thứ tự tại $$T, J$$.

Để ý $$\widehat{SAT} = \widehat{SBE} = \widehat{SME}$$ nên các điểm $$A, M, E, T$$ cùng thuộc một đường tròn.

Tương tự các điểm $$A, N, F, J$$ cùng thuộc một đường tròn.

Do đó $$\widehat{EBF} = 180^\circ - \widehat{BEF} - \widehat{BFE} = 180^\circ - \widehat{AMN} - \widehat{ANM} = \widehat{MAN}$$.

Vậy ta có $$\widehat{EKF} + \widehat{EBF} = 180^\circ$$ suy ra $$E, B, F, K$$ cùng thuộc một đường tròn.

<figure class="ttt-figure">
<img src="/public/ttt/269-270/figures/61-bai-toan-hinh-hoc-imo-2025-fig2.svg" alt="Hình vẽ cấu hình đầy đủ của bài toán P2 IMO 2025 với các điểm A, B, C, D, M, N, P, E, F, S, T, J, K, H">
<figcaption>Hình 2: Cấu hình các đường tròn đồng viên của bài toán.</figcaption>
</figure>

Từ đó ta thu được $$\widehat{BFE} = \widehat{ANM} = 2\widehat{ADC} = \widehat{CPA}$$ do đó $$BF \parallel PC$$. Tương tự $$BE \parallel PD$$.

Khi đó $$\widehat{EPC} = \widehat{BFE} = \widehat{ANM} = \widehat{EMN}$$, suy ra $$C, M, E, P$$ cùng thuộc một đường tròn. Tương tự $$D, N, F, P$$ cùng thuộc một đường tròn.

Vì thế $$\widehat{EPM} = \widehat{HMN} = \widehat{HPN}$$, suy ra $$EP$$ đi qua tâm đường tròn ngoại tiếp tam giác $$PMN$$.

Ta có $$\widehat{MAE} = \widehat{BTJ} = \widehat{BJT} = \widehat{FJN} = \widehat{FAN}$$, suy ra $$AP$$ là phân giác của góc $$MAN$$.

Ta quy về bài toán mới: Cho tam giác $$PMN$$ nội tiếp đường tròn $$(O)$$, $$H$$ là trực tâm. Dựng điểm $$A$$ thuộc $$PO$$ sao cho $$AP$$ là phân giác của góc $$MAN$$. Dựng các điểm $$E$$ và $$F$$ thuộc $$PO$$ sao cho $$ME \parallel AN$$ và $$NF \parallel AM$$. $$ME$$ cắt $$NF$$ tại $$K$$. Chứng minh $$HK$$ song song với $$PO$$.

**Chứng minh.** Ta cần chứng minh $$HK$$ là phân giác của góc $$MKN$$.

Từ $$AO$$ là phân giác của góc $$MAN$$ và $$OM = ON$$ suy ra tứ giác $$ONAM$$ nội tiếp.

Ta có

$$\widehat{HME} = \widehat{EMN} - \widehat{HMN} = \widehat{ANM} - (90^\circ - \widehat{PNM}) = 180^\circ - 2\widehat{PNM} - 90^\circ + \widehat{PNM} = 90^\circ - \widehat{PNM} = \widehat{HMN}.$$

Tương tự thì $$\widehat{HNF} = \widehat{HNM}$$.

Từ đó $$KH$$ là phân giác góc $$MKN$$.

Để ý $$MK \parallel AN$$, $$NK \parallel AM$$ và $$KH$$ là phân giác của góc $$MKN$$, $$AO$$ là phân giác của góc $$MAN$$ nên $$KH \parallel AO$$.

<figure class="ttt-figure">
<img src="/public/ttt/269-270/figures/61-bai-toan-hinh-hoc-imo-2025-fig3.svg" alt="Hình vẽ bài toán quy về với tam giác PMN nội tiếp đường tròn (O), trực tâm H và các điểm A, E, F, K">
<figcaption>Hình 3: Bài toán quy về trong đường tròn \((O)\).</figcaption>
</figure>
