---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 176+177)"
slug: "ket-qua-giai-toan-qua-thu-176-177"
section: "Kết quả Giải toán qua thư"
author: "Phùng Kim Dung"
issue: "179"
month: 1
year: 2018
pages: "16"
magazine_pages: "16"
order: 160
lang: vi
permalink: /ttt/179/ket-qua-giai-toan-qua-thu-176-177/
---

### Bài 1(176+177)

Tìm số có ba chữ số $$\overline{abc}$$ thỏa mãn $$\overline{abc} = \dfrac{\overline{bca} + \overline{cab}}{2}$$, biết rằng $$a, b, c$$ là các chữ số khác nhau và khác 0.

**Lời giải.** Ta có $$0 < a, b, c \le 9$$.

Theo giả thiết ta có

$$\overline{abc} = \frac{\overline{bca} + \overline{cab}}{2} \Leftrightarrow 100a + 10b + c = \frac{100b + 10c + a + 100c + 10a + b}{2}$$

$$\Leftrightarrow 189a = 81b + 108c \Leftrightarrow 7a = 3b + 4c$$

$$\Leftrightarrow 7(a - b) = 4(c - b) \Rightarrow 4(c - b) \vdots 7 \Rightarrow c - b \vdots 7$$

(Vì $$(4, 7) = 1$$).

Mặt khác $$0 \le b, c \le 9$$ nên $$-9 \le c - b \le 9$$.

$$\Rightarrow (c - b) \in \{-7; 0; 7\}.$$

Ta xét các trường hợp sau:

- **TH1:** $$c - b = -7 \Leftrightarrow b = c + 7 \le 9 \Rightarrow c \in \{1; 2\}$$.
  - Với $$c = 1$$ thì $$b = 8$$ và $$a = 4$$, ta có số $$\overline{abc} = 481$$.
  - Với $$c = 2$$ thì $$b = 9$$ và $$a = 5$$, ta có số $$\overline{abc} = 592$$.
- **TH2:** $$c - b = 0 \Leftrightarrow c = b$$ (loại).
- **TH3:** $$c - b = 7 \Leftrightarrow c = b + 7 \Rightarrow b \in \{1; 2\}$$.

Tương tự như TH1 ta tìm được các số 581 và 692.

Vậy các số cần tìm là 481; 592; 581; 692.

**Nhận xét.** Có nhiều bạn đã tham gia giải và các bạn sau có lời giải chính xác, chặt chẽ: *Trịnh Đức Tuấn*, 7A, THCS Nguyễn Chích, Đông Sơn; *Nguyễn Quang Đức*, 7B, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**; *Nguyễn Văn Bảo Châu*, 6/5, THCS Nguyễn Khuyến, **Đà Nẵng**; *Lương Minh Hiếu*, 7C, THCS Văn Lang, TP. Việt Trì; *Vũ Hồng Phúc*, 7G, THCS Hùng Vương, TX. Phú Thọ, **Phú Thọ**; *Trần Thiên Ngân*, 7A, THCS Cao Xuân Huy, Diễn Châu, **Nghệ An**; *Nguyễn Viết Vương*, 6A; *Nguyễn Tuấn Linh*, 6C, THCS Vũ Kiệt, Thuận Thành; *Ngô Gia Đức*, 7A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**.

**PHÙNG KIM DUNG**

### Bài 2(176+177)

Cho tam giác $$ABC$$ cân tại $$A$$ có $$\widehat{A} < 60^\circ$$. Giả sử $$M$$ là điểm nằm trong tam giác thỏa mãn $$\widehat{MAC} = \widehat{MBA} = \widehat{MCB}$$. Chứng minh rằng $$MB < MC$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/179/figures/ket-qua-giai-toan-qua-thu-176-177-fig1.svg" alt="Tam giác cân ABC với điểm M bên trong và tia Ax dựng điểm D sao cho AD = AM">
  <figcaption>Hình vẽ lời giải bài 2(176+177)</figcaption>
</figure>

Về phía ngoài $$\triangle ABC$$, kẻ tia $$Ax$$ sao cho $$\widehat{CAx} = \widehat{BAM}$$. Trên tia $$Ax$$ lấy điểm $$D$$ sao cho $$AD = AM$$. Khi đó $$\triangle AMB = \triangle ADC$$ (c.g.c).

Suy ra $$\widehat{ADC} = \widehat{AMB}$$. $$(1)$$

Mặt khác $$\widehat{MCB} = \widehat{MBA}$$ nên $$\widehat{MCA} = \widehat{MBC}$$.

Mà $$\widehat{MAC} = \widehat{MCB}$$.

Suy ra $$\widehat{BMC} = \widehat{AMC} = 180^\circ - \widehat{ABC} < 120^\circ$$ (vì $$\widehat{ABC} > 60^\circ$$).

Do đó $$\widehat{AMB} > 120^\circ > \widehat{AMC}$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$\widehat{ADC} > \widehat{AMC}$$.

Ta lại có $$\widehat{ADM} = \widehat{AMD}$$ nên $$\widehat{MDC} > \widehat{DMC}$$.

Suy ra $$MC > CD$$, từ đó $$MC > MB$$. *(Còn tiếp trang 17)*

**Nhận xét.** Các bạn sau có lời giải tốt: *Lương Minh Hiếu*, 7C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Nguyễn Văn Huấn*, *Nghiêm Xuân Bắc*, 7A5, THCS Thị trấn Chờ, Yên Phong, **Bắc Ninh**; *Nguyễn Tuấn Dương*, 7B5, THCS Chu Văn An, Ngô Quyền, **Hải Phòng**; *Trịnh Đức Tuấn*, 7A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**; *Nguyễn Huỳnh Ngọc Anh*, 7H, THCS Nguyễn Chí Thanh, Đông Hòa, **Phú Yên**.

*HỒ QUANG VINH*

**Bài 3(176+177).** Cho 2017 số $$a_1, a_2, a_3, \dots, a_{2017}$$ thỏa mãn

$$\begin{cases} a_1 + 4a_2 + 9a_3 + \dots + 2017^2 a_{2017} = 1 \\ 4a_1 + 9a_2 + 16a_3 + \dots + 2018^2 a_{2017} = 12 \\ 9a_1 + 16a_2 + 25a_3 + \dots + 2019^2 a_{2017} = 123. \end{cases}$$

Tính $$M = 16a_1 + 25a_2 + 36a_3 + \dots + 2020^2 a_{2017}$$.

*Lời giải.* Đặt

$$S_1 = a_1 + 4a_2 + 9a_3 + \dots + 2017^2 a_{2017} = 1;$$

$$S_2 = 4a_1 + 9a_2 + 16a_3 + \dots + 2018^2 a_{2017} = 12;$$

$$S_3 = 9a_1 + 16a_2 + 25a_3 + \dots + 2019^2 a_{2017} = 123.$$

Ta thấy mỗi hệ số của $$a_n$$ ($$n = 1, 2, 3, \dots, 2017$$) trong $$S_1, S_2, S_3$$ và $$M$$ tương ứng là $$n^2, (n+1)^2, (n+2)^2, (n+3)^2$$.

Ta lại có

$$(n+3)^2 = 3(n^2 + 4n + 4) - 3(n^2 + 2n + 1) + n^2$$

$$\Rightarrow (n+3)^2 = 3(n+2)^2 - 3(n+1)^2 + n^2.$$

Do đó với mỗi $$n$$, ta có

$$(n+3)^2 a_n = 3(n+2)^2 a_n - 3(n+1)^2 a_n + n^2 a_n.$$

Viết hệ thức trên với $$n = 1, 2, 3, \dots, 2017$$ rồi cộng theo vế các đẳng thức đó ta được

$$M = 3S_3 - 3S_2 + S_1 = 3 \cdot 123 - 3 \cdot 12 + 1 = 334.$$

Vậy $$M = 334$$.

**Nhận xét.** Các bạn sau đây có bài giải tốt: *Lê Minh Quỳnh Anh*, 8E, THCS Trần Mai Ninh, TP. Thanh Hóa, **Thanh Hóa**; *Nguyễn Công Hùng*, 8A3, *Nguyễn Đức Tân*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Thị Quỳnh Chi*, 8A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Lê Văn Mạnh*, 8D; *Lê Đình Tú*, 9D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Nguyễn Thị Kiều Trang*, *Nguyễn Phương Linh*, 9A, THCS Nguyễn Hiền, Nam Trực, **Nam Định**; *Nguyễn Thu Hiền*, 8A3, THCS Thị trấn Kỳ Sơn, Kỳ Sơn, **Hòa Bình**.

*NGUYỄN ANH DŨNG*

**Bài 4(176+177).** Cho các số thực dương $$a, b, c$$ thỏa mãn $$a^2 + b^2 + c^2 = 12$$. Chứng minh rằng

$$\frac{a+b}{4+bc} + \frac{b+c}{4+ca} + \frac{c+a}{4+ab} \ge \frac{3}{2}. \quad (1)$$

*Lời giải.* Ta phải chứng minh

$$P = \frac{4(a+b)}{4+bc} + \frac{4(b+c)}{4+ca} + \frac{4(c+a)}{4+ab} \ge 6.$$

Áp dụng bất đẳng thức AM-GM, ta có

$$\frac{4(a+b)}{4+bc} = a + b - \frac{bc(a+b)}{4+bc} \ge a + b - \frac{1}{4}\sqrt{bc}(a+b).$$

Chứng minh tương tự rồi cộng theo vế các bất đẳng thức nhận được ta có

$$P \ge 2(a+b+c) - \frac{1}{4}\left[a\sqrt{bc} + b\sqrt{ca} + c\sqrt{ab} + a\sqrt{ab} + b\sqrt{bc} + c\sqrt{ca}\right].$$

Áp dụng bất đẳng thức AM-GM ta có

$$a\sqrt{bc} + b\sqrt{ca} + c\sqrt{ab} \le \frac{a(b+c)}{2} + \frac{b(c+a)}{2} + \frac{c(a+b)}{2} = ab + bc + ca.$$

Áp dụng bất đẳng thức Bunhiacốpxki ta có

$$a\sqrt{ab} + b\sqrt{bc} + c\sqrt{ca} \le \sqrt{(a^2+b^2+c^2)(ab+bc+ca)} = \sqrt{12(ab+bc+ca)}.$$

Do đó

$$P \ge 2(a+b+c) - \frac{1}{4}\left[ab + bc + ca + \sqrt{12(ab+bc+ca)}\right] = Q.$$

Đặt $$t = \sqrt{12(ab+bc+ca)}$$ với $$0 < t \le 12$$ và

$$a + b + c = \sqrt{a^2 + b^2 + c^2 + 2(ab+bc+ca)} = \sqrt{12 + \frac{t^2}{6}}.$$

Khi đó $$Q = 2\sqrt{12 + \frac{t^2}{6}} - \frac{1}{4}\left(\frac{t^2}{12} + t\right)$$. Ta sẽ chứng minh $$Q \ge 6$$. Thật vậy,

$$Q \ge 6 \Leftrightarrow 2\sqrt{12 + \frac{t^2}{6}} - \frac{1}{4}\left(\frac{t^2}{12} + t\right) \ge 6 \Leftrightarrow 2\sqrt{12 + \frac{t^2}{6}} \ge \frac{1}{4}\left(\frac{t^2}{12} + t\right) + 6$$

$$\Leftrightarrow t^4 + 24t^3 - 816t^2 + 6912t - 27648 \le 0$$

$$\Leftrightarrow (t - 12)(t^3 + 36t^2 - 384t + 2304) \le 0 \quad \text{(luôn đúng)}.$$

Suy ra đpcm.

Đẳng thức xảy ra khi $$t = 12$$ hay $$a = b = c = 2$$.

**Nhận xét:** Đây là bài toán khó nên không có bạn nào có lời giải đúng.

*CAO VĂN DŨNG*

**Bài 5(176+177).** Cho một phong sôcôla kích thước $$6 \times 6$$ ô vuông. Tính xem phong sôcôla đó có thể bẻ thành tối đa bao nhiêu thanh có kích thước $$1 \times 4$$ ô vuông?

*Lời giải.* Ta tô màu phong sôcôla như hình 1.

<figure class="ttt-figure">
  <img src="/public/ttt/179/figures/cont-19-fig1.svg" alt="Hình 1, Hình 2, Hình 3 minh họa bài toán phong sôcôla 6x6">
  <figcaption>Hình 1 (tô màu), Hình 2 (cách bẻ 8 thanh \(1 \times 4\)) và Hình 3 (đánh số).</figcaption>
</figure>

Ta thấy mỗi thỏi có kích thước $$1 \times 4$$ đều có chứa duy nhất một ô vuông tô màu. Do đó mỗi lần bẻ một thỏi sôcôla $$1 \times 4$$ là ta đã xóa đi đúng một ô vuông tô màu khỏi phong sôcôla ban đầu. Vì chỉ có 8 ô vuông tô màu, nên số thỏi có thể bẻ được không thể vượt quá 8.

Ta chứng minh 8 là số tối đa khi bẻ phong sôcôla bằng cách chỉ ra một cách bẻ như hình 2.

Vậy ta có thể bẻ tối đa là 8 thỏi sôcôla.

**Nhận xét.** Có nhiều bạn tham gia giải bài, tuy nhiên một số lời giải có lập luận không chặt chẽ. Chẳng hạn có bạn lập luận rằng hình vuông tạo bởi các thỏi kích thước $$1 \times 4$$ chỉ có kích thước $$2k \times 2k$$ là sai.

Ngoài cách tô màu trên, ta có thể lập luận không bẻ được 9 thanh bằng cách đánh số như hình 3. Mỗi thỏi kích thước $$1 \times 4$$ đều có tổng các số ở các ô là 6. Nếu có thể bẻ ra 9 thỏi từ phong sôcôla thì tổng các số ở trên phong sôcôla này tối thiểu phải bằng 54, nhưng theo cách đánh số trên thì tổng các số ở trên phong sôcôla chỉ bằng 52. Vậy số thỏi có thể bẻ được không vượt quá 8.

Các bạn sau có lời giải đúng: *Phùng Quốc Lâm*, 9E, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Đặng Ngọc Linh*, 6A1; *Phạm Đức Trí*, 6A2, THCS Giảng Võ, Ba Đình, **Hà Nội**; *Nguyễn Huy Hoàng*, 9A, THCS Nguyễn Hiền, Nam Trực, **Nam Định**; *Nguyễn Công Hải*, *Vũ Minh Khải*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**.

*TRỊNH HOÀI DƯƠNG*

**Bài 6(176+177).** Cho đường tròn $$(O)$$ và dây $$BC$$ không là đường kính. Xét $$A$$ là điểm nằm trên cung lớn $$\widehat{BC}$$ và $$AB \ne AC$$. Trên đường trung trực của $$AC$$ lấy điểm $$E$$ sao cho $$AE \perp AB$$. Trên đường trung trực của $$AB$$ lấy điểm $$F$$ sao cho $$AF \perp AC$$. Tiếp tuyến tại $$O$$ của đường tròn ngoại tiếp tam giác $$OEF$$ cắt đường trung trực của $$OA$$ tại $$T$$. Chứng minh rằng $$T$$ luôn nằm trên một đường thẳng cố định khi $$A$$ di chuyển trên cung lớn $$\widehat{BC}$$ và $$AB \ne AC$$.

*Lời giải.* **Bổ đề.** Cho tam giác $$ABC$$, $$(O)$$ là đường tròn ngoại tiếp, $$I$$ là tâm đường tròn nội tiếp, $$M$$ là trung điểm cung $$\widehat{BC}$$ không chứa $$A$$ của $$(O)$$. Khi đó $$MB = MC = MI$$.

*Bạn đọc tự chứng minh bổ đề.*

*Trở lại bài toán.*

Gọi $$M$$ là trung điểm của $$AO$$; $$E, F$$ theo thứ tự là trung điểm của $$OP, OQ$$; $$R$$ là giao điểm của $$BQ$$ và $$CP$$; $$(S), (K)$$ theo thứ tự là đường tròn ngoại tiếp tam giác $$OBC$$ và tam giác $$PQR$$; $$L$$ là giao điểm thứ hai của $$(S)$$ và $$(K)$$; $$N$$ là giao điểm thứ hai của $$LA$$ và $$(K)$$; $$W$$ là trung điểm của $$ON$$.

<figure class="ttt-figure">
  <img src="/public/ttt/179/figures/cont-19-fig2.svg" alt="Hình vẽ minh họa Bài 6(176+177)">
  <figcaption>Hình vẽ minh họa lời giải Bài 6(176+177).</figcaption>
</figure>

Dễ thấy $$AP \parallel ME$$, $$AQ \parallel MF$$ và $$A, P, Q$$ thẳng hàng.

Từ đó, chú ý rằng $$AEOF$$ là hình bình hành, suy ra $$A$$ là trung điểm của $$PQ$$. Do đó

$$\widehat{OBR} + \widehat{OCR} = 180^\circ - \widehat{OBQ} + 180^\circ - \widehat{OCP}$$

$$= 360^\circ - (\widehat{OAQ} + \widehat{OAP}) = 360^\circ - 180^\circ = 180^\circ.$$

Vậy $$R$$ thuộc $$(S)$$. (1)

Mà $$OB = OC$$, suy ra $$\widehat{QRO} = \widehat{BRO} = \widehat{CRO} = \widehat{PRO}$$.

Mặt khác $$\widehat{PQO} = \widehat{AQO} = \widehat{BQO} = \widehat{RQO}$$; $$\widehat{QPO} = \widehat{APO} = \widehat{CPO} = \widehat{RPO}$$.

Suy ra $$O$$ là tâm đường tròn nội tiếp $$\triangle PQR$$. (2)

Dễ thấy $$\widehat{LBR} = \widehat{LCR}$$; $$\widehat{LQR} = \widehat{LPR}$$.

Do đó $$\widehat{LBQ} = \widehat{LCP}$$; $$\widehat{LQB} = \widehat{LPC}$$.

Kết hợp với $$BQ = AQ = AP = CP$$, suy ra $$\triangle LBQ = \triangle LCP$$.

Do đó $$LQ = LP, LB = LC$$.

Kết hợp với $$AQ = AP, OB = OC$$, suy ra $$N$$ là trung điểm cung $$\widehat{PQ}$$ không chứa $$L$$ của $$(K)$$. (3)

$$S$$ là trung điểm của $$OL$$ và $$\widehat{LCO} = 90^\circ$$. (4)

Từ (2) và (3), theo bổ đề trên, suy ra $$N$$ là tâm đường tròn ngoại tiếp tam giác $$OPQ$$.

Từ đó, chú ý rằng $$E, F, W$$ theo thứ tự là trung điểm của $$OP, OQ, ON$$ mà $$NP = NQ = NO$$, suy ra $$WE = WF = WO$$.

Nói cách khác $$W$$ là tâm đường tròn ngoại tiếp tam giác $$OEF$$.

*(Tiếp theo ở trang 21)*

Chú ý rằng $$OT$$ tiếp xúc với đường tròn ngoại tiếp tam giác $$OEF$$, ta có $$OT \perp OW$$. (5)

Từ (1) và (4) chú ý rằng $$\widehat{OCP} = \widehat{OAP}$$ và $$\widehat{LAP} = 90^\circ$$, suy ra

$$\widehat{AON} = 180^\circ - \widehat{AOL} - \widehat{LOR} = 180^\circ - \widehat{AOL} - \widehat{LCR} = 180^\circ - \widehat{AOL} - (180^\circ - \widehat{LCO} - \widehat{OCP})$$

$$= 180^\circ - \widehat{AOL} - (180^\circ - 90^\circ - \widehat{OCP}) = 180^\circ - \widehat{AOL} - (90^\circ - \widehat{OAP}) = 180^\circ - \widehat{AOL} - \widehat{LAO} = \widehat{ALO}.$$

Do đó $$NO$$ tiếp xúc với đường tròn ngoại tiếp tam giác $$AOL$$. (6)

Từ (5) và (6) suy ra tâm đường tròn ngoại tiếp tam giác $$AOL$$ thuộc $$OT$$.

Kết hợp với $$OT = OA$$, suy ra $$T$$ là tâm đường tròn ngoại tiếp tam giác $$AOL$$. (7)

Từ (4) và (6) suy ra $$TS \perp OL$$.

Điều đó có nghĩa là $$T$$ thuộc đường thẳng cố định, qua $$S$$ vuông góc với $$OL$$.

**Nhận xét.** Không bạn nào có lời giải đúng bài toán này.

*NGUYỄN MINH HÀ*
