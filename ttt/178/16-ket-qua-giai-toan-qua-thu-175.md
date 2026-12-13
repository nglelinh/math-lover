---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 175)"
issue: "178"
section: "Giải toán qua thư"
author: "Phùng Kim Dung"
pages: "16"
order: 160
---

## Bài 1(175)

**Đề bài.** Với $$n$$ là số nguyên dương thì số $$A = 19 \cdot 2^{3n} + 17$$ là số nguyên tố hay hợp số? Vì sao?

**Lời giải.** Ta sẽ chứng minh $$A = 19 \cdot 2^{3n} + 17$$ là hợp số với mọi $$n \in \mathbb{N}^*$$.

- Nếu $$n = 2k$$ ($$k \in \mathbb{N}^*$$), ta có

$$\begin{aligned}
A &= 19 \cdot 2^{3n} + 17 = 19 \cdot 2^{3 \cdot 2k} + 17 = 19 \cdot 8^{2k} + 17 \\
&= 18 \cdot 8^{2k} + (1 + 63)^k + (18 - 1) \equiv 0 \pmod{3}.
\end{aligned}$$

Suy ra $$A = 19 \cdot 2^{3n} + 17 \,\vdots\, 3$$. Mà $$A > 3$$ nên $$A$$ là hợp số.

- Nếu $$n = 4k + 1$$ ($$k \in \mathbb{N}^*$$), ta có

$$\begin{aligned}
A &= 19 \cdot 2^{3n} + 17 = 19 \cdot 8^n + 17 = 19 \cdot 8^{4k+1} + 17 \\
&= 13 \cdot 8^{4k+1} + 6 \cdot 8 \cdot 64^{2k} + 17 = 13 \cdot 8^{4k+1} + 39 \cdot 64^{2k} + 9 \cdot (1 - 65)^{2k} + (13 + 4) \equiv 0 \pmod{13}.
\end{aligned}$$

Suy ra $$A \,\vdots\, 13$$. Mà $$A > 13$$ nên $$A$$ là hợp số.

- Nếu $$n = 4k + 3$$ ($$k \in \mathbb{N}^*$$), ta có

$$\begin{aligned}
A &= 19 \cdot 2^{3n} + 17 = 19 \cdot 8^n + 17 = 19 \cdot 8^{4k+3} + 17 \\
&= 15 \cdot 8^{4k+3} + 4 \cdot 8^3 \cdot 64^{2k} + 17 = 15 \cdot 8^{4k+3} + 4 \cdot 510 \cdot 64^{2k} + 4 \cdot 2 \cdot (1 - 65)^{2k} + (25 - 8) \equiv 0 \pmod{5}.
\end{aligned}$$

Suy ra $$A \,\vdots\, 5$$. Mà $$A > 5$$ nên $$A$$ là hợp số.

Vậy $$A = 19 \cdot 2^{3n} + 17$$ là hợp số với mọi $$n \in \mathbb{N}$$.

**Nhận xét.** Đây là một bài toán khó về số nguyên tố và hợp số, cần phải áp dụng các kiến thức về đồng dư. Các bạn sau có lời giải tốt: *Tạ Kim Nam Tuấn*, 6A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Vũ Tuấn Nghĩa*, *Lê Đức Chính*, 7B, THCS Nhữ Bá Sỹ, Hoằng Hóa; *Đỗ Lê Trung*, 7A4, THCS Quang Trung; *Hà Minh Hiếu*, 8E, THCS Trần Mai Ninh, TP. Thanh Hóa, **Thanh Hóa**; *Nguyễn Văn Bảo Châu*, 6/5, THCS Nguyễn Khuyến, **Đà Nẵng**; *Nguyễn Dương Việt Nga*, 7A1, THCS Bắc Kạn, TP. Bắc Kạn, **Bắc Kạn**; *Phùng Huyền Ngọc*, 6A2, THCS Trưng Vương, Mê Linh, **Hà Nội**; *Lưu Bảo Phúc*, *Trần Thiên Ngân*, 7A, THCS Cao Xuân Huy, Diễn Châu, **Nghệ An**; *Hà Quang Tùng*, *Trần Đức Ngọc*, *Trần Quang Đạt*, *Quách Thạch Thảo*, 7A3, THCS Lâm Thao, Lâm Thao; *Nguyễn Ngọc Linh Chi*, *Lương Minh Hiếu*, *Hán Vũ Long*, 7C; *Đinh Gia Huy*, *Nguyễn Bá Hoàng*, 7E, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**.

*Phùng Kim Dung*

## Bài 2(175)

**Đề bài.** Cho tam giác $$ABC$$ với các đường phân giác $$AD$$ và $$BE$$. Biết

$$\frac{\widehat{EDC}}{\widehat{ADE}} = \frac{\widehat{DEC}}{\widehat{BED}}.$$

Chứng minh rằng $$ABC$$ là tam giác cân.

**Lời giải.** *(Theo bạn Tạ Kim Nam Tuấn, 6A2, THCS Yên Lạc, Yên Lạc, Vĩnh Phúc).*

<figure class="ttt-figure">
  <img src="/public/ttt/178/figures/16-ket-qua-giai-toan-qua-thu-175-fig1.svg" alt="Hình vẽ minh họa Bài 2(175)">
  <figcaption>Hình minh họa Bài 2(175).</figcaption>
</figure>

Đặt $$\widehat{ABC} = 2\alpha;\; \widehat{BAC} = 2\beta$$. Gọi $$I$$ là giao điểm của $$AD$$ và $$BE$$, $$H$$ là giao điểm của $$CI$$ và $$DE$$. Kẻ đường phân giác $$DJ$$ của $$\widehat{HDC}$$ ($$J \in HC$$). Ta có

$$\frac{\widehat{EDC}}{\widehat{ADE}} = \frac{\widehat{DEC}}{\widehat{BED}} = \frac{\widehat{EDC} + \widehat{DEC}}{\widehat{ADE} + \widehat{BED}} = \frac{2\alpha + 2\beta}{\alpha + \beta} = 2.$$

Suy ra $$\widehat{EDC} = 2\widehat{ADE};\; \widehat{DEC} = 2\widehat{BED}$$.

Ta thấy $$EJ$$ là tia phân giác của $$\widehat{DEC}$$, $$DJ$$ là tia phân giác của $$\widehat{EDC}$$ nên

$$\widehat{BED} = \widehat{DEJ} = \widehat{JEC};\; \widehat{ADE} = \widehat{EDJ} = \widehat{JDC}.$$

Suy ra $$\triangle DIE = \triangle DJE$$ (g.c.g).

Do đó $$DI = DJ$$ và $$EI = EJ$$.

Từ đó suy ra $$DE$$ là đường trung trực của $$IJ$$.

Do đó $$CH \perp DE$$.

Suy ra tam giác $$CDE$$ cân tại $$C$$.

Do đó $$\widehat{CDE} = \widehat{DEC} \Rightarrow \beta + 2\alpha = \alpha + 2\beta \Rightarrow \alpha = \beta \Rightarrow \widehat{ABC} = \widehat{BAC}$$.

Suy ra tam giác $$ABC$$ cân tại $$C$$.

**Nhận xét.** Ngoài bạn Tuấn, bạn *Phùng Đăng Dương*, 7C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ** có lời giải đúng được khen kì này.

*HỒ QUANG VINH*

### Bài 3(175)

**Đề bài.** Giải phương trình

$$
13\sqrt{x^2 - x^4} + 9\sqrt{x^2 + x^4} = 16.
$$

**Lời giải.** ĐKXĐ: $$x^2 - x^4 \ge 0 \Leftrightarrow \lvert x \rvert \le 1 \Leftrightarrow -1 \le x \le 1$$.

Áp dụng bất đẳng thức AM-GM, ta có

$$
\sqrt{x^2 - x^4} = \frac{1}{2} \cdot \sqrt{x^2(4 - 4x^2)} \le \frac{x^2 + (4 - 4x^2)}{4} = \frac{4 - 3x^2}{4}. \quad (1)
$$

$$
3\sqrt{x^2 + x^4} = \frac{1}{2} \cdot \sqrt{9x^2(4 + 4x^2)} \le \frac{9x^2 + (4 + 4x^2)}{4} = \frac{13x^2 + 4}{4}. \quad (2)
$$

Từ (1) và (2) suy ra

$$
13\sqrt{x^2 - x^4} + 9\sqrt{x^2 + x^4} \le \frac{13}{4}(4 - 3x^2) + \frac{3}{4}(13x^2 + 4) = 16.
$$

Đẳng thức xảy ra khi

$$
\begin{cases}
x^2 = 4 - 4x^2 \\
9x^2 = 4 + 4x^2
\end{cases}
\Leftrightarrow x^2 = \frac{4}{5} \Leftrightarrow x = \pm \frac{2}{\sqrt{5}} \quad (\text{thỏa mãn ĐKXĐ}).
$$

Vậy phương trình có tập nghiệm là $$S = \left\{\pm \frac{2}{\sqrt{5}}\right\}$$.

**Nhận xét.** Điều then chốt của bài toán là sử dụng bất đẳng thức AM-GM hoặc bất đẳng thức Bunhiacốpxki để chứng minh $$13\sqrt{x^2 - x^4} + 9\sqrt{x^2 + x^4} \le 16$$. Một số bạn viết là $$x^2 = \frac{4}{5} \Rightarrow x = \frac{2}{\sqrt{5}}$$ dẫn đến thiếu nghiệm.

Các bạn sau có bài giải tốt: *Đỗ Lê Trung*, 7A4, THCS Quang Trung, TP. Thanh Hóa, **Thanh Hóa**; *Nguyễn Thị Quỳnh Chi*, 8A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Đào Nhân Độ*, *Nguyễn Công Hùng*, *Nguyễn Công Hải*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Huy Hoàng*, 8B, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**.

*NGUYỄN ANH DŨNG*

### Bài 4(175)

**Đề bài.** Cho các số thực dương $$a, b, c$$ thỏa mãn $$abc = 1$$. Chứng minh rằng

$$
\frac{a^2}{b} + \frac{b^2}{c} + \frac{c^2}{a} \ge \frac{a}{b} + \frac{b}{c} + \frac{c}{a}.
$$

**Lời giải.** Vì $$abc = 1$$ nên áp dụng bất đẳng thức AM-GM ta được

$$
\frac{a^2}{b} + \frac{a^2}{b} + \frac{a^2}{b} + \frac{c}{a} \ge 4\sqrt[4]{\frac{a^5 c}{b^3}} = 4\sqrt[4]{\frac{a^5 bc}{b^4}} = 4 \cdot \frac{a}{b}.
$$

Suy ra $$3 \cdot \frac{a^2}{b} \ge 4 \cdot \frac{a}{b} - \frac{c}{a}$$.

Chứng minh tương tự ta được

$$
3 \cdot \frac{b^2}{c} \ge 4 \cdot \frac{b}{c} - \frac{a}{b} \quad \text{và} \quad 3 \cdot \frac{c^2}{a} \ge 4 \cdot \frac{c}{a} - \frac{b}{c}.
$$

Từ các bất đẳng thức trên suy ra

$$
3\left(\frac{a^2}{b} + \frac{b^2}{c} + \frac{c^2}{a}\right) \ge 3\left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right) \Rightarrow \frac{a^2}{b} + \frac{b^2}{c} + \frac{c^2}{a} \ge \frac{a}{b} + \frac{b}{c} + \frac{c}{a}.
$$

Đẳng thức xảy ra khi $$a = b = c = 1$$.

**Nhận xét.** Có nhiều bạn tham gia giải bài. Các bạn sau có lời giải tốt: *Trần Quang Tài*, *Vũ Tiến Hải*, *Nguyễn Mạnh Kiên*, 9A1, THCS Yên Phong; *Đào Tuấn Linh*, *Nguyễn Trường An*, 9A1, THCS Thị Trấn Chờ, Yên Phong, **Bắc Ninh**; *Đào Nhân Độ*, *Nguyễn Công Hải*, 8A3, *Triệu Hồng Ngọc*, *Nguyễn Đức Tân*, *Nguyễn Đăng Khoa*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Đặng Phương Nam*, 9E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Phạm Bá Hùng*, 9A6, THCS Trần Phú, Phủ Lý, **Hà Nam**; *Nguyễn Việt Anh*, 8D, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**; *Nguyễn Thị Linh Đan*, 9D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Ngô Bảo An*, 9A0, THCS Nguyễn Trường Tộ, Đống Đa, **Hà Nội**.

*CAO VĂN DŨNG*

### Bài 5(175)

**Đề bài.** Xét $$n$$ điểm trên mặt phẳng sao cho các điểm đó không cùng nằm trên một đường thẳng và cứ 3 điểm bất kì không thẳng hàng trong các điểm đó lập thành một tam giác vuông. Hỏi số nguyên dương $$n$$ lớn nhất thỏa mãn điều kiện trên là bao nhiêu?

**Lời giải.**

- **TH1.** $$n = 3$$ thì tồn tại hệ điểm như hình vẽ sau:

<figure class="ttt-figure">
  <img src="/public/ttt/178/figures/cont-19-fig1.svg" alt="Tam giác vuông ABC cho trường hợp n = 3">
  <figcaption>Hình minh họa TH1 (\(n = 3\)): Tam giác vuông \(ABC\).</figcaption>
</figure>

- **TH2.** $$n = 4$$ thì tồn tại hệ điểm như hai hình vẽ sau:

<figure class="ttt-figure">
  <img src="/public/ttt/178/figures/cont-19-fig2.svg" alt="Hai cấu hình cho trường hợp n = 4: tam giác vuông với đường cao AD và hình vuông ABCD">
  <figcaption>Hình minh họa TH2 (\(n = 4\)): Tam giác vuông \(ABC\) có đường cao \(AD\) và hình vuông \(ABCD\).</figcaption>
</figure>

- **TH3.** $$n \ge 5$$. Ta chọn 2 điểm $$A, B$$ sao cho $$AB$$ là khoảng cách lớn nhất trong số các khoảng cách giữa hai điểm của hệ điểm đó. Nếu một điểm không nằm trên đường thẳng $$AB$$ thì nằm trên đường tròn đường kính $$AB$$. (1)

<figure class="ttt-figure">
  <img src="/public/ttt/178/figures/cont-19-fig3.svg" alt="Đường tròn đường kính AB chứa C, E và điểm D trên AB">
  <figcaption>Hình minh họa TH3: Đường tròn đường kính \(AB\) với \(C, E\) trên đường tròn và \(D \in AB\).</figcaption>
</figure>

Vì $$n$$ điểm đã cho không cùng nằm trên một đường thẳng nên phải tồn tại một điểm $$C$$ nằm ngoài đường thẳng $$AB$$ và theo (1) thì $$C$$ nằm trên đường tròn đường kính $$AB$$. Nếu có một điểm trong các điểm còn lại chẳng hạn điểm $$D$$ nằm trên đoạn $$AB$$ thì từ tam giác $$ACD$$ vuông ta có $$CD \perp AB$$.

Giả sử $$E$$ là một điểm trong các điểm còn lại thì $$E$$ không nằm trên đoạn $$AB$$, tức là $$E$$ thuộc đường tròn đường kính $$AB$$. Do $$E$$ khác $$C$$ và tam giác $$ADE$$ vuông nên $$ED \perp AB$$, từ đó $$C, D, E$$ thẳng hàng. Vì tam giác $$ACE$$ vuông nên $$CE$$ cũng là đường kính của đường tròn đường kính $$AB$$ và $$CE \perp AB$$. Do đó tứ giác $$BEAC$$ là hình vuông. Khi $$n = 5$$ ta có hệ điểm tạo thành 4 đỉnh hình vuông và tâm của hình vuông đó.

<figure class="ttt-figure">
  <img src="/public/ttt/178/figures/cont-19-fig4.svg" alt="Hình vuông BEAC với tâm D là giao điểm hai đường chéo">
  <figcaption>Hình minh họa cấu hình \(n = 5\): Hình vuông \(BEAC\) và tâm \(D\).</figcaption>
</figure>

Với $$n \ge 6$$, gọi $$F$$ là một điểm trong các điểm còn lại thì làm tương tự như trên ta được $$F$$ trùng với $$C, E$$ hoặc $$D$$ (loại). Do đó $$n \ge 6$$ không thỏa mãn.

Vậy giá trị lớn nhất của $$n$$ là 5.

**Nhận xét.** Đây là bài toán hay về cực trị tổ hợp, nhiều bạn đã có lời giải sai, nhiều bạn ra đáp án là $$n = 4$$. Chỉ có một bạn có lời giải đúng: *Nguyễn Huy Hoàng*, 9A, THCS Nguyễn Hiền, Nam Trực, **Nam Định**.

*TRỊNH HOÀI DƯƠNG*

### Bài 6(175)

**Đề bài.** Cho đường tròn $$(O)$$ với $$BC$$ là một dây không phải là đường kính. Xét điểm $$A$$ trên cung lớn $$BC$$ của đường tròn $$(O)$$ sao cho $$ABC$$ là tam giác nhọn. Gọi $$H$$ là trực tâm của tam giác $$ABC$$. Đường trung trực của $$AH$$ cắt $$AB, AC$$ theo thứ tự tại $$M$$ và $$N$$. Chứng minh rằng số đo $$\widehat{MON}$$ không đổi khi điểm $$A$$ di động trên cung lớn $$BC$$ của đường tròn $$(O)$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/178/figures/cont-19-fig5.svg" alt="Đường tròn (O) ngoại tiếp tam giác nhọn ABC, trực tâm H, đường trung trực MN của AH">
  <figcaption>Hình minh họa Bài 6(175): Đường tròn \((O)\) ngoại tiếp \(\triangle ABC\), trực tâm \(H\) và đường trung trực \(MN\) của \(AH\).</figcaption>
</figure>

Vì $$MN$$ là đường trung trực của $$AH$$ và $$H$$ là trực tâm của tam giác $$ABC$$ nên $$MN \perp AH$$; $$AH \perp BC$$.

Do đó $$MN \parallel BC$$.

Từ đó, kết hợp với $$MN$$ là đường trung trực của $$AH$$ và $$O$$ là tâm đường tròn ngoại tiếp tam giác $$ABC$$, suy ra

$$
\widehat{AMH} = 2\widehat{AMN} = 2\widehat{ABC} = \widehat{AOC}; \qquad \frac{MA}{MH} = 1 = \frac{OA}{OC}.
$$

Do đó $$\triangle AMH \backsim \triangle AOC$$. Suy ra $$\triangle AMO \backsim \triangle AHC$$.

Vì $$CH \perp AB$$ nên $$\widehat{AOM} = \widehat{ACH} = 90^\circ - \widehat{BAC}$$. (1)

Chứng minh tương tự ta được

$$
\widehat{AON} = \widehat{ABH} = 90^\circ - \widehat{BAC}. \quad (2)
$$

Từ (1), (2) và do $$\triangle ABC$$ nhọn suy ra

$$
\widehat{MON} = \widehat{AOM} + \widehat{AON} = 2(90^\circ - \widehat{BAC}) = 180^\circ - 2\widehat{BAC} \quad (\text{không đổi}).
$$

**Nhận xét.** Chỉ có bạn *Nguyễn Đăng Khoa*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ** có lời giải đúng.

*NGUYỄN MINH HÀ*

**MỚI:** Các bạn chú ý đón đọc quy chế **Cuộc thi đặc biệt nhân 15 năm Toán Tuổi thơ 2** và đề thi trong số 179. *(TTT)*
