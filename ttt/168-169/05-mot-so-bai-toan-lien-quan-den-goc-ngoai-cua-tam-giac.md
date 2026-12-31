---
layout: ttt_article
title: "Một số bài toán liên quan đến góc ngoài của tam giác"
slug: mot-so-bai-toan-lien-quan-den-goc-ngoai-cua-tam-giac
section: "Dành cho học sinh lớp 6 & 7"
author: "PGS. TS. Lê Quốc Hán; ThS. Lê Thị Ngọc Thúy"
issue: "168-169"
month: 2
year: 2017
magazine_pages: "5–6"
lang: vi
permalink: /ttt/168-169/mot-so-bai-toan-lien-quan-den-goc-ngoai-cua-tam-giac/
---

*Bài viết này chúng ta sẽ sử dụng tính chất sau để giải các bài toán hình học sau: Góc ngoài của một tam giác bằng tổng hai góc trong không kề với nó.*

### 1. Nhận dạng góc ngoài của tam giác

Góc trong tam giác dễ nhận ra, nhưng trong một số bài toán, việc nhận biết và sử dụng góc ngoài của tam giác không dễ. Chúng ta cần chú ý góc ngoài của tam giác là góc kề bù với một góc trong của tam giác.

**Ví dụ 1.** Tính tổng các góc ở đỉnh của một hình ngôi sao năm cánh.

**Phân tích.** *Ta đưa việc xét tổng của các góc cần tính ở các đỉnh $$A, B, C, D, E$$ về xét tổng các góc của tam giác $$AMN$$.*

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/168-169/figures/mot-so-bai-toan-lien-quan-den-goc-ngoai-cua-tam-giac-fig1.svg" alt="Hình ngôi sao năm cánh ABCDE với các giao điểm M, N, P, Q, R"/>
  <figcaption>Hình vẽ minh họa Ví dụ 1</figcaption>
</figure>

Vì $$\widehat{AMN}$$ là góc ngoài của tam giác $$MEC$$ nên $$\widehat{AMN} = \widehat{C} + \widehat{E}$$.

Vì $$\widehat{ANM}$$ là góc ngoài của tam giác $$NBD$$ nên $$\widehat{ANM} = \widehat{B} + \widehat{D}$$.

Suy ra

$$\widehat{A} + \widehat{B} + \widehat{D} + \widehat{C} + \widehat{E} = \widehat{A} + \widehat{ANM} + \widehat{AMN} = 180^\circ.$$

**Ví dụ 2.** Cho tam giác $$ABC$$ vuông tại $$A$$ có đường cao $$AH$$. Các đường phân giác của các góc $$BAH$$ và $$CAH$$ cắt $$BC$$ theo thứ tự tại $$D$$ và $$E$$. Các đường trung trực của $$AE$$ và $$AD$$ cắt nhau tại $$O$$. Chứng minh rằng $$AO$$ là tia phân giác của góc $$BAC$$.

**Lời giải.** Ta sẽ chứng minh $$\triangle ACD$$ và $$\triangle ABE$$ cân.

Vì $$\widehat{ADC}$$ là góc ngoài của tam giác $$ABD$$ nên $$\widehat{ADC} = \widehat{BAD} + \widehat{ABC}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/168-169/figures/mot-so-bai-toan-lien-quan-den-goc-ngoai-cua-tam-giac-fig2.svg" alt="Tam giác ABC vuông tại A, đường cao AH, phân giác AD và AE, giao điểm trung trực O"/>
  <figcaption>Hình vẽ minh họa Ví dụ 2</figcaption>
</figure>

Mà $$\widehat{BAD} = \widehat{HAD}$$, $$\widehat{ABC} = \widehat{HAC}$$ ($$= 90^\circ - \widehat{ACB}$$).

Suy ra $$\widehat{CAD} = \widehat{HAC} + \widehat{HAD} = \widehat{ABC} + \widehat{BAD} = \widehat{ADC}$$.

Do đó tam giác $$ACD$$ cân tại $$C$$.

Suy ra đường trung trực của $$AD$$ chứa tia phân giác của $$\widehat{ACB}$$.

Tương tự, đường trung trực của $$AE$$ chứa tia phân giác của $$\widehat{ABC}$$.

Suy ra $$AO$$ là tia phân giác của góc $$BAC$$.

### 2. Vẽ thêm các góc ngoài của tam giác

**Ví dụ 3.** Cho tam giác $$ABC$$ có $$\widehat{BAC} = 90^\circ + \widehat{ACB}$$. Các đường phân giác trong và ngoài tại đỉnh $$B$$ của tam giác $$ABC$$ cắt $$AC$$ theo thứ tự tại $$D$$ và $$E$$. Chứng minh rằng $$BD = BE$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/168-169/figures/mot-so-bai-toan-lien-quan-den-goc-ngoai-cua-tam-giac-fig3.svg" alt="Tam giác ABC với phân giác trong BD, phân giác ngoài BE và tia AF vuông góc AC"/>
  <figcaption>Hình vẽ minh họa Ví dụ 3</figcaption>
</figure>

Vì $$\widehat{ADB}$$ là góc ngoài của tam giác $$BCD$$ nên $$\widehat{ADB} = \widehat{ACB} + \widehat{DBC}$$.

Kẻ $$Ax \perp AC$$ và gọi $$F$$ là giao điểm của $$Ax$$ và $$BD$$.

Khi đó $$\widehat{AFD}$$ là góc ngoài của tam giác $$ABF$$ nên $$\widehat{AFD} = \widehat{BAF} + \widehat{ABD}$$.

Từ giả thiết $$\widehat{BAC} = 90^\circ + \widehat{ACB}$$. Suy ra $$\widehat{ACB} = \widehat{BAC} - 90^\circ = \widehat{BAF}$$.

Ta lại có $$\widehat{ABD} = \widehat{DBC}$$ nên $$\widehat{ADF} = \widehat{AFD} = 45^\circ$$.

Mặt khác $$BD$$ và $$BE$$ là tia phân giác của hai góc kề bù nên $$BD \perp BE$$. Suy ra $$\widehat{BED} = 45^\circ$$.

Do đó $$\triangle BDE$$ vuông cân tại $$B$$. Suy ra $$BD = BE$$.

*Trong lời giải các ví dụ sau đây ta sẽ sử dụng kết quả: Góc ngoài ở đỉnh của một tam giác cân gấp đôi mỗi góc trong ở đáy.*

**Ví dụ 4.** Cho tam giác $$ABC$$ có đường cao $$AD$$. Biết rằng $$AB + BD = AC + CD$$, chứng minh rằng tam giác $$ABC$$ cân tại $$A$$.

**Lời giải.** Trên tia đối của tia $$BC$$ lấy điểm $$E$$ sao cho $$BE = BA$$. Trên tia đối của tia $$CB$$ lấy điểm $$F$$ sao cho $$CF = CA$$.

<figure class="ttt-figure">
  <img src="/public/ttt/168-169/figures/mot-so-bai-toan-lien-quan-den-goc-ngoai-cua-tam-giac-fig4.svg" alt="Tam giác ABC có đường cao AD và các điểm E, F trên hai tia đối của BC, CB"/>
  <figcaption>Hình vẽ minh họa Ví dụ 4</figcaption>
</figure>

Vì $$\widehat{ABC}$$ là góc ngoài của tam giác $$ABE$$ cân tại $$B$$ nên $$\widehat{ABC} = 2\widehat{AEB}$$.

Tương tự ta có $$\widehat{ACB} = 2\widehat{AFC}$$.

Ta có $$AB + BD = AC + CD$$ nên $$DE = DF$$.

Do đó $$\triangle ADE = \triangle ADF$$ (c.g.c).

Suy ra $$\widehat{AED} = \widehat{AFD} \Rightarrow \widehat{ABC} = \widehat{ACB}$$.

Vậy tam giác $$ABC$$ cân tại $$A$$.

### 3. Áp dụng tính chất góc ngoài của tam giác để giải các bài toán phức tạp hơn

**Ví dụ 5.** Cho tam giác $$ABC$$ có $$\widehat{ABC} = 45^\circ$$, $$\widehat{ACB} = 120^\circ$$. Trên tia đối của tia $$CB$$ lấy điểm $$D$$ sao cho $$CD = 2CB$$. Tính $$\widehat{ADB}$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/168-169/figures/mot-so-bai-toan-lien-quan-den-goc-ngoai-cua-tam-giac-fig5.svg" alt="Tam giác ABC với góc B bằng 45 độ, góc C bằng 120 độ, CD = 2CB và DH vuông góc AC"/>
  <figcaption>Hình vẽ minh họa Ví dụ 5</figcaption>
</figure>

Ta có $$\widehat{ACD} = 180^\circ - \widehat{ACB} = 180^\circ - 120^\circ = 60^\circ$$.

Kẻ $$DH \perp AC$$.

Trong $$\triangle HDC$$ vuông tại $$H$$ có $$\widehat{CDH} = 30^\circ$$ nên $$CD = 2CH$$. Mà $$CD = 2CB$$ nên $$CH = CB$$.

Vì $$\widehat{HCD}$$ là góc ngoài của tam giác cân $$BHC$$ nên $$\widehat{HBC} = \frac{1}{2}\widehat{HCD} = 30^\circ$$.

Do đó tam giác $$HBD$$ cân tại $$H$$. Suy ra $$HD = HB$$.

Ta lại có $$\widehat{ABH} = \widehat{ABC} - \widehat{HBC} = 45^\circ - 30^\circ = 15^\circ$$, $$\widehat{BAC} = 180^\circ - (\widehat{ABC} + \widehat{ACB}) = 180^\circ - 165^\circ = 15^\circ$$.

Suy ra $$\triangle AHB$$ cân tại $$H$$, tức là $$HA = HB$$.

Do đó $$HA = HD$$, suy ra $$\triangle HAD$$ vuông cân tại $$H$$. Từ đó $$\widehat{HDA} = 45^\circ$$.

Suy ra $$\widehat{ADB} = \widehat{ADH} + \widehat{HDC} = 45^\circ + 30^\circ = 75^\circ$$.

### Bài tập

**Bài 1.** Cho tam giác $$ABC$$ vuông tại $$A$$. Đường phân giác trong của góc $$C$$ cắt đường phân giác trong và đường phân giác ngoài tại đỉnh $$B$$ theo thứ tự tại $$D$$ và $$E$$. Chứng minh rằng $$BD = BE$$.

**Bài 2.** Cho tam giác $$ABC$$ có góc $$A$$ tù, đường cao $$AH$$ và đường phân giác trong $$BD$$. Biết $$\widehat{AHD} = 45^\circ$$, tính $$\widehat{ADB}$$.

**Bài 3.** Cho tam giác $$ABC$$ có $$\widehat{BAC} = 50^\circ$$, $$\widehat{ABC} = 20^\circ$$. Trên đường phân giác $$BE$$ của tam giác lấy điểm $$F$$ sao cho $$\widehat{FAB} = 20^\circ$$. Gọi $$N$$ là trung điểm của $$AF$$; $$K$$ là giao điểm của $$EN$$ và $$AB$$. Tính $$\widehat{KCB}$$.

**Bài 4.** Cho tam giác $$ABC$$ có đường phân giác trong $$AD$$. Biết rằng $$AB + BD = AC + CD$$, chứng minh rằng tam giác $$ABC$$ cân tại $$A$$.
