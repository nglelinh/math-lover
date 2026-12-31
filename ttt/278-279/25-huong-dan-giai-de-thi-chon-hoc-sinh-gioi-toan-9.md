---
layout: ttt_article
title: "Hướng dẫn giải Đề thi chọn học sinh giỏi Toán 9 (TTT2 số 277)"
issue: "278-279"
section: "Hướng dẫn giải đề thi"
pages: "25-27"
order: 250
permalink: /ttt/278-279/25-huong-dan-giai-de-thi-chon-hoc-sinh-gioi-toan-9/
---

*(Đề đăng trên TTT2 số 277)*

**Bài 1.** Với $$x \ge 0$$, $$x \ne 1, 3, 4$$ ta có

$$M = \left(\frac{x + 2\sqrt{x} + 4}{(\sqrt{x} - 2)(x + 2\sqrt{x} + 4)} + \frac{(\sqrt{x} + 1)^2}{(\sqrt{x} - 1)(\sqrt{x} + 1)}\right) : \left(\frac{3\sqrt{x} - 5}{\sqrt{x} - 2} + \frac{2(\sqrt{x} + 5)}{(\sqrt{x} + 1)(\sqrt{x} + 5)}\right)$$

$$= \left(\frac{1}{\sqrt{x} - 2} + \frac{\sqrt{x} + 1}{\sqrt{x} - 1}\right) : \left(\frac{3\sqrt{x} - 5}{\sqrt{x} - 2} + \frac{2}{\sqrt{x} + 1}\right)$$

$$= \frac{x - 3}{(\sqrt{x} - 2)(\sqrt{x} - 1)} : \frac{3x - 9}{(\sqrt{x} - 2)(\sqrt{x} + 1)} = \frac{\sqrt{x} + 1}{3(\sqrt{x} - 1)}.$$

**Bài 2.** Do $$P(1 - \sqrt{3}) = 0$$ nên ta có

$$(1 - \sqrt{3})^3 + 6(1 - \sqrt{3})^2 + a(1 - \sqrt{3}) + b = 0$$

hay $$(a + 18)\sqrt{3} = a + b + 34$$.

Nếu $$a + 18 \ne 0$$ thì ta có $$\sqrt{3} = \dfrac{a + b + 34}{a + 18}$$, mâu thuẫn do $$\sqrt{3}$$ là số vô tỉ còn $$\dfrac{a + b + 34}{a + 18}$$ là số hữu tỉ, suy ra $$a + 18 = 0$$, $$a + b + 34 = 0$$, suy ra $$a = -18$$, $$b = -16$$.

Do đó $$P(x) = x^3 + 6x^2 - 18x - 16$$.

Từ đó ta tính được $$Q = 2026$$.

**Bài 3.** ĐKXĐ: $$x \ge 2$$, $$y \ge \dfrac{1}{2}$$.

Trừ theo vế của hai phương trình ta được

$$2y\sqrt{x - 2} - 2\sqrt{(x - 2)(2y - 1)} - y^2 = 1 - 2y$$

$$(x - 2) - 2\sqrt{(x - 2)(2y - 1)} + (2y - 1) - \left[y^2 - 2y\sqrt{x - 2} + (x - 2)\right] = 0$$

$$\left(\sqrt{x - 2} - \sqrt{2y - 1}\right)^2 - \left(y - \sqrt{x - 2}\right)^2 = 0$$

$$\left(2\sqrt{x - 2} - y - \sqrt{2y - 1}\right)\left(y - \sqrt{2y - 1}\right) = 0.$$

- Với $$y - \sqrt{2y - 1} = 0$$ ta tìm được $$y = 1$$, thay vào phương trình đầu của hệ ta được $$\sqrt{x - 2} = x - 2$$, suy ra $$x = 2$$, $$x = 3$$.
- Với $$2\sqrt{x - 2} - y - \sqrt{2y - 1} = 0$$ hay $$\sqrt{x - 2} = \dfrac{1}{2}\left(y + \sqrt{2y - 1}\right)$$, thay vào phương trình đầu của hệ ta được

$$\frac{1}{2}\left(y + \sqrt{2y - 1}\right)y + y^2 = \left[\frac{1}{2}\left(y + \sqrt{2y - 1}\right)\right]^2 + 1.$$

Giải phương trình này ta tìm được $$y = 1$$, suy ra $$x = 3$$.

Thử lại ta thấy thỏa mãn. Vậy hệ phương trình đã cho có nghiệm $$(x, y)$$ là $$(2, 1)$$, $$(3, 1)$$.

**Bài 4.** Số phần tử của tập hợp $$X$$ là $$1 \cdot 2 \cdot 3 \cdot 4 \cdot 5 = 120$$.

Gọi $$A$$ là biến cố "Chọn được một phần tử của $$X$$ là một số nhỏ hơn $$45000$$".

Phần tử cần chọn có dạng $$\overline{a_1a_2a_3a_4a_5}$$ (với $$a_1; a_2; a_3; a_4; a_5 \in \{1; 2; 3; 4; 5\}$$ và $$a_1; a_2; a_3; a_4; a_5$$ đôi một khác nhau).

Ta có các trường hợp sau:

- Trường hợp 1: $$a_1 = 4$$, khi đó $$a_2 < 5$$ nên có $$3$$ cách chọn $$a_2$$. Số cách chọn $$a_3, a_4, a_5$$ và sắp xếp vào $$3$$ vị trí còn lại là $$1 \cdot 2 \cdot 3 = 6$$. Do đó trường hợp này có $$3 \cdot 6 = 18$$ số.
- Trường hợp 2: $$a_1 < 4$$, khi đó có $$3$$ cách chọn $$a_1$$. Số cách chọn $$4$$ chữ số $$a_2; a_3; a_4; a_5$$ và sắp xếp vào các vị trí còn lại là $$1 \cdot 2 \cdot 3 \cdot 4 = 24$$. Do đó trường hợp này có $$3 \cdot 24 = 72$$ số.

Số kết quả thuận lợi của biến cố $$A$$ là: $$n(A) = 18 + 72 = 90$$.

Xác suất của biến cố $$A$$ là: $$P(A) = \dfrac{90}{120} = \dfrac{3}{4}$$.

**Bài 5.** Giả thiết $$ab^2 + b = (a + 1)c^2 + c$$ có thể viết lại thành $$(b - c)(ab + ac + 1) = c^2$$.

Gọi $$d = (b - c, ab + ac + 1)$$, $$d \in \mathbb{N}^*$$ thì $$b - c \vdots d$$, $$ab + ac + 1 \vdots d$$.

Vì $$(b - c)(ab + ac + 1) = c^2$$ nên $$c \vdots d$$.

Mà $$b - c \vdots d$$ nên $$b \vdots d$$. Từ đó suy ra $$ab + ac \vdots d$$, dẫn đến $$1 \vdots d$$.

Vậy $$b - c$$ và $$ab + ac + 1$$ là hai số nguyên tố cùng nhau nên $$ab + ac + 1$$ là số chính phương.

**Bài 6.** Gọi $$x$$ (km/h) là tốc độ của xe thứ nhất, khi đó tốc độ của xe thứ hai là $$x - 15$$ (km/h), tốc độ của xe thứ ba là $$x - 5$$ (km/h), ($$x > 15$$).

Gọi $$S$$ (km) là quãng đường từ $$A$$ đến $$B$$ ($$S > 0$$).

Thời gian đi từ $$A$$ đến $$B$$ của xe thứ nhất là $$\dfrac{S}{x}$$ (giờ), của xe thứ hai là $$\dfrac{S}{x - 15}$$ (giờ), của xe thứ ba là $$\dfrac{S}{x - 5}$$ (giờ).

Xe thứ hai đến $$B$$ chậm hơn so với xe thứ nhất $$28$$ phút tức $$\dfrac{7}{15}$$ giờ nên $$\dfrac{S}{x - 15} - \dfrac{S}{x} = \dfrac{7}{15}$$.

Xe thứ hai đến $$B$$ chậm hơn so với xe thứ ba $$20$$ phút tức $$\dfrac{1}{3}$$ giờ nên $$\dfrac{S}{x - 15} - \dfrac{S}{x - 5} = \dfrac{1}{3}$$.

Từ hai phương trình trên ta có

$$\frac{1}{x - 15} - \frac{1}{x} = \frac{7}{5}\left(\frac{1}{x - 15} - \frac{1}{x - 5}\right).$$

Giải phương trình này ta được $$x = 75$$ (thỏa mãn).

Vậy tốc độ của xe thứ nhất là $$75\text{ km/h}$$, tốc độ của xe thứ hai là $$60\text{ km/h}$$, tốc độ của xe thứ ba là $$70\text{ km/h}$$.

**Bài 7.** Dựng đường tròn tâm $$C$$ đối xứng với đường tròn tâm $$A$$ qua đường thẳng $$d$$. Gọi $$N'$$ là điểm đối xứng với $$N$$ qua đường thẳng $$d$$. Khi đó $$N' \in (C)$$, $$MN = MN'$$.

Gọi $$E, F$$ lần lượt là giao điểm của $$BC$$ với đường tròn $$(B), (C)$$.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/huong-dan-giai-de-thi-chon-hsg-toan-9-fig1.svg" alt="Hình minh họa Bài 7 dựng đường tròn đối xứng tìm tổng độ dài hai ống nước nhỏ nhất">
  <figcaption>Hình minh họa Bài 7: lấy đường tròn \((C)\) đối xứng với \((A)\) qua đường thẳng \(d\).</figcaption>
</figure>

Ta có

$$MN' + N'C = MN' + r_1 \ge MC, \qquad MP + BP = MP + r_2 \ge MB.$$

Suy ra $$MN' + MP + r_1 + r_2 \ge MC + MB \ge BC$$ hay $$MN + MP + r_1 + r_2 \ge r_1 + r_2 + EF$$, suy ra $$MN + MP \ge EF$$.

Dấu đẳng thức xảy ra khi $$M$$ là giao điểm của $$BC$$ với đường thẳng $$d$$, $$N$$ là điểm đối xứng của $$F$$ qua đường thẳng $$d$$. $$M$$ là trung điểm của $$HK$$ nên $$MH = MK = 30\text{ (m)}$$, $$MC = MB = 50\text{ (m)}$$.

Tổng độ dài hai ống nước là:

$$EF = (MC - r_1) + (MB - r_2) = 70\text{ (m)}.$$

Vậy tổng độ dài hai ống nước nhỏ nhất bằng $$70\text{ m}$$.

**Bài 8.**

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/huong-dan-giai-de-thi-chon-hsg-toan-9-fig2.svg" alt="Hình minh họa Bài 8 hình vuông ABCD và đường tròn tâm D bán kính DA">
  <figcaption>Hình minh họa Bài 8: hình vuông \(ABCD\) tâm \(O\), đường tròn \((D; DA)\) và đường tròn đi qua \(A, O, E, B\).</figcaption>
</figure>

a) Ta có $$DO \cdot DB = DA^2 = DE^2$$, suy ra các tam giác $$DEO$$ và $$DBE$$ đồng dạng.

Ta có $$\widehat{ODF} = \widehat{ODA} + \widehat{ADF} = 135^\circ$$,

$$\widehat{OEB} = \widehat{OEA} + \widehat{AEB} = \widehat{OBA} + \widehat{AEB} = 135^\circ.$$

Do đó các tam giác $$ODF$$ và $$OEB$$ đồng dạng nên $$\widehat{OFD} = \widehat{OBE}$$. (1)

Do các tam giác $$DEO$$ và $$DBE$$ đồng dạng nên $$\widehat{DEO} = \widehat{DBE}$$. (2)

Từ (1) và (2) suy ra $$\widehat{OFD} = \widehat{DEO}$$ nên $$DF = DE$$, suy ra $$F$$ thuộc đường tròn tâm $$D$$ bán kính $$DA$$.

b) Dễ thấy các tam giác $$AOB$$ và $$FAC$$ là các tam giác vuông cân có hai trung tuyến lần lượt là $$AK$$ và $$FO$$ nên các tam giác $$AKB$$ và $$FOC$$ đồng dạng, suy ra $$\widehat{AKB} = \widehat{FOC} = \widehat{AOE}$$.

Kết hợp với $$\widehat{ABK} = \widehat{AEO}$$ thì các tam giác $$AKB$$ và $$AOE$$ đồng dạng nên ta có ngay $$OA \cdot AB = AK \cdot AE$$.

Tính tỉ số $$\dfrac{OE}{ME}$$.

Các tam giác $$MOA$$ và $$MAE$$ đồng dạng nên

$$\frac{MO}{MA} = \frac{MA}{ME} = \frac{OA}{AE}, \quad \text{suy ra} \quad \frac{MO}{MA} \cdot \frac{MA}{ME} = \left(\frac{OA}{AE}\right)^2$$

hay

$$\frac{MO}{ME} = \left(\frac{OA}{AE}\right)^2 = \left(\frac{AK}{AB}\right)^2.$$

Mặt khác ta có

$$AK^2 = OA^2 + OK^2 = OA^2 + \frac{1}{4}OA^2 = \frac{5}{4}OA^2 = \frac{5}{4}\cdot\left(\frac{AB}{\sqrt{2}}\right)^2 = \frac{5}{8}AB^2.$$

Vậy $$\dfrac{MO}{ME} = \left(\dfrac{AK}{AB}\right)^2 = \dfrac{AK^2}{AB^2} = \dfrac{5}{8}$$, suy ra $$\dfrac{OE}{ME} = \dfrac{3}{8}$$.

**Bài 9.** Với các số thực $$a, b, c, d$$ ta có

$$\sqrt{a^2 + b^2} + \sqrt{c^2 + d^2} \ge \sqrt{(a + c)^2 + (b + d)^2}.$$

Dấu đẳng thức xảy ra khi $$ad = bc$$. Bạn đọc tự chứng minh kết quả trên.

Đặt $$AH = x\text{ (cm)}$$, $$CG = y\text{ (cm)}$$ với $$0 < x < 70$$, $$0 < y < 60$$.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/huong-dan-giai-de-thi-chon-hsg-toan-9-fig3.svg" alt="Hình minh họa Bài 9 đường gấp khúc EHGF trong hình chữ nhật ABCD">
  <figcaption>Hình minh họa Bài 9: hình chữ nhật \(ABCD\) và đường gấp khúc \(EHGF\).</figcaption>
</figure>

Sử dụng kết quả trên ta có

$$EH + HG + GF = \sqrt{AH^2 + AE^2} + \sqrt{DH^2 + DG^2} + \sqrt{CG^2 + CF^2}$$

$$= \sqrt{x^2 + 20^2} + \sqrt{(70 - x)^2 + (60 - y)^2} + \sqrt{y^2 + 40^2}$$

$$\ge \sqrt{(x + 40)^2 + (y + 20)^2} + \sqrt{(70 - x)^2 + (60 - y)^2}$$

$$\ge \sqrt{110^2 + 80^2} = 10\sqrt{185}.$$

Dấu đẳng thức xảy ra khi $$xy = 800$$ và $$(x + 40)(60 - y) = (y + 20)(70 - x)$$.

Giải ra ta được $$x = \dfrac{110}{4}$$, $$y = \dfrac{320}{11}$$ (thỏa mãn).

Vậy tổng $$EH + HG + GF$$ nhỏ nhất bằng $$10\sqrt{185}\text{ (cm)}$$.

**Bài 10.** Các ô màu xanh được đánh số $$0$$, màu đỏ được đánh số $$1$$, màu vàng được đánh số $$2$$. Tổng số ô là $$144$$, được đánh bởi ba loại số nên theo nguyên lí Dirichlet, tồn tại ít nhất $$48$$ ô vuông được đánh cùng một loại số, giả sử là số $$0$$. Ta sẽ đếm tổng số cặp $$(0, 0)$$ ở mỗi cột. Gọi $$a_1, a_2, \dots, a_{12}$$ tương ứng là số lượng số $$0$$ trên cột $$1, 2, \dots, 12$$ của bảng thì $$a_1 + a_2 + \dots + a_{12} \ge 48$$ và ở cột thứ $$i$$ có $$\dfrac{a_i(a_i - 1)}{2}$$ cặp $$(0, 0)$$. Tổng số cặp $$(0, 0)$$ trên toàn bảng là

$$s = \frac{1}{2}\left(a_1^2 + a_2^2 + \dots + a_{12}^2 - (a_1 + a_2 + \dots + a_{12})\right).$$

Theo bất đẳng thức Cauchy-Schwarz ta có

$$s \ge \frac{1}{2}\left(\frac{1}{12}(a_1 + a_2 + \dots + a_{12})^2 - (a_1 + a_2 + \dots + a_{12})\right)$$

$$= \frac{1}{2}(a_1 + a_2 + \dots + a_{12})\left(\frac{a_1 + a_2 + \dots + a_{12}}{12} - 1\right) \ge 72.$$

Ta coi mỗi cặp $$(0, 0)$$ trên cùng một cột là một con thỏ và các cặp này sẽ thuộc vào các chuồng $$(r_i, r_j)$$ trong đó $$r_i, r_j$$ tương ứng là hai hàng chứa hai số $$0$$ đó. Thế thì có tất cả là $$\dfrac{12 \cdot 11}{2} = 66$$ chuồng mà có ít nhất $$72$$ con thỏ nên có ít nhất hai con thỏ cùng thuộc một chuồng. Điều này có nghĩa là có ít nhất hai cặp $$(0, 0)$$ nằm ở cùng một hàng và rõ ràng hai cặp này ở bốn góc của một hình chữ nhật.
