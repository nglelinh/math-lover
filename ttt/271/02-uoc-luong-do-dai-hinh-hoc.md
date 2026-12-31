---
layout: ttt_article
title: "Ước lượng độ dài hình học"
issue: "271"
order: 2
section: "Giải toán thế nào?"
pages: "2–5"
author: "Nguyễn Thị Minh Anh (12T1, Trường THPT chuyên ĐHSP Hà Nội)"
permalink: /ttt/271/02-uoc-luong-do-dai-hinh-hoc/
---

*Ước lượng độ dài bằng kiến thức sơ cấp, kiến thức THCS, là một vấn đề rất thú vị. Bài viết này, thông qua một số ví dụ cụ thể, xin giới thiệu với bạn đọc một vài kĩ năng cơ bản để ước lượng độ dài bằng kiến thức sơ cấp.*

### Bài toán 1

Cho tam giác $$ABC$$ cân tại $$A$$. Các điểm $$M, N$$ thuộc đoạn $$BC$$ sao cho $$\widehat{MAN} = \dfrac{1}{2}\widehat{BAC}$$. Chứng minh rằng $$MN < \dfrac{1}{2}BC$$.

**Lời giải.** Không mất tính tổng quát giả sử $$BM < BN$$ theo hình vẽ sau:

<figure class="ttt-figure">
  <img src="/public/ttt/271/figures/02-uoc-luong-do-dai-fig1.svg" alt="Hình vẽ Bài toán 1: Tam giác cân ABC với các điểm M, N trên BC và điểm P ngoài tam giác" />
  <figcaption>Hình vẽ minh họa Bài toán 1</figcaption>
</figure>

Vì $$\widehat{MAN} = \dfrac{1}{2}\widehat{BAC}$$ nên tồn tại điểm $$P$$ nằm trong góc $$MAN$$ sao cho $$\widehat{PAM} = \widehat{BAM}$$, $$\widehat{PAN} = \widehat{CAN}$$ và $$AP = AB = AC$$.

Dễ thấy $$P$$ nằm ngoài tam giác $$ABC$$ và $$\triangle MAP = \triangle MAB$$, $$\triangle NAP = \triangle NAC$$. Do đó

$$
2MN < MN + PM + PN = MN + BM + CN = BC.
$$

Vậy $$MN < \dfrac{1}{2}BC$$.

### Bài toán 2

Cho tam giác $$ABC$$ có $$\widehat{A} = 2\widehat{B}$$. Chứng minh rằng $$BC < 2AC$$.

**Lời giải.** Trên tia đối của tia $$AB$$ lấy điểm $$K$$ sao cho $$KA = AC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/271/figures/02-uoc-luong-do-dai-fig2.svg" alt="Hình vẽ Bài toán 2: Tam giác ABC có góc A bằng 2 góc B và điểm K trên tia đối tia AB" />
  <figcaption>Hình vẽ minh họa Bài toán 2</figcaption>
</figure>

Dễ thấy $$\widehat{BKC} = \widehat{AKC} = \widehat{ACK} = \dfrac{1}{2}\widehat{BAC} = \widehat{ABC}$$.

Do đó $$BC = CK < AC + AK = 2AC$$.

### Bài toán 3

Cho tam giác $$ABC$$ vuông tại $$A$$ có $$\widehat{B} = 54^\circ$$ và $$\widehat{C} = 36^\circ$$. Điểm $$D$$ thuộc đoạn $$AC$$ sao cho $$\widehat{ABD} = 36^\circ$$. Chứng minh rằng $$BD < AC$$.

**Lời giải.** Gọi $$E$$ là giao điểm của đoạn $$AC$$ và phân giác của góc $$ABD$$, $$F$$ là chân đường vuông góc hạ từ $$E$$ xuống $$BD$$.

<figure class="ttt-figure">
  <img src="/public/ttt/271/figures/02-uoc-luong-do-dai-fig3.svg" alt="Hình vẽ Bài toán 3: Tam giác vuông ABC với các điểm D, E trên AC và chân đường vuông góc F trên BD" />
  <figcaption>Hình vẽ minh họa Bài toán 3</figcaption>
</figure>

Ta có $$\widehat{ABE} = \widehat{EBD} = \widehat{DBC} = 18^\circ$$.

Do đó $$\widehat{EBC} = \widehat{ECB}$$ và $$\triangle EBF = \triangle EBA$$.

Ta có: $$\widehat{EDF} = 54^\circ > \widehat{FED} = 36^\circ \Rightarrow EF > FD$$.

Vậy

$$
BD = BF + FD < BE + FE = EC + AE = AC.
$$

*Tác giả của bài toán trên là nhà giáo Lê Văn Khánh, cựu giáo viên trường THCS Nguyễn Du, quận 1, TP. Hồ Chí Minh.*

### Bài toán 4

Cho tam giác $$ABC$$ có $$AB > AC$$, trung tuyến $$AM$$. Điểm $$N$$ thuộc đoạn $$AM$$. $$BN, CN$$ theo thứ tự cắt $$AC, AB$$ tại $$P, Q$$. Chứng minh rằng $$BP > CQ$$.

**Lời giải 1.** Theo định lí Ceva, chú ý rằng $$M$$ là trung điểm của $$BC$$, ta có

$$
\frac{MB}{MC} \cdot \frac{PC}{PA} \cdot \frac{QA}{QB} = \frac{PC}{PA} \cdot \frac{QA}{QB} = 1.
$$

<figure class="ttt-figure">
  <img src="/public/ttt/271/figures/02-uoc-luong-do-dai-fig4.svg" alt="Hình vẽ Bài toán 4 (Lời giải 1): Tam giác ABC với trung tuyến AM, điểm N và đoạn PQ song song BC" />
  <figcaption>Hình vẽ minh họa Bài toán 4 (Lời giải 1)</figcaption>
</figure>

Do đó $$\dfrac{QA}{QB} = \dfrac{PA}{PC}$$, suy ra $$PQ \parallel BC$$, dẫn đến

$$
\frac{BN}{BP} = \frac{CN}{CQ}. \quad (1)
$$

Xét các tam giác $$AMB, AMC$$, chú ý rằng $$AB > AC$$, ta có $$\widehat{NMB} = \widehat{AMB} > \widehat{AMC} = \widehat{NMC}$$.

Từ đó, xét các tam giác $$NMB, NMC$$ ta có

$$
BN > CN. \quad (2)
$$

Từ $$(1)$$ và $$(2)$$ suy ra $$BP > CQ$$.

**Lời giải 2.** Vì $$AB > AC$$ nên $$\widehat{ABC} < \widehat{ACB}$$ hay $$\widehat{QBC} < \widehat{PCB}$$ nên tồn tại điểm $$R$$ trên tia đối của tia $$QP$$ sao cho $$\widehat{RBC} = \widehat{PCB}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/271/figures/02-uoc-luong-do-dai-fig5.svg" alt="Hình vẽ Bài toán 4 (Lời giải 2): Hình thang cân BCPR" />
  <figcaption>Hình vẽ minh họa Bài toán 4 (Lời giải 2)</figcaption>
</figure>

Mặt khác, $$PR \parallel BC$$ (xem lời giải 1) nên tứ giác $$BCPR$$ là hình thang cân.

Do đó ta có

$$
\widehat{QRC} = \widehat{PRC} = \widehat{RCB} = \widehat{PBC} < \widehat{QBC} = \widehat{RQB} < \widehat{RQC}.
$$

Điều đó có nghĩa là $$BP = CR > CQ$$.

### Bài toán 5

Cho điểm $$M$$ nằm trong góc $$xOy$$ và $$m$$ là số dương cho trước. Hai điểm $$A, B$$ theo thứ tự chạy trên $$Ox, Oy$$ sao cho $$OA - OB = m$$. Tìm vị trí của $$A, B$$ sao cho tổng $$MA + MB$$ là nhỏ nhất.

**Lời giải.** Trên tia $$Ox$$ lấy điểm $$N$$ sao cho $$ON = m$$.

<figure class="ttt-figure">
  <img src="/public/ttt/271/figures/02-uoc-luong-do-dai-fig6.svg" alt="Hình vẽ Bài toán 5: Góc xOy, điểm M và phép dựng điểm P, A_0, B_0" />
  <figcaption>Hình vẽ minh họa Bài toán 5</figcaption>
</figure>

Trên nửa mặt phẳng bờ $$Ox$$ không chứa $$M$$ lấy điểm $$P$$ sao cho $$\widehat{PNx} = \widehat{MOy}$$ và $$NP = OM$$.

Gọi $$A_0$$ là giao điểm của tia $$Ox$$ và đoạn $$PM$$ và $$B_0$$ là điểm thuộc tia $$Oy$$ sao cho $$OB_0 = NA_0$$.

Dễ thấy $$N$$ và $$P$$ cố định, $$\triangle NAP = \triangle OBM$$.

Vậy theo bất đẳng thức tam giác, các điều kiện sau tương đương:

- $$MA + MB$$ nhỏ nhất.
- $$MA + PA$$ nhỏ nhất.
- $$A$$ thuộc đoạn $$MP$$.
- $$A$$ trùng $$A_0$$.
- $$A$$ trùng $$A_0$$ và $$B$$ trùng $$B_0$$.

Dễ thấy $$OA_0 - OB_0 = OA_0 - NA_0 = ON = m$$.

Vậy $$MA + MB$$ nhỏ nhất khi và chỉ khi $$A$$ trùng $$A_0$$ và $$B$$ trùng $$B_0$$.

### Bài toán 6

Cho tam giác $$ABC$$ ($$AB < AC$$), điểm $$P$$ nằm trong tam giác sao cho $$\widehat{PAB} = \widehat{PAC}$$. Các điểm $$E, F$$ theo thứ tự thuộc các đoạn $$PC, PB$$ sao cho $$\widehat{PBE} = \widehat{PCF}$$. Gọi $$X$$ là giao điểm của $$BE$$ và $$AC$$, $$Y$$ là giao điểm của $$CF$$ và $$AB$$. Chứng minh rằng $$BX < CY$$.

**Lời giải.** Ta cần có bổ đề sau: Cho tam giác $$ABC$$ ($$AB < AC$$), điểm $$P$$ nằm trong tam giác sao cho $$\widehat{PAB} = \widehat{PAC}$$. Khi đó $$\widehat{PBA} > \widehat{PCA}$$ và $$\widehat{PBC} > \widehat{PCB}$$.

*Chứng minh.* Trên tia $$AB$$ lấy điểm $$C'$$ sao cho $$AC' = AC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/271/figures/02-uoc-luong-do-dai-fig7.svg" alt="Hình vẽ bổ đề Bài toán 6: Tam giác ABC và điểm C' trên tia AB sao cho AC' = AC" />
  <figcaption>Hình vẽ minh họa bổ đề Bài toán 6</figcaption>
</figure>

Dễ thấy $$B$$ thuộc đoạn $$AC'$$ và $$\triangle AC'P = \triangle ACP$$ nên

$$
\widehat{PBA} > \widehat{PC'B} = \widehat{PC'A} = \widehat{PCA}.
$$

Ta lại có $$\widehat{PBC'} > \widehat{CBC'} > \widehat{BCA} > \widehat{PCA} = \widehat{PC'A}$$, suy ra $$PC' > PB$$, dẫn đến $$PC > PB$$, suy ra $$\widehat{PBC} > \widehat{PCB}$$.

*Trở lại giải bài toán.*

<figure class="ttt-figure">
  <img src="/public/ttt/271/figures/02-uoc-luong-do-dai-fig8.svg" alt="Hình vẽ Bài toán 6 (Trường hợp 1): Đường tròn (O) ngoại tiếp tứ giác BCXY'" />
  <figcaption>Hình vẽ minh họa Bài toán 6 (Trường hợp 1)</figcaption>
</figure>

Theo bổ đề ta có $$\widehat{YBF} = \widehat{PBA} > \widehat{PCA} = \widehat{XCE}$$.

Do đó tồn tại điểm $$Y'$$ thuộc đoạn $$YF$$ sao cho $$\widehat{Y'BF} = \widehat{XCE}$$.

Kết hợp với $$\widehat{PBE} = \widehat{PCF}$$, ta có $$\widehat{Y'BX} = \widehat{XCY'}$$.

Điều đó có nghĩa là tứ giác $$BCXY'$$ nội tiếp một đường tròn, kí hiệu là $$(O)$$.

Vì $$\widehat{Y'BC} + \widehat{XCB} < \widehat{YBC} + \widehat{XCB} = \widehat{ABC} + \widehat{ACB} < 180^\circ$$ và theo bổ đề thì $$\widehat{PBC} > \widehat{PCB}$$, kết hợp với $$\widehat{Y'BF} = \widehat{XCE}$$, ta có

$$
\widehat{Y'BC} = \widehat{Y'BF} + \widehat{PBC} > \widehat{XCE} + \widehat{PCB} = \widehat{XCB}
$$

nên có hai trường hợp xảy ra.

**Trường hợp 1:** $$\widehat{Y'BC} < 90^\circ, \widehat{XCB} < 90^\circ$$.

Xét các tam giác $$Y'OC$$ và $$BOX$$.

Dễ thấy $$\widehat{Y'OC} = 2\widehat{Y'BC} > 2\widehat{XCB} = \widehat{XOB}$$.

Từ đó, chú ý rằng $$OY' = OC = OX = OB$$, ta thu được $$CY' > BX$$, suy ra $$BX < CY$$.

**Trường hợp 2:** $$\widehat{Y'BC} \ge 90^\circ, \widehat{XCB} < 90^\circ$$.

<figure class="ttt-figure">
  <img src="/public/ttt/271/figures/02-uoc-luong-do-dai-fig9.svg" alt="Hình vẽ Bài toán 6 (Trường hợp 2): Góc Y'BC lớn hơn hoặc bằng 90 độ" />
  <figcaption>Hình vẽ minh họa Bài toán 6 (Trường hợp 2)</figcaption>
</figure>

Xét các tam giác $$Y'OC$$ và $$BOX$$.

Dễ thấy

$$
\widehat{Y'OC} = 2\widehat{Y'XC} = 2(180^\circ - \widehat{Y'BC}) > 2\widehat{XCB} = \widehat{XOB}.
$$

Từ đó, chú ý rằng $$OY' = OC = OX = OB$$, ta thu được $$CY' > BX$$, suy ra $$BX < CY$$.

Từ hai trường hợp trên ta luôn có $$BX < CY$$.

*Tác giả của bài toán trên là TS. Nguyễn Minh Hà.*

### Bài toán 7

Cho tam giác $$ABC$$ có $$m_a, l_b, h_c$$ theo thứ tự là độ dài trung tuyến, phân giác, đường cao kẻ từ các đỉnh $$A, B, C$$ của tam giác $$ABC$$. Biết $$m_a = l_b = h_c$$. Chứng minh rằng tam giác $$ABC$$ là tam giác đều.

**Lời giải.** Ta cần có các bổ đề sau:

- **Bổ đề 1.** Với một tam giác $$ABC$$, ta có $$m_a \ge l_a \ge h_a$$.
- **Bổ đề 2.** Với mọi tam giác $$ABC$$, ta có $$m_a \le m_b \Leftrightarrow a \ge b$$ và $$m_a = m_b \Leftrightarrow a = b$$.
- **Bổ đề 3.** Với mọi tam giác $$ABC$$, ta có $$l_a \le l_b \Leftrightarrow a \ge b$$ và $$l_a = l_b \Leftrightarrow a = b$$.
- **Bổ đề 4.** Cho tam giác $$ABC$$, trung tuyến $$AM$$. Khi đó $$AB \le AC \Leftrightarrow \widehat{MAB} \ge \widehat{MAC}$$ và $$AB = AC \Leftrightarrow \widehat{MAB} = \widehat{MAC}$$.

Phép chứng minh các bổ đề trên rất đơn giản, không trình bày ở đây. Bổ đề 2 là trường hợp đặc biệt của bài toán 4.

*Trở lại giải bài toán.*

<figure class="ttt-figure">
  <img src="/public/ttt/271/figures/02-uoc-luong-do-dai-fig10.svg" alt="Hình vẽ Bài toán 7: Tam giác ABC với trung tuyến AM và các hình chiếu vuông góc H, K trên AB" />
  <figcaption>Hình vẽ minh họa Bài toán 7</figcaption>
</figure>

Theo bổ đề 1, $$l_b \le m_b$$, $$h_c \le m_c$$.

Kết hợp với giả thiết $$m_a = l_b = h_c$$, suy ra $$m_a \le m_b \le m_c$$. Từ đó, theo bổ đề 2, suy ra $$a \ge b \ge c$$.

Do đó $$\widehat{A} \ge \widehat{B} \ge \widehat{C}$$, kéo theo $$\widehat{A} \ge 60^\circ$$. $$(1)$$

Gọi $$M$$ là trung điểm của $$BC$$; $$H, K$$ theo thứ tự là hình chiếu vuông góc của $$C, M$$ trên $$AB$$.

Dễ thấy $$MK = \dfrac{1}{2}CH = \dfrac{1}{2}h_c = \dfrac{1}{2}m_a = \dfrac{1}{2}AM$$, suy ra $$\widehat{MAB} = \widehat{MAK} = 30^\circ$$.

Từ đó, chú ý rằng $$AB = c \le b = AC$$, theo bổ đề 4, suy ra $$\widehat{MAB} \ge \widehat{MAC}$$ tức $$\widehat{MAC} \le 30^\circ$$.

Do đó $$\widehat{BAC} = \widehat{MAB} + \widehat{MAC} \le 60^\circ$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$\widehat{A} = \widehat{B} = \widehat{C} = 60^\circ$$.

Vậy tam giác $$ABC$$ đều.

## Bài toán tự rèn luyện

*Sau đây là một số bài toán để các bạn tự rèn luyện.*

**Bài 1.** Cho tam giác $$ABC$$ ($$AB > AC$$), $$M$$ là trung điểm của $$BC$$. Điểm $$N$$ thuộc đoạn $$AM$$. Chứng minh rằng $$\widehat{NBC} < \widehat{NCB}$$, $$\widehat{NBA} < \widehat{NCA}$$.

**Bài 2.** Cho tam giác nhọn $$ABC$$, trực tâm $$H$$. Chứng minh rằng:

$$
HA + HB + HC < \frac{2}{3}(BC + CA + AB).
$$

**Bài 3.** Cho tam giác đều $$ABC$$, tâm $$O$$. Tìm các điểm $$X, Y, Z$$ lần lượt thuộc các đoạn $$BC, CA, AB$$ sao cho tổng $$OX + XY + YZ + ZO$$ nhỏ nhất.

**Bài 4.** Cho hình chữ nhật $$ABCD$$ có $$AB = 3, AD = 4$$. $$M$$ là một điểm bất kì trong hình chữ nhật đó. Chứng minh rằng

$$
8 < MA + MB + MC + MD < 14.
$$

**Bài 5.** Cho tam giác $$ABC$$. Trên tia đối của các tia $$AC, BA, CB$$ lần lượt lấy các điểm $$A_1, B_1, C_1$$ sao cho $$AA_1 = BB_1 = CC_1$$. Giả sử tam giác $$A_1B_1C_1$$ đều. Chứng minh rằng tam giác $$ABC$$ đều.

*Tác giả bài viết xin cảm ơn TS. Nguyễn Minh Hà đã tận tình hướng dẫn tác giả hoàn thành bài báo này.*
