---
layout: ttt_article
title: "Một số bài toán đẹp trong kì thi Olympic Hình học Iran năm 2024"
issue: "268"
section: "Nhìn ra thế giới"
author: "Nguyễn Duy Khương, Trần Quốc Dũng (CLB Toán Lim, Hà Nội)"
pages: "2-4"
permalink: /ttt/268/02-mot-so-bai-toan-dep-trong-ki-thi-olympic-hinh-hoc-iran-nam-2024/
---

Olympic Hình học Iran (Iranian Geometry Olympiad – IGO) là một kì thi Toán học do Iran tổ chức từ năm 2014 (Việt Nam đã tham gia từ năm 2017), nhằm phổ biến tư duy hình học và tìm kiếm những tài năng xuất sắc trong lĩnh vực này. Qua nhiều năm, IGO đã mở rộng quy mô, vượt ra ngoài biên giới Iran và trở thành một cuộc thi quốc tế, thu hút đông đảo thí sinh từ hơn 57 quốc gia trên thế giới. Đây là sân chơi dành cho học sinh yêu thích Hình học, mang đến cơ hội giao lưu và tranh tài trong một kì thi có tầm cỡ Olympic. Kì thi này thường được chia thành bốn bảng: Elementary, Intermediate, Advanced và Free. Tuy nhiên, trong kì thi năm 2024, bảng Free không được tổ chức tại Việt Nam. Kết quả các thí sinh gửi đi Iran của Việt Nam năm nay vẫn rất tốt với: 3 giải Vàng (Khối Intermediate và Advanced) và 4 giải Đồng (Khối Elementary). Trong bài viết này chúng tôi xin giới thiệu một số bài toán trong kì thi IGO 2024 tới bạn đọc.

## Một số bài toán cấp độ Elementary (Cho học sinh lớp 7–8 hoặc nhỏ hơn)

Đề năm nay của khối Elementary khá khó khi mà các dạng toán quen thuộc không xuất hiện lại nhiều như mọi năm. Những kiến thức mà học sinh lớp 7, lớp 8 ở Việt Nam chưa được học cũng đã xuất hiện như tứ giác nội tiếp, góc với đường tròn,…

### Bài 1 (P2–Elementary)

Cho $$ABCD$$ là một hình vuông có độ dài cạnh bằng $$20\text{ cm}$$. Một tia sáng xuất phát từ đỉnh $$A$$, lần lượt gặp các cạnh $$BC, CD, DA$$ rồi đi tới trung điểm $$M$$ của $$AB$$. Biết rằng, cứ mỗi khi gặp một cạnh, tia sáng phản xạ lại theo quy tắc góc tới bằng góc phản xạ, được mô tả trong hình dưới. Hãy tính tổng độ dài quãng đường mà tia sáng đã đi qua tính tới thời điểm nó gặp điểm $$M$$.

<figure class="ttt-figure">
  <img src="/public/ttt/268/figures/02-igo-2024-fig1.svg" alt="Hình vuông ABCD với trung điểm M của AB và tia sáng từ A phản xạ trên cạnh BC">
  <figcaption>Tia sáng xuất phát từ đỉnh \(A\) phản xạ lần lượt qua các cạnh \(BC, CD, DA\) rồi tới trung điểm \(M\) của \(AB\).</figcaption>
</figure>

**Lời giải.** Gắn hệ trục tọa độ $$Oxy$$ với $$O$$ trùng đỉnh $$A$$, $$AB$$ trùng với $$Ox$$ và $$AD$$ trùng với $$Oy$$, tức $$A(0; 0), B(20; 0), C(20; 20), D(0; 20)$$.

Khi chùm tia chiếu vào một cạnh của hình vuông này, ta có thể nghĩ tới việc lấy đối xứng hình vuông qua cạnh đó bằng cách cho phép chùm tia tiếp tục đi theo đường thẳng qua hình vuông được phản chiếu. Lặp lại quá trình phản chiếu này ba lần, chùm tia đạt đến điểm $$M(50; 40)$$ sau khi lấy đối xứng các hình vuông như hình vẽ.

<figure class="ttt-figure">
  <img src="/public/ttt/268/figures/02-igo-2024-fig2.svg" alt="Trải hình các hình vuông đối xứng trên hệ trục tọa độ Oxy nối thẳng từ A(0;0) tới M(50;40)">
  <figcaption>Phương pháp trải hình qua các phép đối xứng đưa đường đi tia sáng thành đoạn thẳng \(AM\) với \(M(50; 40)\).</figcaption>
</figure>

Vì đường đi của chùm tia là một đường thẳng từ điểm khởi đầu đến $$M$$ nên ta có thể tính tổng khoảng cách mà tia đi chính bằng khoảng cách giữa các điểm $$(0; 0)$$ và $$(50; 40)$$ và con số đó bằng:

$$
\sqrt{(50 - 0)^2 + (40 - 0)^2} = 10\sqrt{41}.
$$

*Nhận xét.* Lời giải trên là của bạn Nguyễn Gia Tuấn, 6G, THCS Newton, Hà Nội, đây là một trong bốn thí sinh đạt giải Đồng của Việt Nam. Lời giải khác với đáp án của ban tổ chức, ý tưởng trải hình rất mới lạ và thú vị.

### Bài 2 (P3–Elementary)

Cho điểm $$T$$ nằm bên trong một tứ giác lồi $$ABCD$$ có $$BC > AD$$, $$DT = BC$$. Điểm $$S$$ nằm trên đoạn thẳng $$AT$$ sao cho $$\widehat{TSD} = 90^\circ$$. Chứng minh rằng nếu $$\widehat{DTA} + \widehat{TAB} + \widehat{ABC} = 180^\circ$$ thì $$AB + ST \ge CD + AS$$.

**Lời giải.** Gọi $$K$$ là điểm sao cho tứ giác $$ABCK$$ là một hình bình hành.

<figure class="ttt-figure">
  <img src="/public/ttt/268/figures/02-igo-2024-fig3.svg" alt="Tứ giác lồi ABCD, hình bình hành ABCK, điểm T bên trong và các hình chiếu S, S' trên AT">
  <figcaption>Dựng hình bình hành \(ABCK\) và hình chiếu \(S'\) của \(K\) trên \(AT\) cho Bài 2.</figcaption>
</figure>

Ta có:

$$
\widehat{KAT} = \widehat{KAB} - \widehat{TAB} = 180^\circ - \widehat{ABC} - \widehat{TAB} = \widehat{DTA}.
$$

Kết hợp với $$DT = BC = KA$$ ta được $$\triangle KAT = \triangle DTA$$ (c.g.c), dẫn đến tứ giác $$ADKT$$ là hình thang cân.

Lưu ý rằng $$ST > AS$$ vì $$DT = BC > AD$$. Gọi $$S'$$ là hình chiếu vuông góc của $$K$$ trên $$AT$$. Vì tứ giác $$ADKT$$ là hình thang cân nên ta có $$DK = SS' = ST - S'T = ST - AS$$.

Theo bất đẳng thức tam giác, ta có $$DK \ge CD - CK$$ hay $$ST - AS \ge CD - AB$$, dẫn đến $$AB + ST \ge CD + AS$$.

*Nhận xét.* Chỉ sử dụng công cụ đơn giản là bất đẳng thức tam giác nhưng bài toán đã gây ra không ít thử thách cho các thí sinh.

### Bài 3 (P5–Elementary)

Các điểm $$Y, Z$$ nằm trên cung nhỏ $$BC$$ của đường tròn ngoại tiếp tam giác nhọn $$ABC$$ (với $$Y$$ nằm trên cung nhỏ $$BZ$$). Điểm $$X$$ nằm cùng phía $$A$$ so với đường thẳng $$YZ$$ sao cho các tam giác $$ABC$$ và $$XYZ$$ đồng dạng. Các đường thẳng $$XY, XZ$$ cắt các cạnh $$AB, AC$$ lần lượt tại các điểm $$E, F$$. Gọi $$K$$ là giao điểm của $$BY, CZ$$. Chứng minh rằng một trong hai giao điểm của đường tròn ngoại tiếp tam giác $$AEF$$ với đường tròn ngoại tiếp tam giác $$KBC$$ nằm trên đường thẳng $$KX$$.

**Lời giải.** Do các tam giác $$ABC$$ và $$XYZ$$ đồng dạng nên $$\widehat{BAC} = \widehat{YXZ}$$, suy ra $$\widehat{EAF} = \widehat{EXF}$$. Do đó các điểm $$A, E, F, X$$ cùng thuộc một đường tròn, kí hiệu là $$\omega$$.

<figure class="ttt-figure">
  <img src="/public/ttt/268/figures/02-igo-2024-fig4.svg" alt="Tam giác nhọn ABC nội tiếp đường tròn, các điểm Y, Z, X, E, F, K, M và D thẳng hàng với X, K">
  <figcaption>Hình vẽ lời giải Bài 3 với các điểm đồng viên và bộ ba điểm \(D, X, K\) thẳng hàng.</figcaption>
</figure>

Gọi $$M$$ là giao điểm thứ hai của đường tròn ngoại tiếp các tam giác $$BKC$$ và $$YKZ$$. Với chú ý rằng $$\widehat{ABC} = \widehat{XYZ}$$, ta có:

$$
\widehat{BEY} = \widehat{ABY} - \widehat{BYE} = \widehat{ABC} + \widehat{CBY} - \widehat{XYK}
$$

$$
= \widehat{ABC} + \widehat{CBY} - \widehat{XYZ} - \widehat{KYZ} = \widehat{CBY} - \widehat{KYZ}
$$

$$
= \widehat{KZY} - \widehat{KCB} = (180^\circ - \widehat{KCB}) - (180^\circ - \widehat{KZY})
$$

$$
= \widehat{KMB} - \widehat{KMY} = \widehat{BMY},
$$

dẫn đến tứ giác $$BEMY$$ nội tiếp.

Tương tự, tứ giác $$CZMF$$ nội tiếp. Do đó ta có $$\widehat{MEX} = \widehat{MBY} = \widehat{MCZ} = \widehat{MFX}$$, suy ra $$M$$ nằm trên đường tròn $$\omega$$.

Gọi $$D$$ là giao điểm khác $$M$$ của đường tròn ngoại tiếp các tam giác $$AEF$$ và $$KBC$$. Ta có $$\widehat{MDX} = \widehat{MEY} = \widehat{MBK} = \widehat{MDK}$$, suy ra ba điểm $$D, X, K$$ thẳng hàng và ta hoàn thành chứng minh.

## Một số bài toán cấp độ Intermediate (Cho học sinh lớp 9–10)

### Bài 4 (P2–Intermediate)

Các điểm $$X, Y$$ nằm trên cạnh $$CD$$ của ngũ giác lồi $$ABCDE$$ (với $$X$$ nằm giữa $$Y$$ và $$C$$). Giả sử rằng các tam giác $$XCB, ABX, AXY, AYE, YED$$ đều đồng dạng (theo đúng thứ tự này). Chứng minh rằng các đường tròn ngoại tiếp các tam giác $$ACD$$ và $$AXY$$ tiếp xúc nhau.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/268/figures/02-igo-2024-fig5.svg" alt="Ngũ giác lồi ABCDE với các điểm X, Y trên cạnh CD và tiếp tuyến chung At của hai đường tròn (ACD) và (AXY)">
  <figcaption>Ngũ giác \(ABCDE\) và tiếp tuyến chung \(At\) của hai đường tròn ngoại tiếp \(\triangle ACD\) và \(\triangle AXY\).</figcaption>
</figure>

Các tam giác $$ABX$$ và $$YED$$ đồng dạng nên $$\widehat{ABX} = \widehat{YED}$$ và $$\frac{AB}{YE} = \frac{BX}{ED}$$, suy ra $$AB \cdot ED = BX \cdot YE$$.

Các tam giác $$XCB$$ và $$AYE$$ đồng dạng nên $$\widehat{XBC} = \widehat{AEY}$$ và $$\frac{BX}{EA} = \frac{BC}{EY}$$, suy ra $$BX \cdot EY = BC \cdot EA$$.

Do đó $$\widehat{ABC} = \widehat{AED}$$ và $$AB \cdot ED = BC \cdot EA$$ hay $$\frac{AB}{AE} = \frac{BC}{ED}$$, dẫn đến các tam giác $$ABC$$ và $$AED$$ đồng dạng. Khi đó ta có:

$$
\widehat{CAX} = \widehat{BAX} - \widehat{BAC} = \widehat{YAE} - \widehat{EAD} = \widehat{YAD}.
$$

Gọi $$At$$ là tiếp tuyến tại điểm $$A$$ của đường tròn ngoại tiếp tam giác $$ADC$$, khi đó $$\widehat{DAt} = \widehat{ACD}$$. Suy ra:

$$
\widehat{YAt} = \widehat{YAD} + \widehat{DAt} = \widehat{CAX} + \widehat{ACD} = \widehat{AXY}
$$

nên $$At$$ là tiếp tuyến của đường tròn ngoại tiếp tam giác $$AXY$$. Vậy các đường tròn ngoại tiếp các tam giác $$ACD$$ và $$AXY$$ tiếp xúc nhau.

### Bài 5 (P3–Intermediate)

Cho tam giác nhọn $$ABC$$ có điểm $$D$$ nằm trên cạnh $$BC$$. Gọi $$J$$ là điểm nằm trên cạnh $$AC$$ sao cho $$\widehat{BAD} = 2\widehat{ADJ}$$. Gọi $$\omega$$ là đường tròn ngoại tiếp tam giác $$CDJ$$. Đường thẳng $$AD$$ cắt lại $$\omega$$ tại $$P$$. $$Q$$ là chân đường vuông góc hạ từ $$J$$ xuống $$AB$$. Chứng minh rằng nếu $$JP = JQ$$ thì đường thẳng qua $$A$$ và vuông góc với $$DJ$$ là tiếp tuyến của đường tròn $$\omega$$.

**Lời giải.** Gọi đường tròn ngoại tiếp tam giác $$AQP$$ cắt đường tròn $$\omega$$ lần thứ hai tại $$X$$ khác $$P$$. Ta sẽ chứng minh rằng $$AX$$ vuông góc với $$DJ$$ và $$AX$$ là tiếp tuyến của đường tròn $$\omega$$.

<figure class="ttt-figure">
  <img src="/public/ttt/268/figures/02-igo-2024-fig6.svg" alt="Tam giác nhọn ABC, điểm D trên BC, J trên AC, đường tròn ngoại tiếp CDJ, điểm P, Q và X">
  <figcaption>Hình vẽ lời giải Bài 5 với giao điểm \(X\) của đường tròn \((AQP)\) và \(\omega = (CDJ)\).</figcaption>
</figure>

Trước hết ta có $$\widehat{QXP} = \widehat{QAP} = 2\widehat{ADJ} = 2\widehat{PXJ}$$, suy ra $$XJ$$ là đường phân giác của góc $$QXP$$. Mà $$JP = JQ$$ nên $$XJ$$ là đường trung trực của $$PQ$$.

Vì các điểm $$A$$ và $$X$$ nằm cùng phía đối với đường thẳng $$PQ$$ nên $$XP = XQ$$, suy ra $$\widehat{XAP} = \widehat{XQP} = \widehat{XPQ}$$, dẫn đến $$AX$$ là đường phân giác ngoài của góc $$QAP$$.

Mặt khác, $$DJ$$ song song với đường phân giác trong của góc $$QAP$$ nên $$AX$$ vuông góc với $$DJ$$.

Lại có:

$$
\widehat{AXP} = \widehat{BQP} = 90^\circ - \widehat{JQP} = 90^\circ - \widehat{JPQ} = 180^\circ - \widehat{XJP} = \widehat{XDP},
$$

suy ra $$AX$$ là tiếp tuyến của đường tròn $$\omega$$.

## Một số bài toán khác trong đề thi IGO 2024

**P2–Advanced.** Điểm $$P$$ nằm trên cạnh $$CD$$ của tứ giác nội tiếp $$ABCD$$ sao cho $$\widehat{CBP} = 90^\circ$$. Giả sử giao điểm $$K$$ của $$AC$$ và $$BP$$ thỏa mãn $$AK = AP = AD$$, $$H$$ là hình chiếu vuông góc của $$B$$ trên đường thẳng $$AC$$. Chứng minh rằng $$\widehat{APH} = 90^\circ$$.

**P3–Advanced.** Cho tam giác $$ABC$$ ngoại tiếp đường tròn $$(I)$$, có $$AD$$ là đường cao. Gọi $$(I_a)$$ và $$(I_c)$$ tương ứng là đường tròn bàng tiếp ứng với đỉnh $$A$$ và đỉnh $$C$$ của tam giác $$ABC$$. Đường tròn ngoại tiếp tam giác $$BDI_c$$ cắt lại các cạnh $$BI$$ và $$DI_a$$ tương ứng tại $$P$$ và $$Q$$. Chứng minh rằng $$AP = AQ$$.
