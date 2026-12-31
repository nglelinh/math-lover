---
layout: ttt_article
title: "Một số bài toán trong kì thi IGO 2025"
issue: "278-279"
section: "Nhìn ra thế giới"
author: "Nguyễn Duy Khương (CLB Toán Lim, Hà Nội)"
pages: "57–62"
order: 57
permalink: /ttt/278-279/57-mot-so-bai-toan-trong-ki-thi-igo-2025/
---

Olympic Hình học Iran (Iranian Geometry Olympiad – IGO) là một kì thi Toán học do Iran tổ chức từ năm 2014 (Việt Nam đã tham gia từ năm 2017), nhằm phổ biến tư duy hình học và tìm kiếm những tài năng xuất sắc trong lĩnh vực này. Qua nhiều năm, IGO đã mở rộng quy mô, vượt ra ngoài biên giới Iran và trở thành một cuộc thi quốc tế, thu hút đông đảo thí sinh đam mê Hình học từ hơn 57 quốc gia trên thế giới. Đây là sân chơi dành cho những học sinh yêu thích Hình học, mang đến cơ hội giao lưu và tranh tài trong một kì thi có tầm cỡ Olympic. Kì thi này thường được chia thành 3 bảng: Elementary, Intermediate, Advanced. Kết quả các thí sinh gửi đi Iran của Việt Nam năm nay đặc biệt tốt với: 8 giải Vàng (2 giải vàng khối Elementary, 3 giải vàng khối Intermediate và 3 vàng khối Advanced) cùng với 2 giải Bạc (khối Advanced). Bài viết này chúng tôi xin giới thiệu đến bạn đọc một số bài toán trong kì thi IGO 2025.

## Bài 1. (P2 – Elementary)

Cho tam giác đều $$ABC$$. Các điểm $$O_1, O_2$$ lần lượt nằm trên các cạnh $$AB, AC$$. Biết rằng đường tròn $$(O_1)$$ đi qua $$B$$ và đường tròn $$(O_2)$$ đi qua $$C$$, tiếp xúc ngoài với nhau tại một điểm $$P$$ nằm bên trong tam giác $$ABC$$. Hãy tìm số đo góc $$BPC$$.

**Lời giải.** Đặt $$\widehat{O_1PB} = \widehat{O_1BP} = \alpha$$, $$\widehat{O_2PC} = \widehat{O_2CP} = \beta$$.

Khi đó $$\widehat{BPC} = 180^\circ - \alpha - \beta$$.

Mặt khác xét tam giác $$PBC$$ ta lại có

$$
\widehat{BPC} = 180^\circ - \widehat{PBC} - \widehat{PCB} = 180^\circ - (60^\circ - \alpha) - (60^\circ - \beta) = 60^\circ + \alpha + \beta.
$$

Do đó $$180^\circ - \alpha - \beta = 60^\circ + \alpha + \beta$$, suy ra $$\alpha + \beta = 60^\circ$$.

Từ đó suy ra $$\widehat{BPC} = 180^\circ - \alpha - \beta = 180^\circ - 60^\circ = 120^\circ$$.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/57-mot-so-bai-toan-trong-ki-thi-igo-2025-fig1.svg" alt="Hình minh họa Bài 1 IGO 2025">
  <figcaption>Hình minh họa Bài 1 (P2 – Elementary).</figcaption>
</figure>

## Bài 2. (P3 – Elementary)

Arash được cho một tờ giấy hình tam giác vuông cân. Một lần gấp tờ giấy được gọi là tốt nếu đa giác thu được sau lần gấp đó có tất cả các góc đều nhỏ hơn $$180^\circ$$. Arash thực hiện một lần gấp tốt. Babak lấy tờ giấy và thực hiện hai lần gấp tốt, nên tờ giấy sau cùng bị gấp đúng ba lần. Arash muốn đa giác cuối cùng có số cạnh lớn nhất có thể trong khi Babak muốn ngược lại (số cạnh nhỏ nhất có thể). Giả sử cả hai đều làm tốt nhất có thể, hỏi đa giác cuối cùng có bao nhiêu cạnh?

**Lời giải.** Giả sử tờ giấy ban đầu là tam giác vuông cân $$ABC$$. Gọi $$M, N, K$$ lần lượt là trung điểm của các cạnh $$BC, CA, AB$$.

Vẽ đường thẳng được tạo ra sau khi Arash gấp tờ giấy. Ta xét hai trường hợp sau:

*Trường hợp 1.* Đường thẳng cắt cạnh $$BC$$ và một trong hai cạnh còn lại. Không mất tính tổng quát, giả sử đường thẳng này cắt $$BC$$ và cạnh $$AC$$ lần lượt tại các điểm $$L, L'$$.

Ta sẽ chứng minh $$LL'$$ không cắt đường trung trực của đoạn $$BC$$.

Giả sử ngược lại, điểm $$L$$ nằm trên đoạn $$BM$$.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/57-mot-so-bai-toan-trong-ki-thi-igo-2025-fig2.svg" alt="Hình minh họa Bài 2 Trường hợp 1">
  <figcaption>Minh họa Trường hợp 1 của Bài 2.</figcaption>
</figure>

Nếu $$\widehat{CL'L} > 90^\circ$$ (tức là $$L'$$ thuộc đoạn $$CN$$) thì $$\widehat{CL'L} > \widehat{LL'A}$$, điều này dẫn tới mâu thuẫn vì phép gấp sẽ không còn là một phép gấp tốt.

Do đó $$L'$$ phải nằm trên đoạn $$AN$$. Tuy nhiên $$L$$ nằm trên đoạn $$BM$$ thì phép gấp như vậy sẽ không tốt, mâu thuẫn với giả thiết. Vậy $$LL'$$ không cắt đường trung trực $$AM$$ của đoạn $$BC$$.

Sau phép gấp của Arash, Babak tiếp tục gấp tờ giấy theo đường $$AM$$, khi đó thu được một tam giác vuông cân khác. Sau đó gấp tam giác này theo đường trung trực của cạnh huyền. Trong trường hợp này, số cạnh thu được là $$3$$.

*Trường hợp 2.* Đường thẳng cắt các cạnh $$AB$$ và $$AC$$ lần lượt tại $$P$$ và $$P'$$.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/57-mot-so-bai-toan-trong-ki-thi-igo-2025-fig3.svg" alt="Hình minh họa Bài 2 Trường hợp 2">
  <figcaption>Minh họa Trường hợp 2 của Bài 2.</figcaption>
</figure>

Để ý rằng $$P$$ và $$P'$$ không thể đồng thời nằm trên các đoạn $$BK$$ và $$CN$$, vì khi đó đoạn $$PP'$$ sẽ không tạo ra một phép gấp tốt.

Không mất tính tổng quát, giả sử $$P'$$ nằm trên đoạn $$AN$$. Trong trường hợp này, Babak gấp tờ giấy theo đường trung trực của đoạn $$BC$$. Sau đó tiếp tục gấp theo đường $$MN$$ thì thu được một tam giác vuông cân để có được số cạnh là $$3$$.

## Bài 3. (P4 – Elementary)

Cho một tứ giác lồi sao cho độ dài mọi đường chéo của tứ giác đó đều lớn hơn độ dài mỗi cạnh của tứ giác đó. Chứng minh rằng độ dài mỗi đường chéo của tứ giác đó nhỏ hơn $$\sqrt{3}$$ lần độ dài của một trong các cạnh của tứ giác đó.

**Lời giải.** Không mất tính tổng quát giả sử $$AC$$ là đường chéo có độ dài lớn nhất.

Vẽ hai đường tròn có tâm lần lượt là $$A$$ và $$C$$, bán kính $$\dfrac{AC}{\sqrt{3}}$$. Gọi $$B', D'$$ là các giao điểm của hai đường tròn này thì dễ thấy các tam giác $$AB'D'$$ và $$CB'D'$$ là các tam giác đều.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/57-mot-so-bai-toan-trong-ki-thi-igo-2025-fig4.svg" alt="Hình minh họa Bài 3 IGO 2025">
  <figcaption>Hình minh họa Bài 3 (P4 – Elementary).</figcaption>
</figure>

Giả sử phản chứng $$AC$$ không nhỏ hơn $$\sqrt{3}$$ lần độ dài của một trong các cạnh của tứ giác đó. Khi đó do $$\sqrt{3}AB < AC$$ và $$\sqrt{3}BC < AC$$ nên điểm $$B$$ nằm trong miền giữa của hai đường tròn trên.

Tương tự điểm $$D$$ cũng nằm trong miền giữa của hai đường tròn trên. Khi đó $$\widehat{BAD} < \widehat{B'AD'} = 60^\circ$$, $$\widehat{BCD} < \widehat{B'CD'} = 60^\circ$$.

Do đó $$\widehat{ABD} + \widehat{CBD} + \widehat{ADB} + \widehat{CDB} > 240^\circ$$ nên trong bốn góc này phải có ít nhất một góc lớn hơn $$60^\circ$$. Không mất tính tổng quát, giả sử $$\widehat{ABD} > 60^\circ$$ thì $$\widehat{ABD} > 60^\circ > \widehat{BAD}$$, suy ra $$AD > BD$$, mâu thuẫn với giả thiết bài toán.

Vậy điều giả sử là sai nên ta có được điều phải chứng minh.

## Bài 4. (P5 – Elementary)

Cho tam giác $$ABC$$ có $$\widehat{CAB} = 15^\circ,\ \widehat{CBA} = 30^\circ$$. Các điểm $$X$$ và $$Y$$ nằm trong góc $$BCA$$ sao cho $$\widehat{BCX} = \widehat{ACY} = 45^\circ$$ và $$CX = CA,\ CY = CB$$. Đường thẳng $$XY$$ cắt $$AB$$ tại điểm $$Z$$. Chứng minh rằng $$AZ = BC$$.

**Lời giải.** Trên tia đối của tia $$CB$$, lấy điểm $$D$$ sao cho $$CD = CB$$. Kẻ $$DH$$ vuông góc với $$AB$$ tại $$H$$.

Tam giác $$BHD$$ nửa đều nên ta có $$CD = CB = CH = DH$$.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/57-mot-so-bai-toan-trong-ki-thi-igo-2025-fig5.svg" alt="Hình phụ Bài 4 IGO 2025">
  <figcaption>Hình phụ dựng điểm \(D\) và \(H\) trong Bài 4.</figcaption>
</figure>

Lại có $$\widehat{HCA} = \widehat{CHB} - \widehat{HAC} = 30^\circ - 15^\circ = 15^\circ$$, suy ra $$AH = CH = DH$$, kéo theo $$\widehat{DAC} = \widehat{DAH} - \widehat{CAH} = 45^\circ - 15^\circ = 30^\circ$$.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/57-mot-so-bai-toan-trong-ki-thi-igo-2025-fig6.svg" alt="Hình đầy đủ Bài 4 IGO 2025">
  <figcaption>Hình minh họa đầy đủ Bài 4 (P5 – Elementary).</figcaption>
</figure>

Ta có $$\widehat{ACD} = \widehat{CAB} + \widehat{CBA} = 45^\circ = \widehat{XCY}$$. Kết hợp với $$CX = CA,\ CY = CB = CD$$, ta được $$\triangle XCY = \triangle ACD$$ (c.g.c) nên $$\widehat{CXY} = \widehat{CAD} = 30^\circ$$.

Ta lại có $$\triangle CBX = \triangle CYX$$ (c.g.c) nên $$BX = XY$$ và $$\widehat{BXY} = 60^\circ$$, suy ra tam giác $$BXY$$ là tam giác đều, dẫn đến $$BY = XY$$. Tương tự ta có được $$AY = XY$$.

Lại có $$\widehat{CYA} = \widehat{CYX} = \widehat{CDA} = 105^\circ$$ nên $$\widehat{XYA} = 150^\circ$$.

Kết hợp với $$\widehat{BYX} = 60^\circ$$ ta được $$\widehat{BYA} = 150^\circ$$, suy ra $$\triangle BYA = \triangle XYA$$ (c.g.c) nên $$AB = AX$$.

Cuối cùng ta có

$$
\widehat{ZXA} = \widehat{CXA} - \widehat{CXZ} = 45^\circ - 30^\circ = 15^\circ = \widehat{CAB},
$$

$$
\widehat{XZA} = \widehat{ZXC} + 90^\circ + 15^\circ = 135^\circ = \widehat{ACB}.
$$

Từ đó suy ra $$\triangle XZA = \triangle ACB$$ (g.c.g) nên $$AZ = BC$$.

## Bài 5. (P1 – Intermediate)

Cho hình thang $$PYXQ$$ vuông tại $$P$$ và $$Q$$, $$S$$ là giao điểm hai đường chéo. Điểm $$A$$ và $$B$$ nằm trên đường thẳng $$PQ$$ sao cho $$\widehat{AYQ} = \widehat{PXB} = 90^\circ$$. Chứng minh rằng các tam giác $$AYS$$ và $$BXS$$ đồng dạng.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/57-mot-so-bai-toan-trong-ki-thi-igo-2025-fig7.svg" alt="Hình minh họa Bài 5 IGO 2025">
  <figcaption>Hình minh họa Bài 5 (P1 – Intermediate).</figcaption>
</figure>

**Lời giải.** Các tam giác $$AYQ$$ và $$YPQ$$ đồng dạng nên ta có $$\dfrac{AY}{QY} = \dfrac{YP}{QP}$$.

Các tam giác $$BXP$$ và $$XQP$$ đồng dạng nên ta có $$\dfrac{PX}{BX} = \dfrac{PQ}{XQ}$$.

Từ đó suy ra

$$
\frac{AY}{BX} = \frac{AY}{QY} \cdot \frac{PX}{BX} \cdot \frac{QY}{PX} = \frac{YP}{QP} \cdot \frac{PQ}{XQ} \cdot \frac{QY}{PX} = \frac{YP}{XQ} \cdot \frac{QY}{PX}.
$$

Các tam giác $$YSP$$ và $$QSX$$ đồng dạng nên ta có $$\dfrac{YP}{XQ} = \dfrac{SY}{SQ} = \dfrac{SP}{SX}$$.

Do đó

$$
\frac{AY}{BX} = \frac{SY}{SQ} \cdot \frac{QY}{PX} = \frac{SY}{PX} \cdot \frac{QY}{SQ} = \frac{SY}{PX}\left(1 + \frac{SY}{SQ}\right) = \frac{SY}{PX}\left(1 + \frac{SP}{SX}\right) = \frac{SY}{PX} \cdot \frac{PX}{SX} = \frac{SY}{SX}.
$$

Từ đây suy ra các tam giác $$AYS$$ và $$BXS$$ đồng dạng.

## Bài 6. (P2 – Intermediate)

Cho hình vuông $$ABCD$$ có $$E$$ là trung điểm của cạnh $$BC$$. Lấy điểm $$F$$ trên cạnh $$AB$$ sao cho $$EF$$ vuông góc với $$ED$$. Lấy điểm $$G$$ nằm trong hình vuông sao cho $$FG = FE$$ và $$FG$$ vuông góc với $$FE$$. Gọi $$X$$ là giao điểm của $$AC$$ và $$DE$$. Chứng minh rằng các điểm $$B, E, X, G$$ cùng nằm trên một đường tròn.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/57-mot-so-bai-toan-trong-ki-thi-igo-2025-fig8.svg" alt="Hình minh họa Bài 6 IGO 2025">
  <figcaption>Hình minh họa Bài 6 (P2 – Intermediate).</figcaption>
</figure>

**Lời giải.** Ta cần chứng minh $$\widehat{BEG} = \widehat{BXG}$$.

Ta có $$\widehat{BEG} = \widehat{BEF} + \widehat{FEG} = \widehat{BEF} + 45^\circ$$.

$$\triangle CBX = \triangle CDX$$ (c.g.c) nên $$\widehat{CBX} = \widehat{CDX} = \widehat{BEF}$$.

Vì thế, điều phải chứng minh tương đương với $$\widehat{BXG} = \widehat{CBX} + 45^\circ = \widehat{BXA}$$ hay tương đương với ba điểm $$A, G, C$$ thẳng hàng.

Các tam giác $$BEF$$ và $$CDE$$ đồng dạng nên $$\dfrac{BF}{CE} = \dfrac{BE}{CD} = \dfrac{1}{2}$$, suy ra $$BF = \dfrac{CE}{2} = \dfrac{BC}{4} = \dfrac{AB}{4}$$, kéo theo $$AF = \dfrac{3AB}{4}$$.

Lấy điểm $$T$$ trên tia đối của tia $$BC$$ sao cho $$BT = BF$$. Khi đó

$$
TE = TB + BE = \frac{AB}{4} + \frac{AB}{2} = \frac{3AB}{4} = AF.
$$

Kết hợp với $$FG = FE$$ và $$\widehat{AFG} = \widehat{TEF}$$ (cùng phụ với góc $$BFE$$) ta được $$\triangle AFG = \triangle TEF$$ (c.g.c), suy ra $$\widehat{FAG} = \widehat{ETF} = 45^\circ$$, dẫn đến ba điểm $$A, G, C$$ thẳng hàng. Hoàn tất chứng minh.

## Bài 7. (P3 – Intermediate)

Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$, có $$T$$ là điểm chính giữa của cung $$BC$$ không chứa $$A$$. Gọi $$H$$ là hình chiếu vuông góc của $$A$$ trên tiếp tuyến tại $$T$$ của đường tròn $$(O)$$. Đường thẳng $$BT$$ cắt phân giác ngoài của góc $$BAC$$ tại $$P$$. Gọi $$M$$ là trung điểm đoạn thẳng $$AP$$. Chứng minh rằng $$\widehat{AHM} = \widehat{ACP}$$.

**Lời giải.** Gọi $$A'$$ và $$C'$$ lần lượt là các điểm đối xứng của $$A$$ và $$C$$ qua tiếp tuyến tại $$T$$ của đường tròn $$(O)$$.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/57-mot-so-bai-toan-trong-ki-thi-igo-2025-fig9.svg" alt="Hình minh họa Bài 7 IGO 2025">
  <figcaption>Hình minh họa Bài 7 (P3 – Intermediate).</figcaption>
</figure>

Để ý tứ giác $$ACC'A'$$ là hình thang cân nên cũng là tứ giác nội tiếp.

Tam giác $$TC'C$$ cân tại $$T$$ có

$$
\widehat{CTC'} = 180^\circ - 2\widehat{TCC'} = 180^\circ - 2\left(90^\circ - \frac{\widehat{BAC}}{2}\right) = \widehat{BAC},
$$

suy ra $$C'$$ nằm trên đường thẳng $$BT$$.

Do $$AP$$ là phân giác ngoài của góc $$BAC$$ nên

$$
\widehat{PAC} = 90^\circ + \frac{\widehat{BAC}}{2} = 90^\circ + \frac{\widehat{CTC'}}{2} = 180^\circ - \left(90^\circ - \frac{\widehat{CTC'}}{2}\right) = 180^\circ - \widehat{CC'T},
$$

suy ra tứ giác $$PACC'$$ nội tiếp.

Vậy các điểm $$P, A, C, C', A'$$ cùng nằm trên một đường tròn nên $$\widehat{AHM} = \widehat{AA'P} = \widehat{ACP}$$.

## Bài 8. (P4 – Intermediate)

Cho lục giác lồi $$ABCYXD$$ sao cho $$\widehat{ACY} = \widehat{BDX} = 90^\circ$$, $$\widehat{BAC} = 2\widehat{CAY}$$, $$\widehat{ABD} = 2\widehat{DBX}$$, $$XY = DX + CY$$. Chứng minh rằng

$$
\sqrt{(CD - DX)(CD - CY)} \le \frac{AC + BD - AB}{2}.
$$

**Lời giải.** Theo bất đẳng thức AM-GM ta có

$$
\sqrt{(CD - DX)(CD - CY)} \le \frac{2CD - DX - CY}{2}.
$$

Ta chứng minh $$2CD - DX - CY \le AC + BD - AB$$ hay $$AB + 2CD \le AC + BD + DX + CY$$.

Đặt $$\widehat{BAC} = \alpha,\ \widehat{ABD} = \beta$$, ta có

$$
DX = BD\tan\widehat{DBX} = BD\tan\frac{\widehat{ABD}}{2} = BD\tan\frac{\beta}{2},
$$

$$
CY = AC\tan\widehat{CAY} = AC\tan\frac{\widehat{BAC}}{2} = AC\tan\frac{\alpha}{2}.
$$

Do đó ta cần chứng minh

$$
AB + 2CD \le AC + BD + BD\tan\frac{\beta}{2} + AC\tan\frac{\alpha}{2}.
$$

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/57-mot-so-bai-toan-trong-ki-thi-igo-2025-fig10.svg" alt="Hình minh họa lục giác ABCYXD Bài 8">
  <figcaption>Lục giác \(ABCYXD\) trong Bài 8.</figcaption>
</figure>

Gọi $$O$$ là giao điểm của $$AC$$ và $$BD$$, ta có

$$
AB + CD \le (OA + OB) + (OC + OD) = AC + BD. \quad (1)
$$

Gọi $$T$$ là giao điểm các đường phân giác trong của các góc $$BAC$$ và $$ABD$$.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/57-mot-so-bai-toan-trong-ki-thi-igo-2025-fig11.svg" alt="Hình minh họa điểm O và T trong Bài 8">
  <figcaption>Giao điểm \(O\) và \(T\) trong tứ giác \(ABCD\).</figcaption>
</figure>

Xét tam giác $$ACT$$, ta có $$\dfrac{CT}{\sin\widehat{CAT}} = \dfrac{AC}{\sin\widehat{ATC}}$$, suy ra

$$
CT = \frac{AC\sin\dfrac{\alpha}{2}}{\sin\widehat{ATC}}.
$$

Ta sẽ chứng minh $$\widehat{ATC} \ge 90^\circ - \dfrac{\alpha}{2}$$.

Xét tam giác $$ATC$$ có

$$
\widehat{ATC} = 180^\circ - \widehat{CAT} - \widehat{ACT} = 180^\circ - \frac{\alpha}{2} - \widehat{ACT}.
$$

Khi đó $$\widehat{ATC} \ge 90^\circ - \dfrac{\alpha}{2}$$ tương đương với $$\widehat{ACT} \le 90^\circ$$.

Vì $$AT$$ là phân giác trong của góc $$BAC$$ nên $$T$$ và $$B$$ cùng phía so với $$AC$$. Tương tự $$T$$ và $$A$$ cùng phía so với $$BD$$ và dễ thấy $$T$$ cùng phía với $$D, C$$ so với $$AB$$. Do đó $$T$$ nằm trong tam giác $$AOB$$, suy ra $$\widehat{ACT} \le 90^\circ$$.

Vậy $$\widehat{ATC} \ge 90^\circ - \dfrac{\alpha}{2}$$. Khi đó

$$
CT = \frac{AC\sin\dfrac{\alpha}{2}}{\sin\widehat{ATC}} \le \frac{AC\sin\dfrac{\alpha}{2}}{\sin\left(90^\circ - \dfrac{\alpha}{2}\right)} = \frac{AC\sin\dfrac{\alpha}{2}}{\cos\dfrac{\alpha}{2}} = AC\tan\frac{\alpha}{2}.
$$

Tương tự ta cũng có được $$DT \le BD\tan\dfrac{\beta}{2}$$.

Từ đó ta có

$$
CD \le CT + DT \le AC\tan\frac{\alpha}{2} + BD\tan\frac{\beta}{2}. \quad (2)
$$

Cộng theo vế (1) và (2) ta thu được

$$
AB + 2CD \le AC + BD + BD\tan\frac{\beta}{2} + AC\tan\frac{\alpha}{2}.
$$

Hoàn tất chứng minh.

**Nhận xét.** Có thể thấy rằng trong lời giải trên giả thiết $$XY = DX + CY$$ là không cần thiết.

Do khuôn khổ bài viết, chúng tôi xin phép giới thiệu một số bài toán cũng rất hay khác trong đề IGO 2025 dưới đây cho các bạn luyện tập.

## Bài 9. (P5 – Intermediate)

Cho tam giác $$ABC$$ có $$AB < AC$$. Đường tròn $$\omega$$ thay đổi đi qua $$B, C$$ và cắt lại $$AC, AB$$ theo thứ tự tại $$E, F$$. Trung trực các đoạn $$BF, CE$$ theo thứ tự cắt cạnh $$BC$$ tại $$M, N$$. Trung trực đoạn $$MN$$ cắt $$EF$$ tại $$P$$. Chứng minh rằng điểm $$P$$ di chuyển trên đường thẳng cố định khi $$\omega$$ thay đổi.

## Bài 10. (P1 – Advanced)

Cho tam giác $$ABC$$ cân tại $$A$$. Lấy các điểm $$X, Y$$ trên cạnh $$BC$$ (theo thứ tự $$B, X, Y, C$$). Gọi $$\omega_1$$ là đường tròn ngoại tiếp tam giác $$ABY$$. Gọi $$\omega_2$$ là đường tròn qua $$X$$ và tiếp xúc với $$AC$$ tại $$C$$. Đường tròn $$\omega_1$$ và $$\omega_2$$ cắt nhau tại $$M, N$$. Chứng minh rằng $$\widehat{AMX} = \widehat{BNX}$$.

## Bài 11. (P2 – Advanced)

Cho tứ giác $$ABCD$$ nội tiếp đường tròn $$(O)$$. Hai điểm $$X, Y$$ phân biệt lần lượt nằm trên tia $$DB, CA$$ sao cho $$DX = DA,\ CY = CB$$. Đường thẳng $$AX, BY$$ theo thứ tự cắt $$CD$$ tại $$P, Q$$. Giả sử đường tròn $$(APC)$$ cắt đường tròn $$(BQD)$$ tại hai điểm phân biệt $$M, N$$. Chứng minh rằng $$MN$$ và trung trực cạnh $$AB$$ cắt nhau tại một điểm nằm trên đường tròn $$(O)$$.
