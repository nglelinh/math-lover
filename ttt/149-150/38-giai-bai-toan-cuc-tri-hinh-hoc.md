---
layout: ttt_article
title: "Giải bài toán cực trị hình học"
issue: "149-150"
order: 380
pages: "38-41"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "PGS. Lê Quốc Hán (Trường Đại học Vinh)"
---

Để giải bài toán cực trị hình học, ta có thể sử dụng một số bất đẳng thức. Tuy vậy, việc này không đơn giản chút nào. Mấu chốt thành công là biết vận dụng đúng lúc, đúng chỗ và dưới những dạng thức khác nhau. Thường phải qua những bước chuẩn bị cần thiết. Những vấn đề đặt ra trong bài viết này không mới, nhưng các bài toán được trình bày sau đây không dễ và có thể còn xa lạ với nhiều bạn đọc.

## 1. Bất đẳng thức AM - GM cho hai số

Với $$a, b \ge 0$$ ta có $$\frac{a + b}{2} \ge \sqrt{ab}$$. Đẳng thức xảy ra khi và chỉ khi $$a = b$$.

### Bài toán 1

Cho đường tròn tâm $$O$$ bán kính $$R$$ và dây cung cố định $$BC < 2R$$. Các điểm $$A, D$$ lần lượt thay đổi trên cung lớn và cung nhỏ $$BC$$. Tìm GTNN của

$$t = \frac{1}{DA} + \frac{1}{DB} + \frac{1}{DC}.$$

**Lời giải.** Vì $$AD \le 2R$$ và $$AD = 2R$$ khi $$AD$$ là đường kính của $$(O)$$ nên $$\frac{1}{AD}$$ nhỏ nhất là $$\frac{1}{2R}$$.

Khi đó, kẻ đường kính $$EF$$ vuông góc với $$BC$$ tại $$K$$ và gọi $$H$$ là chân đường vuông góc hạ từ $$D$$ xuống $$BC$$. Thế thì $$E, K, F$$ cố định.

<figure class="ttt-figure">
  <img src="/public/ttt/149-150/figures/38-giai-bai-toan-cuc-tri-hinh-hoc-fig1.svg" alt="Hình vẽ Bài toán 1">
  <figcaption>Hình vẽ minh họa Bài toán 1 với đường kính \(EF \perp BC\).</figcaption>
</figure>

Vì $$\widehat{ABD} = \widehat{CHD} = 90^\circ$$, $$\widehat{DAB} = \widehat{DCB}$$ nên

$$\Delta ABD \sim \Delta CHD \Rightarrow \frac{DB}{DA} = \frac{DH}{DC} \Rightarrow DB \cdot DC = 2R \cdot DH.$$

Vì $$DH + OK \le OD = OE = EK + OK$$ nên $$DH \le EK$$.

Vậy

$$t = \frac{1}{DA} + \frac{1}{DB} + \frac{1}{DC} \ge \frac{1}{2R} + 2\sqrt{\frac{1}{DB} \cdot \frac{1}{DC}} \ge \frac{1}{2R} + \frac{2}{\sqrt{2R \cdot EK}} = \frac{1}{2R} + \frac{2}{BE}.$$

Từ đó GTNN của $$t$$ là $$\frac{1}{2R} + \frac{2}{BE}$$, đạt được khi và chỉ khi $$DA$$ trùng với đường kính $$EF$$.

### Bài toán 2

Cho tứ giác $$ABCD$$ nội tiếp một đường tròn. Điểm $$P$$ trên cung $$BC$$ không chứa $$A$$. Gọi $$M$$ và $$N$$ tương ứng là giao điểm của $$BC$$ với $$PA$$ và $$PD$$. Tính độ dài lớn nhất của $$MN$$.

**Lời giải.** Vì cung $$AD$$ cố định nên $$\widehat{APD} = \alpha$$ không đổi. Lấy điểm $$E, F$$ tương ứng trên tia $$NM, MN$$ sao cho $$\widehat{AEN} = \widehat{DFM} = \alpha$$. Ta thấy $$E, F$$ cố định và nằm ngoài đoạn thẳng $$BC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/149-150/figures/38-giai-bai-toan-cuc-tri-hinh-hoc-fig2.svg" alt="Hình vẽ Bài toán 2">
  <figcaption>Hình vẽ minh họa Bài toán 2 với hai điểm cố định \(E, F\).</figcaption>
</figure>

Vì $$\widehat{AEM} = \widehat{APN}$$ nên tứ giác $$AEPN$$ nội tiếp

$$\Rightarrow \widehat{EAM} = \widehat{ENP} = \widehat{DNF} \Rightarrow \Delta EAM \sim \Delta FND$$

$$\Rightarrow \frac{AE}{EM} = \frac{NF}{FD} \Rightarrow AE \cdot DF = EM \cdot NF.$$

Do đó

$$MN = EF - (EM + NF) \le EF - 2\sqrt{EM \cdot NF} = EF - 2\sqrt{AE \cdot DF}.$$

Vậy $$MN$$ lớn nhất bằng $$EF - 2\sqrt{AE \cdot DF}$$, với $$E, F$$ được xác định như trên và $$EM = NF = \sqrt{AE \cdot DF}$$.

**Chú ý.** Ta có thể dựng điểm $$P$$ để xác định vị trí của $$M, N$$ như sau:

- Dựng các cung chứa góc $$\alpha$$ trên các đoạn thẳng $$AB, CD$$. Các cung này cắt đường thẳng $$BC$$ tại $$E, F$$ tương ứng nằm ngoài đoạn thẳng $$BC$$.
- Dựng $$Q$$ trên tia đối của $$EA$$ sao cho $$EQ = DF$$.
- Dựng tia $$Ex$$ vuông góc với $$AQ$$. $$Ex$$ cắt đường tròn đường kính $$AQ$$ tại $$M'$$. Đường tròn tâm $$E$$ bán kính $$EM'$$ cắt $$BC$$ tại $$M$$. $$AM$$ cắt đường tròn ngoại tiếp tứ giác $$ABCD$$ tại $$P$$. Giao điểm của $$PC$$ và $$BC$$ là $$N$$. Khi đó $$EM^2 = NF^2 = AE \cdot DF$$.

### Bài toán 3

Cho tứ giác lồi $$ABCD$$. Gọi $$M$$ và $$N$$ tương ứng là trung điểm của $$AD$$ và $$BC$$; $$P, Q$$ tương ứng là giao điểm của $$AN$$ và $$BM$$, $$DN$$ và $$CM$$. Tìm GTNN của

$$t = \frac{PA}{PN} + \frac{PB}{PM} + \frac{QC}{QM} + \frac{QD}{QN}.$$

**Lời giải.** Ta dùng nhận xét sau: Nếu hai tam giác có một cạnh đáy (hay chiều cao) bằng nhau thì tỉ số diện tích của chúng bằng tỉ số chiều cao (cạnh đáy) tương ứng của chúng.

<figure class="ttt-figure">
  <img src="/public/ttt/149-150/figures/38-giai-bai-toan-cuc-tri-hinh-hoc-fig3.svg" alt="Hình vẽ Bài toán 3">
  <figcaption>Hình vẽ minh họa Bài toán 3 với tứ giác lồi \(ABCD\).</figcaption>
</figure>

Vì $$M, N$$ tương ứng là trung điểm của $$AD$$ và $$BC$$ nên theo nhận xét trên, ta có

$$S_{BAD} + S_{CAD} = 2S_{NAD}, \quad S_{ABC} + S_{DBC} = 2S_{MBC}.$$

Gọi $$h, k$$ tương ứng là các khoảng cách từ $$M$$ và $$B$$ xuống $$AN$$. Ta có

$$PA \cdot (h + k) = PA \cdot h + PA \cdot k = 2S_{APM} + 2S_{ABP} = 2S_{ABM}.$$

Tương tự: $$PN \cdot (h + k) = 2S_{NBM}$$.

Từ đó $$\frac{PA}{PN} = \frac{S_{ABM}}{S_{NBM}}$$. Suy ra

$$\frac{PA}{PN} + \frac{PB}{PM} + \frac{QC}{QM} + \frac{QD}{QN} = \frac{S_{ABM}}{S_{NBM}} + \frac{S_{BAN}}{S_{MAN}} + \frac{S_{CDN}}{S_{MDN}} + \frac{S_{DCM}}{S_{NCM}}$$

$$= \frac{S_{BAD}}{S_{MBC}} + \frac{S_{ABC}}{S_{NAD}} + \frac{S_{DBC}}{S_{NAD}} + \frac{S_{CAD}}{S_{MBC}} = 2\left(\frac{S_{NAD}}{S_{MBC}} + \frac{S_{MBC}}{S_{NAD}}\right) \ge 4.$$

Đẳng thức xảy ra khi và chỉ khi $$S_{NAD} = S_{MBC} \Leftrightarrow 2S_{NAM} = 2S_{MBN}$$ và $$2S_{NDM} = 2S_{MCN} \Leftrightarrow AB \parallel MN$$ và $$MN \parallel CD \Leftrightarrow AB \parallel CD$$.

Vậy giá trị nhỏ nhất của $$t$$ là $$4$$, đạt được khi và chỉ khi $$ABCD$$ là hình thang ($$AB \parallel CD$$).

## 2. Bất đẳng thức AM - GM với ba số

Với $$a, b, c \ge 0$$ ta có $$\frac{a + b + c}{3} \ge \sqrt[3]{abc}$$. Đẳng thức xảy ra khi và chỉ khi $$a = b = c$$.

**Hệ quả.** $$(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \ge 9$$.

### Bài toán 4

Cho $$\Delta ABC$$ và một điểm $$M$$ nằm trong tam giác. Gọi $$A', B', C'$$ tương ứng là giao điểm của các đường thẳng $$AM, BM, CM$$ với $$BC, CA, AB$$. Xác định vị trí $$M$$ để:

a) $$u = \frac{AA'}{MA'} + \frac{BB'}{MB'} + \frac{CC'}{MC'}$$ đạt GTNN;

b) $$v = \frac{MA}{MA'} \cdot \frac{MB}{MB'} \cdot \frac{MC}{MC'}$$ đạt GTNN.

**Lời giải.**

a) Gọi $$H$$ và $$K$$ là chân đường vuông góc hạ từ $$A$$ và $$M$$ xuống $$BC$$. Theo định lí Talét ta có

$$\frac{MA'}{AA'} = \frac{MK}{AH} = \frac{S_{MBC}}{S_{ABC}}.$$

Tương tự $$\frac{MB'}{BB'} = \frac{S_{MAC}}{S_{ABC}}$$, $$\frac{MC'}{CC'} = \frac{S_{MAB}}{S_{ABC}}$$.

Mà $$S_{MBC} + S_{MCA} + S_{MAB} = S_{ABC}$$ nên

$$\frac{MA'}{AA'} + \frac{MB'}{BB'} + \frac{MC'}{CC'} = 1.$$

<figure class="ttt-figure">
  <img src="/public/ttt/149-150/figures/38-giai-bai-toan-cuc-tri-hinh-hoc-fig4.svg" alt="Hình vẽ Bài toán 4">
  <figcaption>Hình vẽ minh họa Bài toán 4 với ba đường đồng quy \(AA', BB', CC'\).</figcaption>
</figure>

Từ đó, theo bất đẳng thức AM - GM, ta có

$$u = \left(\frac{AA'}{MA'} + \frac{BB'}{MB'} + \frac{CC'}{MC'}\right)\left(\frac{MA'}{AA'} + \frac{MB'}{BB'} + \frac{MC'}{CC'}\right) \ge 9.$$

Vậy GTNN của $$u$$ là $$9$$, đạt được khi và chỉ khi $$\frac{MA'}{AA'} = \frac{MB'}{BB'} = \frac{MC'}{CC'} = \frac{1}{3}$$ hay $$M$$ là trọng tâm $$\Delta ABC$$.

b) Đặt $$\frac{AA'}{MA'} = x$$, $$\frac{BB'}{MB'} = y$$, $$\frac{CC'}{MC'} = z$$. Khi đó $$x, y, z > 1$$ và $$\frac{MA}{MA'} = x - 1$$, $$\frac{MB}{MB'} = y - 1$$, $$\frac{MC}{MC'} = z - 1$$.

Ta có $$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} = 1 \Rightarrow xy + yz + zx = xyz$$.

Từ đó

$$v = (x - 1)(y - 1)(z - 1) = xyz - (xy + yz + zx) + x + y + z - 1 = x + y + z - 1$$

$$= (x + y + z)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) - 1 \ge 8.$$

Vậy giá trị nhỏ nhất của $$v$$ là $$8$$, đạt được khi và chỉ khi $$x = y = z = 3$$ hay $$M$$ là trọng tâm $$\Delta ABC$$.

### Bài toán 5

Cho $$\Delta ABC$$ và hai điểm $$M, N$$ phân biệt nằm trong tam giác. Các tia $$AM$$ và $$AN$$ cắt $$BC$$ tại $$A_1$$ và $$A_2$$ tương ứng. Các tia $$BM$$ và $$BN$$ cắt $$AC$$ tại $$B_1$$ và $$B_2$$ tương ứng. Các tia $$CM$$ và $$CN$$ cắt $$AB$$ tại $$C_1$$ và $$C_2$$ tương ứng. Gọi $$D, E, F$$ theo thứ tự là giao điểm của $$AA_1$$ và $$B_1C_1$$, $$BB_1$$ và $$A_1C_1$$, $$CC_1$$ và $$A_1B_1$$. Gọi $$P, Q, R$$ theo thứ tự là giao điểm của $$AA_2$$ và $$BB_1$$, $$BB_2$$ và $$CC_1$$, $$CC_2$$ và $$AA_1$$. Tìm GTNN của các biểu thức:

$$X = \frac{AM}{MD} + \frac{BM}{ME} + \frac{CM}{MF}, \quad Y = \frac{AP}{PA_2} + \frac{BQ}{QB_2} + \frac{CR}{RC_2}.$$

**Lời giải.**

- Đường thẳng qua $$A$$, song song với $$B_1C_1$$ cắt các tia $$BB_1$$ và $$CC_1$$ tương ứng tại $$H$$ và $$K$$ (*bạn đọc tự vẽ hình*). Theo định lí Talét, ta có

$$\frac{AM}{MD} = \frac{MK}{MC_1} = \frac{KH}{B_1C_1} = \frac{KA}{B_1C_1} + \frac{AH}{B_1C_1} = \frac{AC}{CB_1} + \frac{AB}{BC_1} = 2 + \frac{AB_1}{CB_1} + \frac{AC_1}{BC_1}.$$

Tương tự:

$$\frac{BM}{ME} = 2 + \frac{BA_1}{CA_1} + \frac{BC_1}{AC_1}, \quad \frac{CM}{MF} = 2 + \frac{CA_1}{BA_1} + \frac{CB_1}{AB_1}.$$

Cộng từng vế ba đẳng thức trên nhận được

$$X = \frac{AM}{MD} + \frac{BM}{ME} + \frac{CM}{MF} \ge 6 + \frac{AB_1}{CB_1} + \frac{AC_1}{BC_1} + \frac{BA_1}{CA_1} + \frac{BC_1}{AC_1} + \frac{CA_1}{BA_1} + \frac{CB_1}{AB_1} \ge 12$$

(vì $$\frac{x}{y} + \frac{y}{x} \ge 2, \forall x, y > 0$$).

Vậy giá trị nhỏ nhất của $$X$$ là $$12$$, đạt được khi và chỉ khi

$$\frac{AB_1}{CB_1} = \frac{CB_1}{AB_1}, \quad \frac{AC_1}{BC_1} = \frac{BC_1}{AC_1}, \quad \frac{BA_1}{CA_1} = \frac{CA_1}{BA_1}$$

$$\Leftrightarrow AB_1 = CB_1, \ AC_1 = BC_1, \ BA_1 = CA_1$$ hay $$M$$ là trọng tâm $$\Delta ABC$$.

- Đường thẳng qua $$A$$ song song với $$BC$$ cắt tia $$BB_1$$ tại $$S$$. Theo định lí Talét, ta có

$$\frac{AP}{PA_2} = \frac{AS}{BA_2} = \frac{AS}{BC} \cdot \frac{BC}{BA_2} = \frac{AB_1}{CB_1} \cdot \frac{BA_2 + CA_2}{BA_2} = \frac{AB_1}{CB_1} + \frac{AB_1}{CB_1} \cdot \frac{CA_2}{BA_2}.$$

Tương tự:

$$\frac{BQ}{QB_2} = \frac{BC_1}{AC_1} + \frac{BC_1}{AC_1} \cdot \frac{AB_2}{CB_2}, \quad \frac{CR}{RC_2} = \frac{CA_1}{BA_1} + \frac{CA_1}{BA_1} \cdot \frac{BC_2}{AC_2}.$$

Cộng từng vế ba đẳng thức cuối cùng và áp dụng bất đẳng thức AM - GM, ta được

$$Y = \frac{AP}{PA_2} + \frac{BQ}{QB_2} + \frac{CR}{RC_2} = \frac{AB_1}{CB_1} + \frac{AB_1}{CB_1} \cdot \frac{CA_2}{BA_2} + \frac{BC_1}{AC_1} + \frac{BC_1}{AC_1} \cdot \frac{AB_2}{CB_2} + \frac{CA_1}{BA_1} + \frac{CA_1}{BA_1} \cdot \frac{BC_2}{AC_2}$$

$$\ge 3\sqrt[3]{\frac{AB_1}{CB_1} \cdot \frac{BC_1}{AC_1} \cdot \frac{CA_1}{BA_1}} + 3\sqrt[3]{\frac{AB_1 \cdot BC_1 \cdot CA_1}{CB_1 \cdot AC_1 \cdot BA_1} \cdot \frac{AB_2 \cdot BC_2 \cdot CA_2}{CB_2 \cdot AC_2 \cdot BA_2}}.$$

Mà

$$\frac{AB_1}{CB_1} \cdot \frac{BC_1}{AC_1} \cdot \frac{CA_1}{BA_1} = \frac{S_{ABM}}{S_{CBM}} \cdot \frac{S_{CBM}}{S_{CAM}} \cdot \frac{S_{CAM}}{S_{ABM}} = 1.$$

Tương tự: $$\frac{AB_2}{CB_2} \cdot \frac{BC_2}{AC_2} \cdot \frac{CA_2}{BA_2} = 1$$. Từ đó $$Y \ge 6$$.

Vậy giá trị nhỏ nhất của $$Y$$ là $$6$$, đạt được khi và chỉ khi

$$\frac{AB_1}{CB_1} = \frac{BC_1}{AC_1} = \frac{CA_1}{BA_1}, \quad \frac{AB_2}{CB_2} = \frac{BC_2}{AC_2} = \frac{CA_2}{BA_2},$$

đồng thời $$M, N$$ đều trùng với trọng tâm $$\Delta ABC$$.

## 3. Bất đẳng thức Bunhiacốpxki với hai cặp số

Với mọi $$a, b, x, y$$ ta có $$(ax + by)^2 \le (a^2 + b^2)(x^2 + y^2)$$. Đẳng thức xảy ra khi và chỉ khi $$a : x = b : y$$.

Đặc biệt, với $$x = y = 1$$ ta có $$(a + b)^2 \le 2(a^2 + b^2)$$. Đẳng thức khi và chỉ khi $$a = b$$.

### Bài toán 6

Cho góc vuông $$xAy$$. Các điểm $$B, C$$ khác $$A$$ di động trên các tia $$Ax, Ay$$ tương ứng. Tìm GTNN của $$m = \frac{BC}{AB + AC\sqrt{3}}$$.

**Lời giải.** (*Bạn đọc tự vẽ hình*)

Áp dụng bất đẳng thức Bunhiacốpxki ta có

$$(AB + AC\sqrt{3})^2 \le 4(AB^2 + AC^2) = 4BC^2.$$

Suy ra $$AB + AC\sqrt{3} \le 2BC \Leftrightarrow \frac{BC}{AB + AC\sqrt{3}} \ge \frac{1}{2}$$.

Đẳng thức xảy ra $$\Leftrightarrow \frac{AB}{1} = \frac{AC}{\sqrt{3}} \Leftrightarrow AC = AB\sqrt{3}$$.

Vậy giá trị nhỏ nhất của $$m$$ là $$\frac{1}{2}$$, xảy ra khi và chỉ khi $$ABC$$ là tam giác vuông tại $$A$$ có $$\widehat{C} = 30^\circ$$.

### Bài toán 7

Cho tứ giác lồi $$ABCD$$ và một điểm $$M$$ di động trên đường chéo $$AC$$. Đường thẳng qua $$M$$ song song với $$AB$$ cắt $$BC$$ tại $$P$$. Đường thẳng qua $$M$$ song song với $$CD$$ cắt $$AD$$ tại $$Q$$. Tìm GTLN của

$$y = \frac{1}{MP^2 + MQ^2}.$$

**Lời giải.** (*Bạn đọc tự vẽ hình*)

Vì $$MQ \parallel CD$$ và $$MP \parallel AB$$ nên theo định lí Talét có

$$\frac{MQ}{CD} = \frac{AM}{AC}, \quad \frac{MP}{AB} = \frac{CM}{AC}.$$

Từ đó $$\frac{MQ}{CD} + \frac{MP}{AB} = \frac{AM + CM}{AC} = 1$$. Áp dụng bất đẳng thức Bunhiacốpxki ta được

$$\left(\frac{MP}{AB} + \frac{MQ}{CD}\right)^2 \le (MP^2 + MQ^2)\left(\frac{1}{AB^2} + \frac{1}{CD^2}\right) \Rightarrow \frac{1}{MP^2 + MQ^2} \le \frac{1}{AB^2} + \frac{1}{CD^2}.$$

Đẳng thức khi và chỉ khi $$MP \cdot AB = MQ \cdot CD$$ hay

$$\frac{MP \cdot AB}{AB^2} + \frac{MQ \cdot CD}{CD^2} = 1.$$

Khi đó $$MP \cdot AB \cdot \left(\frac{1}{AB^2} + \frac{1}{CD^2}\right) = 1$$.

Từ đó $$CM = \frac{CA \cdot MP}{AB} = \frac{CD^2 \cdot CA}{AB^2 + CD^2}$$. (*)

Vậy GTLN của $$y$$ là $$\frac{1}{AB^2} + \frac{1}{CD^2}$$, đạt được khi và chỉ khi $$M$$ được xác định bởi (*).

**Nhận xét.** Ta có thể sử dụng bất đẳng thức Bunhiacốpxki cho ba cặp số, bất đẳng thức Bécnuli, bất đẳng thức Trêbưsép... để giải một số bài toán cực trị.

## Bài tập

**1.** Cho $$\Delta ABC$$ vuông ở $$A$$. Trên tia $$AB$$ lấy điểm $$E$$ và trên tia $$AC$$ lấy điểm $$F$$ sao cho $$BE = CF = BC$$. Điểm $$M$$ di động trên đường tròn đường kính $$BC$$. Tìm GTNN của $$MA + MB + MC$$.

**2.** Cho $$M$$ là một điểm di động trong $$\Delta ABC$$. Gọi $$x, y, z$$ là các khoảng cách từ $$M$$ đến các cạnh $$BC, CA, AB$$. Tìm GTNN của $$\frac{BC}{x} + \frac{CA}{y} + \frac{AB}{z}$$.

**3.** a) Chứng minh rằng trong tất cả các tam giác có cùng chu vi, tam giác đều có diện tích lớn nhất.

b) Chứng minh rằng trong tất cả các tam giác cùng nội tiếp một đường tròn cho trước, tam giác đều có diện tích và chu vi lớn nhất.

**4.** Chứng minh rằng trong tất cả các tứ giác cùng nội tiếp một đường tròn cho trước, hình vuông có diện tích và chu vi lớn nhất.

**5.** Cho $$\Delta ABC$$ có $$AD, BE, CF$$ là các đường phân giác trong. Tìm GTLN của $$\frac{S_{DEF}}{S_{ABC}}$$.

**6.** Cho $$\Delta ABC$$ có ba góc nhọn và $$AD, BE, CF$$ là các đường cao. Tìm GTLN của $$\frac{S_{DEF}}{S_{ABC}}$$.

**7.** Cho $$M$$ là một điểm di động trong $$\Delta ABC$$. Các đường thẳng $$AM, BM, CM$$ cắt các cạnh $$BC, CA, AB$$ tương ứng tại $$D, E, F$$. Tìm GTNN của các biểu thức:

a) $$\left(\frac{MA}{AD}\right)^2 + \left(\frac{MB}{BE}\right)^2 + \left(\frac{MC}{CF}\right)^2$$;

b) $$\sqrt{\frac{AM}{MD}} + \sqrt{\frac{BM}{ME}} + \sqrt{\frac{CM}{MF}}$$.

**8.** a) Cho $$M$$ là một điểm di động trong $$\Delta ABC$$. Tìm GTNN của $$MH^2 + MI^2 + MK^2$$, với $$H, I, K$$ thứ tự là chân các đường vuông góc hạ từ $$M$$ xuống các cạnh $$BC, CA, AB$$.

b) Giả sử $$M$$ là điểm thỏa mãn điều kiện câu a). Chứng minh các đường thẳng $$MA, MB, MC$$ tương ứng đối xứng với các đường thẳng $$GA, GB, GC$$ qua các đường phân giác trong của $$\Delta ABC$$, với $$G$$ là trọng tâm $$\Delta ABC$$.

**9.** Cho $$M$$ là điểm di động trong $$\Delta ABC$$. Gọi $$H, I, K$$ là chân các đường vuông góc hạ từ $$M$$ xuống các cạnh $$BC, CA, AB$$. Tìm GTNN của:

a) $$\frac{1}{MH} + \frac{1}{MI} + \frac{1}{MK}$$;

b) $$\frac{1}{MH + MI} + \frac{1}{MI + MK} + \frac{1}{MK + MH}$$.

**10.** Cho $$M$$ là điểm di động trong $$\Delta ABC$$. Các đường thẳng qua $$M$$ song song với các cạnh $$BC, CA, AB$$ tạo thành ba tam giác có diện tích $$S_1, S_2, S_3$$. Tìm GTNN của $$S_1 + S_2 + S_3$$.
