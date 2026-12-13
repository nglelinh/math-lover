---
layout: ttt_article
title: "Một số bài toán về hệ thức lượng trong tam giác vuông"
issue: "272-273"
section: "Dạy - Học (Chương trình GDPT mới - Chương trình 2018)"
author: "Nguyễn Văn Bản (Trường THCS Thanh Yên, Điện Biên)"
pages: "43"
permalink: /ttt/272-273/43-mot-so-bai-toan-ve-he-thuc-luong-trong-tam-giac-vuong/
---

Các bài toán trong chủ đề này thông thường là các bài tính toán các yếu tố hình học mà kiến thức sử dụng chủ yếu là hệ thức lượng trong tam giác vuông lồng ghép với tam giác đồng dạng. Với các mảng kiến thức này ta cũng có thể ứng dụng vào việc chứng minh các đoạn thẳng bằng nhau, các góc bằng nhau, hai đường thẳng song song, các biểu thức có yếu tố hình học bằng nhau,... và ứng dụng trong việc giải quyết các bài toán thực tiễn.

## 1. Các bài toán liên quan đến tỉ số lượng giác của góc nhọn

*Kiến thức cần nhớ: Các khái niệm $$\sin, \cos, \tan, \cot$$, tỉ số lượng giác của hai góc phụ nhau, các hằng đẳng thức, các kĩ năng biến đổi biểu thức,...*

**Bài toán 1.** Tính giá trị của các biểu thức sau:

1) $$\sin^2 45^\circ + \cos^2 30^\circ - \sin^2 0^\circ$$.
2) $$\tan 30^\circ + \cot 30^\circ - 2\sin^2 45^\circ$$.
3) $$\dfrac{(\cot 44^\circ + \tan 46^\circ)\cos 46^\circ}{\cos 44^\circ} - \cot 72^\circ \tan 72^\circ$$.
4) $$\sin^2 10^\circ + \sin^2 20^\circ + \dots + \sin^2 80^\circ$$.
5) $$\cos^2 10^\circ + \cos^2 70^\circ + \cos^2 20^\circ + \cos^2 80^\circ$$.
6) $$\tan 1^\circ \tan 2^\circ \tan 3^\circ \dots \tan 89^\circ$$.

**Lời giải.**

1) $$\sin^2 45^\circ + \cos^2 30^\circ - \sin^2 0^\circ = \left(\frac{\sqrt{2}}{2}\right)^2 + \left(\frac{\sqrt{3}}{2}\right)^2 - 0^2 = \frac{5}{4}$$.

2) $$\tan 30^\circ + \cot 30^\circ - 2\sin^2 45^\circ = \frac{\sqrt{3}}{3} + \sqrt{3} - 2 \cdot \left(\frac{\sqrt{2}}{2}\right)^2 = \frac{4\sqrt{3} - 3}{3}$$.

3)

$$
\frac{(\cot 44^\circ + \tan 46^\circ)\cos 46^\circ}{\cos 44^\circ} - \cot 72^\circ \tan 72^\circ = \frac{2\tan 46^\circ \cdot \cos 46^\circ}{\cos 44^\circ} - 1 = \frac{2\sin 46^\circ}{\cos 44^\circ} - 1 = 1.
$$

4) Sử dụng công thức $$\sin(90^\circ - x) = \cos x$$, ta được

$$
\sin^2 10^\circ + \sin^2 20^\circ + \dots + \sin^2 80^\circ = (\sin^2 10^\circ + \cos^2 10^\circ) + (\sin^2 20^\circ + \cos^2 20^\circ) + (\sin^2 30^\circ + \cos^2 30^\circ) + (\sin^2 40^\circ + \cos^2 40^\circ) = 4.
$$

5) $$\cos^2 10^\circ + \cos^2 70^\circ + \cos^2 20^\circ + \cos^2 80^\circ = (\cos^2 10^\circ + \sin^2 10^\circ) + (\cos^2 20^\circ + \sin^2 20^\circ) = 2$$.

6) Sử dụng công thức $$\tan(90^\circ - x) = \cot x$$, ta có $$\tan x \cdot \tan(90^\circ - x) = \tan x \cdot \cot x = 1$$, suy ra

$$
\tan 1^\circ \tan 2^\circ \tan 3^\circ \dots \tan 89^\circ = (\tan 1^\circ \tan 89^\circ)(\tan 2^\circ \tan 88^\circ)\dots(\tan 44^\circ \tan 46^\circ)\tan 45^\circ = 1.
$$

**Bài toán 2.** Cho $$0^\circ < \alpha < 90^\circ$$. Chứng minh rằng $$\sin \alpha < \tan \alpha$$ và $$\cos \alpha < \cot \alpha$$.

**Lời giải.** Xét tam giác $$ABC$$ vuông tại $$A$$, có *(xem tiếp trang 44)*

*(Tiếp theo trang 43)* $$\widehat{B} = \alpha$$.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/cont-46-fig1.svg" alt="Tam giác ABC vuông tại A với góc B bằng alpha">
  <figcaption>Minh họa so sánh \(\sin \alpha\) và \(\tan \alpha\).</figcaption>
</figure>

Ta có $$\sin \alpha = \frac{AC}{BC} < \frac{AC}{AB} = \tan \alpha$$.

Chứng minh tương tự ta được $$\cos \alpha < \cot \alpha$$.

**Bài toán 3.** Không dùng máy tính cầm tay hoặc bảng số, hãy sắp xếp các tỉ số lượng giác của các góc sau theo thứ tự tăng dần.

$$\cot 40^\circ,\ \sin 50^\circ,\ \tan 70^\circ,\ \cos 55^\circ.$$

**Lời giải.** Dễ chứng minh được rằng với $$0^\circ < \alpha < 90^\circ$$, $$0^\circ < \beta < 90^\circ$$ và $$\alpha < \beta$$ thì $$\sin \alpha < \sin \beta$$, $$\cos \alpha > \cos \beta$$, $$\tan \alpha < \tan \beta$$, $$\cot \alpha > \cot \beta$$.

Lại có $$\cos 55^\circ = \sin 35^\circ$$, $$\cot 40^\circ = \tan 50^\circ$$, áp dụng kết quả trên ta được

$$\cos 55^\circ = \sin 35^\circ < \sin 50^\circ < \cot 40^\circ = \tan 50^\circ < \tan 70^\circ.$$

**Bài toán 4.**

1) Cho $$\cos 15^\circ = \frac{\sqrt{2 + \sqrt{3}}}{2}$$. Tìm $$\tan 15^\circ$$.

2) Cho $$\cos \alpha = \frac{2}{3}$$. Tính giá trị của biểu thức $$A = \frac{\tan \alpha + 3\cot \alpha}{\tan \alpha + \cot \alpha}$$.

3) Cho $$\tan \alpha = 3$$. Tính giá trị của biểu thức $$B = \frac{\sin \alpha - \cos \alpha}{\sin^3 \alpha + 3\cos^3 \alpha + 2\sin \alpha}$$.

4) Cho $$\sin \alpha = \sqrt{2} - 1$$ và $$0^\circ < \alpha < 90^\circ$$. Tính giá trị của biểu thức $$A = \frac{\tan \alpha - 2\cot \alpha}{\cos \alpha}$$.

5) Cho $$3\sin^4 \alpha - \cos^4 \alpha = \frac{1}{2}$$. Tính giá trị của biểu thức $$A = 2\sin^4 \alpha - \cos^4 \alpha$$.

6) Biết $$\sin x + \cos x = m$$. Tính $$\lvert \sin^4 x - \cos^4 x \rvert$$.

**Lời giải.**

1) Ta có

$$\tan^2 15^\circ = \frac{1}{\cos^2 15^\circ} - 1 = \frac{4}{2 + \sqrt{3}} - 1 = (2 - \sqrt{3})^2 \Rightarrow \tan 15^\circ = 2 - \sqrt{3}.$$

2) Ta có

$$A = \frac{\tan \alpha + 3\dfrac{1}{\tan \alpha}}{\tan \alpha + \dfrac{1}{\tan \alpha}} = \frac{\tan^2 \alpha + 3}{\tan^2 \alpha + 1} = \frac{\dfrac{1}{\cos^2 \alpha} + 2}{\dfrac{1}{\cos^2 \alpha}} = 1 + 2\cos^2 \alpha = 1 + 2\left(\frac{2}{3}\right)^2 = \frac{17}{9}.$$

3) Do $$\tan \alpha = 3$$ nên $$\cos \alpha \neq 0$$. Chia cả tử và mẫu của $$B$$ cho $$\cos^3 \alpha \neq 0$$, ta được

$$B = \frac{\dfrac{\sin \alpha}{\cos^3 \alpha} - \dfrac{\cos \alpha}{\cos^3 \alpha}}{\dfrac{\sin^3 \alpha}{\cos^3 \alpha} + \dfrac{3\cos^3 \alpha}{\cos^3 \alpha} + \dfrac{2\sin \alpha}{\cos^3 \alpha}} = \frac{\tan \alpha (\tan^2 \alpha + 1) - (\tan^2 \alpha + 1)}{\tan^3 \alpha + 3 + 2\tan \alpha (\tan^2 \alpha + 1)} = \frac{3(9 + 1) - (9 + 1)}{27 + 3 + 2 \cdot 3(9 + 1)} = \frac{2}{9}.$$

4) Vì $$0^\circ < \alpha < 90^\circ$$ nên $$\cos \alpha > 0$$. Ta có

$$\cos \alpha = \sqrt{1 - \sin^2 \alpha} = \sqrt{1 - (\sqrt{2} - 1)^2} = \sqrt{2(\sqrt{2} - 1)},$$

$$\tan \alpha = \frac{\sin \alpha}{\cos \alpha} = \frac{\sqrt{2} - 1}{\sqrt{2(\sqrt{2} - 1)}} = \frac{1}{\sqrt{2(\sqrt{2} + 1)}}, \qquad \cot \alpha = \frac{1}{\tan \alpha} = \sqrt{2(\sqrt{2} + 1)}.$$

Do đó

$$A = \frac{\dfrac{1}{\sqrt{2(\sqrt{2} + 1)}} - 2\sqrt{2(\sqrt{2} + 1)}}{\sqrt{2(\sqrt{2} - 1)}} = -\frac{4\sqrt{2} + 3}{2}.$$

5) Ta có

$$3\sin^4 \alpha - \cos^4 \alpha = \frac{1}{2} \Leftrightarrow 3\sin^4 \alpha - (1 - \sin^2 \alpha)^2 = \frac{1}{2} \Leftrightarrow 4\sin^4 \alpha + 4\sin^2 \alpha - 3 = 0 \Leftrightarrow (2\sin^2 \alpha - 1)(2\sin^2 \alpha + 3) = 0,$$

suy ra $$\sin^2 \alpha = \frac{1}{2}$$, $$\cos^2 \alpha = 1 - \sin^2 \alpha = 1 - \frac{1}{2} = \frac{1}{2}$$.

Do đó $$A = 2\left(\frac{1}{2}\right)^2 - \left(\frac{1}{2}\right)^2 = \frac{1}{4}$$.

6) Ta có $$(\sin x + \cos x)^2 = \sin^2 x + 2\sin x\cos x + \cos^2 x$$ hay $$m^2 = 1 + 2\sin x\cos x$$, suy ra $$\sin x\cos x = \frac{m^2 - 1}{2}$$.

Khi đó

$$\lvert \sin^4 x - \cos^4 x \rvert = \lvert (\sin^2 x + \cos^2 x)(\sin^2 x - \cos^2 x) \rvert = \lvert (\sin x + \cos x)(\sin x - \cos x) \rvert = \lvert m \rvert \sqrt{(\sin x - \cos x)^2} = \lvert m \rvert \sqrt{1 - 2\sin x\cos x} = \lvert m \rvert \sqrt{1 - (m^2 - 1)} = \lvert m \rvert \sqrt{2 - m^2}.$$

**Bài toán 5.** Chứng tỏ giá trị của biểu thức sau không phụ thuộc vào $$x$$.

$$M = \cos^6 x + 2\sin^6 x + \sin^4 x \cos^2 x + 4\sin^2 x \cos^2 x - \sin^2 x.$$

**Lời giải.** Ta có

$$\begin{aligned}
M &= (\sin^6 x + \cos^6 x) + \sin^4 x (\sin^2 x + \cos^2 x) + 4\sin^2 x \cos^2 x - \sin^2 x \\
  &= (\sin^2 x + \cos^2 x)^3 - 3\sin^2 x \cos^2 x + \sin^4 x + 4\sin^2 x \cos^2 x - \sin^2 x \\
  &= 1 - 3\sin^2 x \cos^2 x + \sin^4 x + 4\sin^2 x \cos^2 x - \sin^2 x \\
  &= 1 + \sin^2 x (1 - \sin^2 x) + \sin^4 x - \sin^2 x \\
  &= 1 + \sin^2 x - \sin^4 x + \sin^4 x - \sin^2 x = 1.
\end{aligned}$$

Chứng tỏ giá trị của biểu thức $$M$$ không phụ thuộc vào $$x$$.

**Bài toán 6.** Chứng minh các đẳng thức sau

a) $$1 + \tan x + \tan^2 x + \tan^3 x = \frac{\sin x + \cos x}{\cos^3 x}$$.

b) $$\frac{\cos x}{1 + \sin x} + \frac{\cos x}{1 - \sin x} = \frac{2}{\cos x}$$.

**Lời giải.**

a) Ta có

$$\begin{aligned}
1 + \tan x + \tan^2 x + \tan^3 x &= 1 + \frac{\sin x}{\cos x} + \frac{\sin^2 x}{\cos^2 x} + \frac{\sin^3 x}{\cos^3 x} \\
  &= \frac{\cos^3 x + \sin x \cos^2 x + \sin^2 x \cos x + \sin^3 x}{\cos^3 x} \\
  &= \frac{(\cos^3 x + \sin^3 x) + \sin x \cos x (\cos x + \sin x)}{\cos^3 x} \\
  &= \frac{(\cos x + \sin x)(\cos^2 x + \sin^2 x)}{\cos^3 x} = \frac{\sin x + \cos x}{\cos^3 x}.
\end{aligned}$$

b) Ta có

$$\frac{\cos x}{1 + \sin x} + \frac{\cos x}{1 - \sin x} = \frac{\cos x (1 - \sin x) + \cos x (1 + \sin x)}{1 - \sin^2 x} = \frac{\cos x - \sin x \cos x + \cos x + \sin x \cos x}{\cos^2 x} = \frac{2\cos x}{\cos^2 x} = \frac{2}{\cos x}.$$

## 2. Một số bài toán liên quan đến hệ thức về cạnh và góc trong tam giác vuông

*Ngoài các công thức trong SGK Toán 9 (bộ Kết nối tri thức với cuộc sống), bằng cách sử dụng kiến thức tam giác đồng dạng để chứng minh, ta cũng có được các công thức sau:*

Tam giác $$ABC$$ vuông tại $$A$$, đường cao $$AH$$, ta có

$$AB^2 = BH \cdot BC, \quad AC^2 = CH \cdot BC, \quad AH \cdot BC = AB \cdot AC, \quad BH \cdot CH = AH^2, \quad \frac{1}{AH^2} = \frac{1}{AB^2} + \frac{1}{AC^2}.$$

**Bài toán 1.** Cho tam giác $$ABC$$ vuông tại $$A$$, có $$AB = 3\text{ cm}$$, $$AC = 4\text{ cm}$$, đường cao $$AH$$. Gọi $$E, F$$ theo thứ tự là hình chiếu vuông góc của $$H$$ trên $$AB, AC$$. Tính diện tích tứ giác $$AEHF$$.

**Lời giải.** Ta có $$AH = \frac{AB \cdot AC}{BC} = \frac{3 \cdot 4}{5} = 2,4\text{ (cm)}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/cont-46-fig2.svg" alt="Hình vẽ Bài toán 1 mục 2">
  <figcaption>Minh họa Bài toán 1 (mục 2).</figcaption>
</figure>

Từ $$AE \cdot AB = AF \cdot AC = AH^2$$, suy ra $$AE = \frac{AH^2}{AB}$$, $$AF = \frac{AH^2}{AC}$$.

Dễ thấy tứ giác $$AEHF$$ là hình chữ nhật nên

$$S_{AEHF} = AE \cdot AF = \frac{AH^4}{AB \cdot AC} = \frac{2,4^4}{3 \cdot 4} = 2,7648\text{ (cm}^2\text{)}.$$

**Bài toán 2.** Cho tam giác $$ABC$$ vuông tại $$A$$ có $$BC = 5\text{ cm}$$, đường cao $$AH = \frac{12}{5}\text{ cm}$$. Tính độ dài các đoạn thẳng $$BH$$ và $$CH$$.

**Lời giải.** Giả sử $$BH \le CH$$.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/cont-46-fig3.svg" alt="Hình vẽ Bài toán 2 mục 2">
  <figcaption>Minh họa Bài toán 2 (mục 2).</figcaption>
</figure>

Ta có

$$(CH - BH)^2 = (CH + BH)^2 - 4CH \cdot BH = BC^2 - 4AH^2 = 5^2 - 4 \cdot \left(\frac{12}{5}\right)^2 = \frac{49}{25}.$$

Suy ra $$CH - BH = \frac{7}{5}$$. Kết hợp với $$BH + HC = BC = 5$$ ta được $$CH = \frac{16}{5}\text{ (cm)}$$, $$BH = \frac{9}{5}\text{ (cm)}$$.

**Bài toán 3.** Cho tam giác $$ABC$$ vuông tại $$A$$, đường cao $$AH$$. Kẻ $$HM$$ vuông góc với $$AB$$ tại $$M$$. Chứng minh rằng $$BM = \frac{AB^3}{BC^2}$$.

**Lời giải.** Tam giác $$AHB$$ vuông tại $$H$$ có $$BM = \frac{BH^2}{AB}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/cont-46-fig4.svg" alt="Hình vẽ Bài toán 3 mục 2">
  <figcaption>Minh họa Bài toán 3 (mục 2).</figcaption>
</figure>

Tam giác $$ABC$$ vuông tại $$A$$ có $$BH = \frac{AB^2}{BC}$$.

Do đó $$BM = \frac{AB^4}{AB \cdot BC^2} = \frac{AB^3}{BC^2}$$.

**Bài toán 4.** Cho hình vuông $$ABCD$$ có cạnh bằng $$2\sqrt{5}\text{ cm}$$. Gọi $$M, N$$ lần lượt là trung điểm của $$AD, DC$$ và $$I$$ là giao điểm của $$AN$$ với $$BM$$.

a) Chứng minh rằng $$AN$$ vuông góc với $$BM$$.

b) Tính độ dài các đoạn thẳng $$MI, AI$$ và diện tích tứ giác $$BINC$$.

**Lời giải.**

a) $$\triangle ADN = \triangle BAM$$ (c.g.c) nên $$\widehat{DAN} = \widehat{ABM}$$. Do đó $$\widehat{MAI} + \widehat{AMI} = \widehat{ABM} + \widehat{AMB} = 90^\circ$$, suy ra $$AN \perp BM$$.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/cont-46-fig5.svg" alt="Hình vẽ Bài toán 4 mục 2">
  <figcaption>Minh họa Bài toán 4 (mục 2).</figcaption>
</figure>

b) Ta có $$BM^2 = AM^2 + AB^2 = 5 + 20 = 25$$, suy ra $$BM = 5\text{ (cm)}$$.

$$MI = \frac{AM^2}{MB} = \frac{(\sqrt{5})^2}{5} = 1\text{ (cm)}.$$

$$AI^2 = AM^2 - MI^2 = 5 - 1 = 4 \Rightarrow AI = 2\text{ (cm)}.$$

$$S_{BCNI} = S_{BCN} + S_{BIN} = \frac{1}{2}(BC \cdot CN + BI \cdot IN) = \frac{1}{2}(2\sqrt{5} \cdot \sqrt{5} + 4 \cdot 3) = 11\text{ (cm}^2\text{)}.$$

**Bài toán 5.** Cho hình thang $$ABCD$$ vuông tại $$A$$ và $$D$$. Hai đường chéo $$AC$$ và $$BD$$ vuông góc với nhau tại $$O$$. Biết $$AB = 2\sqrt{13}$$, $$OA = 6$$. Tính diện tích hình thang.

**Lời giải.** Tam giác $$AOB$$ vuông tại $$O$$ có $$OB = \sqrt{AB^2 - OA^2} = \sqrt{(2\sqrt{13})^2 - 6^2} = 4$$.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/cont-46-fig6.svg" alt="Hình vẽ Bài toán 5 mục 2">
  <figcaption>Minh họa Bài toán 5 (mục 2).</figcaption>
</figure>

Tam giác $$ABD$$ vuông tại $$A$$, đường cao $$AO$$ có

$$BD = \frac{AB^2}{OB} = \frac{(2\sqrt{13})^2}{4} = 13, \qquad AD = \sqrt{BD^2 - AB^2} = \sqrt{13^2 - (2\sqrt{13})^2} = 3\sqrt{13}.$$

Tam giác $$ADC$$ vuông tại $$D$$ có

$$AC = \frac{AD^2}{OA} = \frac{(3\sqrt{13})^2}{6} = \frac{39}{2}, \qquad DC = \frac{OD \cdot AC}{AD} = \frac{9 \cdot 19,5}{3\sqrt{13}} = \frac{9\sqrt{13}}{2}.$$

Vậy

$$S_{ABCD} = \frac{1}{2}AD(AB + DC) = \frac{1}{2} \cdot 3\sqrt{13}\left(2\sqrt{13} + \frac{9\sqrt{13}}{2}\right) = 126,75.$$

**Bài toán 6.** Cho tam giác $$ABC$$ cân tại $$A$$ có $$I$$ là giao điểm của các đường phân giác. Biết $$IA = 2\sqrt{5}$$, $$IB = 3$$. Tính độ dài cạnh $$AB$$.

**Lời giải.** Qua $$A$$ kẻ đường thẳng vuông góc với $$AB$$, đường thẳng này cắt $$BI$$ tại $$K$$.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/cont-46-fig7.svg" alt="Hình vẽ Bài toán 6 mục 2">
  <figcaption>Minh họa Bài toán 6 (mục 2).</figcaption>
</figure>

Ta có $$\widehat{AIK} = 90^\circ - \widehat{B}_2 = 90^\circ - \widehat{B}_1 = \widehat{AKI}$$, suy ra tam giác $$IAK$$ cân tại $$A$$.

Kẻ $$AH \perp BK$$ tại $$H$$ thì $$IH = HK$$.

Tam giác $$ABK$$ vuông tại $$A$$ có $$AK^2 = KH \cdot KB$$ hay $$KH \cdot (2KH + IB) = AI^2$$ hay $$2KH^2 + 3KH - 20 = 0$$.

Từ đây ta tìm được $$KH = \frac{5}{2}$$, suy ra $$KB = 8$$.

Từ đó $$AB = \sqrt{BK^2 - AK^2} = \sqrt{8^2 - 20} = 2\sqrt{11}$$.

**Bài toán 7.** Cho tứ giác $$ABCD$$ có $$\alpha$$ là góc nhọn tạo bởi hai đường chéo. Chứng minh rằng $$S_{ABCD} = \frac{1}{2} AC \cdot BD \sin \alpha$$.

**Lời giải.** Giả sử hai đường chéo $$AC$$ và $$BD$$ cắt nhau tại $$I$$ có $$\widehat{AIB} = \alpha$$ là góc nhọn. Kẻ đường cao $$AH$$ của tam giác $$ABD$$ và đường cao $$CK$$ của tam giác $$BCD$$.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/cont-46-fig8.svg" alt="Hình vẽ Bài toán 7 mục 2">
  <figcaption>Minh họa Bài toán 7 (mục 2).</figcaption>
</figure>

Ta có $$AH = AI \sin \alpha$$, $$CK = CI \sin \alpha$$.

$$S_{ABCD} = S_{ABD} + S_{BCD} = \frac{1}{2} BD (AH + CK) = \frac{1}{2} BD (AI + CI) \sin \alpha = \frac{1}{2} BD \cdot AC \sin \alpha.$$

**Bài toán 8.** Cho tam giác $$ABC$$ vuông tại $$A$$, đường cao $$AH$$. Kẻ $$HE, HF$$ lần lượt vuông góc với $$AB, AC$$. Chứng minh rằng

$$\frac{BE}{CF} = \left(\frac{AB}{AC}\right)^3 \quad \text{và} \quad BC \cdot BE \cdot CF = AH^3.$$

**Lời giải.** Tam giác $$AHB$$ vuông tại $$H$$ có $$BH^2 = BA \cdot BE$$.

Tam giác $$AHC$$ vuông tại $$H$$ có $$CH^2 = CA \cdot CF$$.

Suy ra $$\frac{BH^2}{CH^2} = \frac{AB}{AC} \cdot \frac{BE}{CF}$$ (1).

Tam giác $$ABC$$ vuông tại $$A$$, đường cao $$AH$$ có $$BH = \frac{AB^2}{BC}$$, $$CH = \frac{AC^2}{BC}$$, suy ra

$$\frac{BH^2}{CH^2} = \frac{AB^4}{AC^4}. \qquad (2)$$

Từ (1) và (2) suy ra $$\frac{AB}{AC} \cdot \frac{BE}{CF} = \left(\frac{AB}{AC}\right)^4$$ hay $$\frac{BE}{CF} = \left(\frac{AB}{AC}\right)^3$$.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/cont-46-fig9.svg" alt="Hình vẽ Bài toán 8 mục 2">
  <figcaption>Minh họa Bài toán 8 (mục 2).</figcaption>
</figure>

Các tam giác $$EBH$$ và $$ABC$$ đồng dạng nên $$\frac{BE}{BA} = \frac{BH}{BC} \Rightarrow BE = \frac{BH \cdot BA}{BC}$$.

Mà $$BH = \frac{AB^2}{BC}$$ nên $$BE = \frac{AB^3}{BC^2}$$. Tương tự, $$CF = \frac{AC^3}{BC^2}$$.

Do đó

$$BC \cdot BE \cdot CF = BC \cdot \frac{AB^3}{BC^2} \cdot \frac{AC^3}{BC^2} = \left(\frac{AB \cdot AC}{BC}\right)^3 = AH^3.$$

**Bài toán 9.** Cho tam giác $$ABC$$ có $$BC = 40\text{ cm}$$, đường phân giác $$AD = 45\text{ cm}$$, đường cao $$AH = 36\text{ cm}$$. Tính các độ dài các đoạn $$BD$$ và $$CD$$.

**Lời giải.** Tam giác $$AHD$$ vuông tại $$H$$ có $$HD = \sqrt{AD^2 - AH^2} = \sqrt{45^2 - 36^2} = 27\text{ (cm)}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/cont-46-fig10.svg" alt="Hình vẽ Bài toán 9 mục 2">
  <figcaption>Minh họa Bài toán 9 (mục 2).</figcaption>
</figure>

Dựng phân giác ngoài của góc $$BAC$$ cắt $$BC$$ tại $$E$$ thì $$AE \perp AD$$ nên $$AD^2 = DH \cdot DE$$.

Suy ra $$DE = \frac{AD^2}{DH} = \frac{45^2}{27} = 75\text{ (cm)}$$.

Sử dụng tính chất đường phân giác với tam giác $$ABC$$ ta có $$\frac{DB}{DC} = \frac{EB}{EC} = \frac{75 - DB}{75 + DC}$$.

Kết hợp với $$DB + DC = 40$$ ta tìm được $$DB = 15\text{ cm}$$ và $$DC = 25\text{ cm}$$.

**Bài toán 10.** Cho hình thoi $$ABCD$$ có $$\widehat{A} = 120^\circ$$, tia $$Ax$$ tạo với tia $$AB$$ góc $$\widehat{BAx} = 15^\circ$$ đồng thời cắt đoạn $$BC$$ và $$CD$$ kéo dài lần lượt tại $$M, N$$. Chứng minh rằng

$$\frac{1}{AM^2} + \frac{1}{AN^2} = \frac{4}{3AB^2}.$$

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/cont-46-fig11.svg" alt="Hình vẽ Bài toán 10 mục 2">
  <figcaption>Minh họa Bài toán 10 (mục 2).</figcaption>
</figure>

Từ $$A$$ dựng đường thẳng vuông góc với $$AN$$, cắt $$CD$$ tại $$P$$. Kẻ $$AH$$ vuông góc với $$CD$$ tại $$H$$.

Dễ thấy $$\triangle ABM = \triangle ADP$$ (g.c.g) nên $$AM = AP$$.

Tam giác $$APN$$ vuông tại $$A$$, đường cao $$AH$$ có

$$\frac{1}{AP^2} + \frac{1}{AN^2} = \frac{1}{AH^2} \quad \text{hay} \quad \frac{1}{AM^2} + \frac{1}{AN^2} = \frac{1}{AH^2}.$$

Lại có $$AH = AD \sin D = AB \sin 60^\circ = \frac{\sqrt{3}}{2} AB$$.

Do đó

$$\frac{1}{AM^2} + \frac{1}{AN^2} = \frac{1}{\left(\dfrac{\sqrt{3}}{2} AB\right)^2} = \frac{4}{3AB^2}.$$

## 3. Một số bài toán thực tiễn

**Bài toán 1.** Một người muốn chèo thuyền từ bờ sông này (tại điểm $$A$$) sang bờ sông kia (tại điểm $$B$$) theo đoạn thẳng $$AB$$ dài $$50\text{ m}$$. Do dòng nước chảy mạnh nên người đó đã phải chèo thuyền lệch một góc $$45^\circ$$ so với phương ban đầu. Hỏi khi sang bờ sông bên kia thì thuyền cách vị trí dự định ban đầu $$B$$ bao xa?

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/cont-46-fig12.svg" alt="Sơ đồ chèo thuyền qua sông">
  <figcaption>Minh họa Bài toán 1 (mục 3).</figcaption>
</figure>

**Lời giải.** Gọi $$B'$$ là điểm đến (bờ bên kia) của thuyền. Dễ thấy tam giác $$ABB'$$ vuông cân tại $$B$$ nên $$BB' = AB = 50\text{ (m)}$$.

Vậy khi sang sông, thuyền cách vị trí dự định $$50\text{ m}$$.

**Bài toán 2.** Người ta kéo một vật lên cao $$5\text{ m}$$ bằng một mặt phẳng nghiêng tạo với phương nằm ngang một góc $$36^\circ$$. Hỏi chiều dài của mặt phẳng nghiêng là bao nhiêu?

**Lời giải.** Giả sử chiều dài mặt phẳng nghiêng là đoạn thẳng $$AB$$, chiều cao cần đưa vật lên là đoạn $$BC$$ và góc tạo bởi mặt phẳng nghiêng và phương nằm ngang là $$\widehat{BAC} = 36^\circ$$.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/cont-46-fig13.svg" alt="Sơ đồ mặt phẳng nghiêng">
  <figcaption>Minh họa Bài toán 2 (mục 3).</figcaption>
</figure>

Chiều dài của mặt phẳng nghiêng là $$AB = \frac{BC}{\sin A} = \frac{5}{\sin 36^\circ} \approx 8,507\text{ (m)}$$.

**Bài toán 3.** Bạn An đứng cách một tòa nhà một khoảng $$10\text{ m}$$. Góc nâng từ chỗ bạn An đứng đến đỉnh tòa nhà là $$40^\circ$$. Hỏi nếu An di chuyển sao cho góc nâng là $$35^\circ$$ thì An cách tòa nhà bao xa? (làm tròn hai chữ số thập phân, biết rằng An chỉ tiến tới hoặc lùi lại).

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/cont-46-fig14.svg" alt="Sơ đồ góc nâng đến đỉnh tòa nhà">
  <figcaption>Minh họa Bài toán 3 (mục 3).</figcaption>
</figure>

**Lời giải.** Tam giác $$ABC$$ vuông tại $$B$$ có $$\tan \widehat{BAC} = \frac{BC}{AB}$$, suy ra $$BC = AB \tan \widehat{BAC} = 10 \tan 40^\circ$$.

Tam giác $$BCD$$ vuông tại $$B$$ có $$\tan \widehat{BDC} = \frac{BC}{DB}$$, suy ra

$$DB = \frac{BC}{\tan \widehat{BDC}} = \frac{10 \tan 40^\circ}{\tan 35^\circ} \approx 11,98\text{ (m)}.$$

**Bài toán 4.** Một bể nước có thành cao $$80\text{ cm}$$, mực nước đo được trong bể cao $$60\text{ cm}$$, ánh sáng mặt trời chiếu lệch một góc $$30^\circ$$ so với mặt nước. Biết khi chiếu tia sáng với góc tới $$i$$ thì qua mặt nước sẽ có góc khúc xạ $$r$$ tính theo công thức $$\frac{\sin i}{\sin r} = \frac{4}{3}$$ (tia sáng như hình vẽ). Tính độ dài bóng của thành bể in dưới đáy bể.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/cont-46-fig15.svg" alt="Sơ đồ khúc xạ ánh sáng trong bể nước">
  <figcaption>Minh họa Bài toán 4 (mục 3).</figcaption>
</figure>

**Lời giải.** Ta có $$AB = DO = \frac{DE}{\tan 30^\circ} = \frac{20}{\tan 30^\circ} = 20\sqrt{3}$$.

Từ $$\frac{\sin i}{\sin r} = \frac{4}{3}$$ ta có $$\sin r = \frac{3}{4} \sin i = \frac{3}{4} \sin 60^\circ = \frac{3\sqrt{3}}{8}$$.

Suy ra $$\cot^2 r = \frac{1}{\sin^2 r} - 1 = \frac{64}{27} - 1 = \frac{37}{27} \Rightarrow \tan r = \sqrt{\frac{27}{37}}$$.

Do đó $$BC = BO \tan r = 60\sqrt{\frac{27}{37}} = \frac{180\sqrt{111}}{37}$$.

Vậy chiều dài bóng của thành bể in dưới đáy bể là $$AB + BC = 20\sqrt{3} + \frac{180\sqrt{111}}{37}\text{ (cm)}$$.

## Bài tập tự luyện

**1.** Biết $$\sin \alpha + \cos \alpha = \frac{\sqrt{2}}{2}$$. Tính $$\tan^2 \alpha + \cot^2 \alpha$$.

**2.** Rút gọn biểu thức $$B = \frac{\sin^3 \alpha + \cos^3 \alpha}{\sin \alpha + \cos \alpha} + \frac{\sin^3 \alpha - \cos^3 \alpha}{\sin \alpha - \cos \alpha}$$.

**3.** Chứng minh rằng giá trị của các biểu thức sau không phụ thuộc vào $$x$$.

$$P = \frac{1}{1 + \tan^2 x} + \sin^2(180^\circ - x) + \cos(90^\circ - x) - \sin x + \tan^2(90^\circ - x) + 1 - \frac{1}{\sin^2 x}.$$

$$Q = (\sin x + \cos x)^2 + (\sin x - \cos x)^2 - 2.$$

$$R = 3(\sin^8 x - \cos^8 x) + 4(\cos^6 x - 2\sin^6 x) + 6\sin^4 x.$$

$$S = 2(\sin^4 x + \cos^4 x + \sin^2 x \cos^2 x)^2 - (\sin^8 x + \cos^8 x).$$

**4.** Sắp xếp các tỉ số lượng giác sau theo thứ tự tăng dần:

$$\sin 49^\circ,\ \cot 15^\circ,\ \tan 65^\circ,\ \cos 50^\circ,\ \cot 41^\circ.$$

**6.** Cho tam giác $$ABC$$ có $$AB = 6$$, $$AC = 9$$, $$\widehat{A} = 68^\circ$$. Tính độ dài đường phân giác $$AD$$ của tam giác $$ABC$$.

**7.** Tam giác $$ABC$$ vuông tại $$A$$, đường cao $$AH$$, biết $$HB = 6$$, $$HC = 16$$. Tính số đo góc $$B$$ và góc $$C$$.

**8.** Cho tam giác $$ABC$$ vuông tại $$A$$, phân giác trong $$AD$$, phân giác ngoài $$AE$$. Cho biết $$AB < AC$$. Chứng minh các hệ thức sau:

$$\frac{1}{AB} + \frac{1}{AC} = \frac{\sqrt{2}}{AD} \quad \text{và} \quad \frac{1}{AB} - \frac{1}{AC} = \frac{\sqrt{2}}{AE}.$$

**9.** Cho tam giác $$ABC$$ vuông tại $$A$$, đường cao $$AH$$, trung tuyến $$AM$$. Chứng minh các hệ thức sau:

$$\frac{MH}{BH} = 2\left(\frac{BM}{AB}\right)^2 - 1 \quad \text{và} \quad AB^2 + AC^2 = 2AM^2 + \frac{BC^2}{2}.$$

**10.** Cho hình bình hành $$ABCD$$ có $$AD = 4,3\text{ cm}$$, $$DC = 7,5\text{ cm}$$ và $$\widehat{D} = 64^\circ$$. Tính diện tích hình bình hành $$ABCD$$.

**11.** Cho tam giác $$ABC$$ vuông tại $$A$$, đường cao $$AH = h$$. Gọi $$D, E$$ theo thứ tự là trung điểm của $$HB, HC$$. Gọi $$F$$ là trực tâm của tam giác $$ADE$$. Tính theo $$h$$ độ dài đoạn thẳng $$HF$$.

**12.** Cho tam giác $$ABC$$ vuông tại $$A$$ có đường phân giác $$BD$$, đường trung tuyến $$CE$$, đường cao $$AH$$ đồng quy.

a) Chứng minh rằng $$AB = HC$$.

b) Tính $$AD$$ biết $$BD = x$$, $$DC = y$$.
