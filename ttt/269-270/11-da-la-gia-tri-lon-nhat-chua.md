---
layout: ttt_article
title: "Đã là giá trị lớn nhất chưa? và Kết quả Còn phân vân gì hay không? (TTT2 số 267)"
issue: "269-270"
section: "Sai ở đâu? Sửa cho đúng"
author: "Nguyễn Tri Phương, Vi Mạnh Tường"
pages: "11–12"
permalink: /ttt/269-270/11-da-la-gia-tri-lon-nhat-chua/
order: 110
---

**NGUYỄN TRI PHƯƠNG** *(Trường THCS Nhơn Mỹ, Gia Lai)*

**Bài toán.** Cho $$A$$ là điểm chính giữa của nửa đường tròn tâm $$O$$ đường kính $$BC$$ cố định. Một điểm $$D$$ di chuyển trên đoạn $$OB$$ ($$D$$ không trùng với $$O, B$$). Đường thẳng qua $$D$$ và vuông góc với $$BO$$ cắt tia $$CA$$ tại $$E$$. Đoạn thẳng $$EB$$ cắt nửa đường tròn tại điểm thứ hai $$F$$. Gọi $$H$$ là giao điểm của $$CF$$ và $$ED$$. Xác định vị trí điểm $$D$$ để biểu thức $$HF \cdot HC$$ đạt giá trị lớn nhất.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/da-la-gia-tri-lon-nhat-chua-fig1.svg" alt="Nửa đường tròn tâm O đường kính BC, A là điểm chính giữa cung BC, D trên OB, DE vuông góc BC cắt CA tại E, EB cắt nửa đường tròn tại F, H là giao điểm của CF và ED">
  <figcaption>Hình vẽ minh họa bài toán Đã là giá trị lớn nhất chưa?.</figcaption>
</figure>

Các tam giác $$EFH$$ và $$CDH$$ đồng dạng nên

$$
HF \cdot HC = HE \cdot HD \le \frac{(HE + HD)^2}{4} = \frac{DE^2}{4}.
$$

Dấu đẳng thức xảy ra khi

$$
HE = HD = DB = \frac{1}{2} ED = \frac{1}{2} CD = \frac{1}{3} BC.
$$

Suy ra $$DE = DC = \dfrac{2}{3} BC$$ nên $$HF \cdot HC \le \dfrac{BC^2}{9}$$.

Vậy giá trị lớn nhất của biểu thức $$HF \cdot HC$$ là $$\dfrac{BC^2}{9}$$ khi điểm $$D$$ cách $$B$$ một đoạn bằng $$\dfrac{1}{3} BC$$.

*Theo bạn, giá trị trên đã là giá trị lớn nhất chưa?*

## Kết quả (TTT2 số 267): CÒN PHÂN VÂN GÌ HAY KHÔNG?

**Phân tích.** Lời giải đưa ra còn thiếu trường hợp các điểm $$C$$ và $$D$$ nằm trên cung nhỏ $$AB$$ của đường tròn $$(O)$$.

**Lời giải hoàn chỉnh.**

**TH1.** Các điểm $$C$$ và $$D$$ nằm trên cung lớn $$AB$$ của đường tròn $$(O)$$.

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/da-la-gia-tri-lon-nhat-chua-fig2.svg" alt="Đường tròn tâm O với các điểm C và D nằm trên cung lớn AB">
  <figcaption>Trường hợp 1: Các điểm \(C\) và \(D\) nằm trên cung lớn \(AB\).</figcaption>
</figure>

Xét đường tròn $$(O)$$, ta có:

$$
\widehat{BAD} = \widehat{BAC} + \widehat{CAD} = \frac{1}{2}(\widehat{BOC} + \widehat{COD}) = 50^\circ,
$$

$$
\widehat{ADC} = \widehat{ADB} + \widehat{BDC} = \frac{1}{2}(\widehat{AOB} + \widehat{BOC}) = 75^\circ.
$$

Từ đó suy ra $$\widehat{ABC} = 180^\circ - \widehat{ADC} = 105^\circ$$, $$\widehat{BCD} = 180^\circ - \widehat{BAD} = 130^\circ$$.

**TH2.** Các điểm $$C$$ và $$D$$ nằm trên cung nhỏ $$AB$$ của đường tròn $$(O)$$.

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/da-la-gia-tri-lon-nhat-chua-fig3.svg" alt="Đường tròn tâm O với các điểm C và D nằm trên cung nhỏ AB">
  <figcaption>Trường hợp 2: Các điểm \(C\) và \(D\) nằm trên cung nhỏ \(AB\).</figcaption>
</figure>

Vì $$\widehat{AOB} = 110^\circ,\ \widehat{BOC} = 40^\circ,\ \widehat{COD} = 60^\circ$$ nên ta có $$\widehat{AOD} = 10^\circ$$.

Các tam giác $$BOC, COD, AOD$$ cân tại $$O$$ và đều đã biết số đo góc ở đỉnh nên ta tính được $$\widehat{BCO} = 70^\circ,\ \widehat{DCO} = \widehat{CDO} = 60^\circ,\ \widehat{ADO} = 85^\circ$$.

Suy ra $$\widehat{BCD} = \widehat{BCO} + \widehat{DCO} = 130^\circ$$, $$\widehat{ADC} = \widehat{CDO} + \widehat{ADO} = 145^\circ$$.

Từ đó suy ra $$\widehat{ABC} = 180^\circ - \widehat{ADC} = 35^\circ$$, $$\widehat{BAD} = 180^\circ - \widehat{BCD} = 50^\circ$$.

Vậy số đo các góc của tứ giác $$ABCD$$ lần lượt là $$50^\circ, 105^\circ, 130^\circ, 75^\circ$$ hoặc $$50^\circ, 35^\circ, 130^\circ, 145^\circ$$.

**Nhận xét.** Kì này không có bạn nào chỉ ra lỗi sai và đưa ra lời giải đúng, phần thưởng đành gác lại cho kì sau.

**VI MẠNH TƯỜNG**
