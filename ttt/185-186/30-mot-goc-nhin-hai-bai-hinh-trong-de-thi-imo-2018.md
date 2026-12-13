---
layout: ttt_article
title: "Một góc nhìn hai bài hình trong đề thi IMO 2018"
issue: "185-186"
section: "Nhìn ra thế giới"
author: "ThS. Nguyễn Bá Đang (Hà Nội)"
pages: "30-31"
order: 30
---

*Kì thi Olympic Toán học Quốc tế (International Mathematical Olympiad viết tắt là IMO) được tổ chức lần thứ nhất tại Romania có 7 nước tham gia (các nước Đông Âu), từ năm 1970 mở rộng thành kì thi toán quốc tế dành cho học sinh Trung học. Năm 2018 Romania là nước đăng cai tổ chức kì thi IMO lần thứ 59, có trên 100 nước tham dự, mỗi nước không quá 6 học sinh, đoàn Việt Nam đoạt một Huy chương Vàng, hai Huy chương Bạc, ba Huy chương Đồng.*

*Tôi muốn giới thiệu hai bài hình phẳng mà học sinh lớp 9 với học lực khá làm được, bài 1 có gần 400 thí sinh giải được đầy đủ; bài 6 được coi là khó nên chỉ có 18 thí sinh làm trọn vẹn. Để giải bài 6 cần bổ sung thêm kiến thức về đường tròn Apollonius.*

### Bài 1

Cho tam giác nhọn $$ABC$$. Các điểm $$D$$ và $$E$$ lần lượt nằm trên các đoạn thẳng $$AB$$ và $$AC$$ thỏa mãn $$AD = AE$$. Đường trung trực của $$BD$$ cắt cung nhỏ $$AB$$ tại $$F$$, đường trung trực của $$CE$$ cắt cung nhỏ $$AC$$ tại $$G$$. Chứng minh rằng các đường thẳng $$DE$$ và $$FG$$ song song (hoặc cùng nằm trên một đường thẳng).

<figure class="ttt-figure">
<img src="/public/ttt/185-186/figures/30-mot-goc-nhin-hai-bai-hinh-trong-de-thi-imo-2018-fig1.svg" alt="Hình 1 minh họa Bài 1 đề thi IMO 2018 với tam giác ABC, các điểm D, E, F, G, P, Q trên đường tròn ngoại tiếp">
<figcaption>Hình 1: Các điểm \(P, E, D, Q\) cùng thuộc đường tròn tâm \(A\) bán kính \(AD\).</figcaption>
</figure>

**Lời giải.** Các đường thẳng $$FD, GE$$ cắt đường tròn ngoại tiếp tam giác $$ABC$$ thứ tự tại các điểm $$P$$ và $$Q$$ (*Hình 1*).

Vì $$F$$ nằm trên đường trung trực của $$BD$$ nên $$\widehat{FBD} = \widehat{FDB} = \widehat{ADP}$$.

Mà $$\widehat{ABF} = \widehat{APF}$$ (cùng chắn cung $$AF$$).

Suy ra $$\widehat{ADP} = \widehat{APF} = \widehat{APD}$$.

Do đó tam giác $$ADP$$ cân tại $$A$$, từ đó $$AP = AD$$.

Theo giả thiết thì $$AD = AE$$ nên $$P$$ thuộc đường tròn tâm $$A$$ bán kính $$AD$$. Chứng minh tương tự $$Q$$ thuộc đường tròn tâm $$A$$ bán kính $$AD$$.

Suy ra $$P, E, D, Q$$ cùng thuộc một đường tròn.

1. Nếu 3 điểm $$P, D, E$$ thẳng hàng thì $$E$$ trùng với $$P$$ (do $$\widehat{APD} = \widehat{ADP} = \widehat{AED}$$). Do đó $$E$$ trùng với $$C$$ và $$G$$ trùng với $$C$$, suy ra $$DE$$ và $$FG$$ cùng nằm trên một đường thẳng.
2. Tương tự, nếu ba điểm $$Q, D, E$$ thẳng hàng thì $$D, Q$$ trùng với $$B$$ nên $$DE$$ và $$FG$$ cùng nằm trên một đường thẳng.
3. Giả sử $$D, E, P, Q$$ không thẳng hàng thì $$\widehat{PDE} = \widehat{PQE} = \widehat{PQG} = \widehat{PFG}$$. Suy ra $$\widehat{PDE} = \widehat{PFG}$$, từ đó $$DE \parallel FG$$.

### Bài 2

Cho tứ giác $$ABCD$$ thỏa mãn $$AB \cdot CD = BC \cdot DA$$. Điểm $$X$$ nằm trong tứ giác $$ABCD$$ sao cho $$\widehat{XAB} = \widehat{XCD}$$ và $$\widehat{XBC} = \widehat{XDA}$$. Chứng minh rằng $$\widehat{BXA} + \widehat{DXC} = 180^\circ$$.

*Để giải bài này ta cần kiến thức bổ sung về đường tròn Apollonius (Hình 2).*

<figure class="ttt-figure">
<img src="/public/ttt/185-186/figures/30-mot-goc-nhin-hai-bai-hinh-trong-de-thi-imo-2018-fig2.svg" alt="Hình 2 minh họa đường tròn Apollonius đường kính IJ tâm O của đoạn thẳng AB và tiếp tuyến OM của đường tròn (MAB)">
<figcaption>Hình 2: Đường tròn Apollonius đường kính \(IJ\) tâm \(O\) với tính chất \(OM\) tiếp xúc với \((MAB)\).</figcaption>
</figure>

Cho đoạn thẳng $$AB = a$$ và $$k$$ là số thực cho trước ($$0 < k < 1$$).

Tập hợp những điểm $$M$$ thỏa mãn $$\frac{MA}{MB} = k$$ là đường tròn đường kính $$IJ$$, trong đó $$I, J$$ thứ tự là giao điểm của $$AB$$ với các đường phân giác trong và ngoài xuất phát từ $$M$$ của tam giác $$MAB$$, thỏa mãn $$\frac{IA}{IB} = \frac{JA}{JB} = \frac{MA}{MB} = k$$. Đường tròn này có tên là **đường tròn Apollonius**.

**Tính chất của đường tròn Apollonius:** Gọi $$O$$ là trung điểm của $$IJ$$ thì ta có $$OM$$ là tiếp tuyến của đường tròn $$(MAB)$$.

*Chứng minh.* Ta thấy điểm $$O$$ nằm ngoài đường tròn $$(MAB)$$ và có

$$\frac{MA}{MB} = \frac{IA}{IB} = \frac{JA}{JB} = \frac{IA + JA}{IB + JB} = \frac{IJ}{IJ + 2IB} = \frac{2OI}{2OB} = \frac{OM}{OB}.$$

Suy ra $$\triangle OMA \sim \triangle OBM$$. Do đó $$\widehat{OMA} = \widehat{MBA}$$.

Suy ra $$OM$$ là tiếp tuyến của đường tròn $$(MAB)$$.

Áp dụng đường tròn Apollonius ta vẽ được tứ giác $$ABCD$$ thỏa mãn các điều kiện của đề bài.

<figure class="ttt-figure">
<img src="/public/ttt/185-186/figures/30-mot-goc-nhin-hai-bai-hinh-trong-de-thi-imo-2018-fig3.svg" alt="Hình 3 minh họa Bài 2 đề thi IMO 2018 với tứ giác ABCD, điểm X, giao điểm M trên BD và tâm O của đường tròn Apollonius">
<figcaption>Hình 3: Giao điểm \(M\) của hai đường tròn \((XAB)\) và \((XCD)\) nằm trên \(BD\).</figcaption>
</figure>

**Lời giải.** Giả sử $$X$$ là điểm nằm trong tứ giác $$ABCD$$ thỏa mãn $$\widehat{XAB} = \widehat{XCD}$$, $$\widehat{XBC} = \widehat{XDA}$$.

Gọi $$M$$ là giao điểm của các đường tròn $$(XAB)$$ và $$(XCD)$$. Ta có $$ABXM$$ và $$DMXC$$ là các tứ giác nội tiếp (*Hình 3*).

Suy ra $$\widehat{XMB} = \widehat{XAB} = \widehat{XCD} = 180^\circ - \widehat{XMD}$$.

Do đó $$\widehat{XMB} + \widehat{XMD} = 180^\circ$$. Suy ra $$D, M, B$$ thẳng hàng.

*(Xét tương tự khi $$ABMX$$ và $$DXMC$$ là các tứ giác nội tiếp. Khi hai đường tròn $$(XAB)$$ và $$(XCD)$$ tiếp xúc nhau tại $$X$$ thì từ $$\widehat{XAB} = \widehat{XCD}$$, xét hai góc đỉnh $$X$$ tạo bởi tiếp tuyến và dây cung $$XB, XD$$ suy ra $$D, X, B$$ thẳng hàng).*

Theo giả thiết $$AB \cdot CD = BC \cdot DA \Leftrightarrow \frac{AB}{AD} = \frac{CB}{CD}$$ với $$AB < AD$$ (nếu $$AB > AD$$ thì $$CD < BC$$, xét tương tự).

Suy ra $$A$$ và $$C$$ nằm trên đường tròn Apollonius với tâm $$O$$ nằm trên $$BD$$ và $$OA$$ là tiếp tuyến của đường tròn $$(ABD)$$, $$OC$$ là tiếp tuyến của đường tròn $$(BCD)$$.

Ta có:

$$\widehat{AOC} = \widehat{ABC} - \widehat{BAO} - \widehat{BCO} = \widehat{ABC} - \widehat{ADO} - \widehat{CDO} = \widehat{ABC} - \widehat{ADC}$$

$$= \widehat{ABX} + \widehat{XBC} - \widehat{ADC} = 180^\circ - \widehat{AMX} + \widehat{XDA} - \widehat{ADC}$$

$$= 180^\circ - \widehat{AMX} - \widehat{XDC} = 180^\circ - \widehat{AMX} - \widehat{XMC} = 180^\circ - \widehat{AMC}.$$

Từ đó $$\widehat{AOC} + \widehat{AMC} = 180^\circ$$. Suy ra tứ giác $$AOCM$$ nội tiếp.

Vì $$OA = OC$$ nên $$\widehat{AMO} = \widehat{OMC}$$.

Suy ra:

$$\widehat{BXA} = \widehat{AMB} = 180^\circ - \widehat{AMD} = 180^\circ - \widehat{CMD} = 180^\circ - \widehat{DXC} \Rightarrow \widehat{BXA} + \widehat{DXC} = 180^\circ.$$
