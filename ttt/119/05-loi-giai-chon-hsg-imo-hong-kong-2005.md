---
layout: ttt_article
title: "Lời giải đề thi Chọn học sinh dự thi Olympic Toán Quốc tế của Hồng Kông năm 2005"
slug: "05-loi-giai-chon-hsg-imo-hong-kong-2005"
section: "Nhìn ra thế giới"
author: "Nguyễn Vân Minh (Dịch)"
issue: 119
month: 1
year: 2013
magazine_pages: "8–9"
lang: vi
permalink: /ttt/119/05-loi-giai-chon-hsg-imo-hong-kong-2005/
---

**Bài 1.** Do $$2005$$ là số lẻ nên tất cả $$a_i$$ đều là số lẻ. Từ các số lẻ $$a_i$$ cộng lại được $$2005$$ thì $$n$$ phải là số lẻ.

Xét trường hợp $$n = 3$$ với $$a_1 \ge a_2 \ge a_3$$ thì $$a_1 \ge \dfrac{2005}{3}$$ và chỉ có $$a_1 = 2005$$ bởi vì $$a_1$$ là ước của $$2005$$. Vì vậy chúng ta phải có $$a_2 + a_3 = 0$$ và $$a_2 a_3 = 1$$, điều đó có nghĩa là $$a_2^2 + 1 = 0$$, dẫn đến không có nghiệm.

Cuối cùng, ta thấy $$n = 5$$ thỏa mãn vì:

$$2005 + 1 + (-1) + 1 + (-1) = 2005 \times 1 \times (-1) \times 1 \times (-1) = 2005.$$

Do đó câu trả lời là $$5$$.

---

**Bài 2.** Kéo dài $$AD$$ đến $$G$$ và $$BE$$ đến $$H$$ sao cho $$AC \parallel BG$$ và $$BC \parallel AH$$. Đặt $$BD = 2x, \; DC = 3x, \; AE = 3y, \; EC = 4y$$.

![Bài 2 Hồng Kông 2005](/public/ttt/119/figures/fig-05-hk2005-b2.svg)

Vì $$\triangle ACD \sim \triangle GBD$$ nên:

$$\frac{AC}{BG} = \frac{AD}{DG} = \frac{CD}{DB} = \frac{3}{2} \implies BG = \frac{14y}{3}, \quad AD : DG = 3 : 2 \implies AD = \frac{3}{5}AG.$$

Mặt khác từ $$\triangle AEF \sim \triangle GBF$$ ta có:

$$\frac{AF}{FG} = \frac{FE}{BF} = \frac{AE}{BG} = \frac{3y}{\frac{14y}{3}} = \frac{9}{14} \implies \frac{BF}{FE} = \frac{14}{9}, \quad AF = \frac{9}{23}AG.$$

Từ đó $$FD = AD - AF = \dfrac{3}{5}AG - \dfrac{9}{23}AG = \dfrac{24}{115}AG$$. Do đó:

$$\frac{AF}{FD} = \frac{\frac{9}{23}AG}{\frac{24}{115}AG} = \frac{15}{8} \implies \frac{AF}{FD} \times \frac{BF}{FE} = \frac{15}{8} \times \frac{14}{9} = \frac{35}{12}.$$

---

**Bài 3.** *(TTT xin sửa lại đề bài)* Tính giá trị của

$$S = \frac{1}{1+1^2+1^4} + \frac{2}{1+2^2+2^4} + \frac{3}{1+3^2+3^4} + \dots + \frac{100}{1+100^2+100^4}.$$

Ta thấy $$1 + k^2 + k^4 = (1 + k^2)^2 - k^2 = (1 + k + k^2)(1 - k + k^2)$$. Đặt:

$$\frac{k}{1 + k^2 + k^4} = \frac{A}{k(k-1)+1} + \frac{B}{k(k+1)+1}.$$

Giải ra ta được $$A = \dfrac{1}{2}$$ và $$B = -\dfrac{1}{2}$$. Từ đó ta có:

$$S = \frac{1}{2}\left[\left(\frac{1}{0\times 1 + 1} - \frac{1}{1\times 2 + 1}\right) + \left(\frac{1}{1\times 2 + 1} - \frac{1}{2\times 3 + 1}\right) + \dots + \left(\frac{1}{99\times 100 + 1} - \frac{1}{100\times 101 + 1}\right)\right] = \frac{1}{2}\left(1 - \frac{1}{10101}\right) = \frac{5050}{10101}.$$

---

**Bài 4.** Đặt chiều dài và chiều rộng của tấm biểu ngữ tương ứng là $$x$$ và $$y$$ (m). Theo yêu cầu đề bài thì $$x, y$$ là các số nguyên dương và $$330x + 450y \le 10000$$. Do đó diện tích tấm biểu ngữ là:

$$xy = \frac{330x \cdot 450y}{330 \cdot 450} \le \frac{1}{330 \cdot 450}\left(\frac{330x + 450y}{2}\right)^2 \le \frac{1}{330 \cdot 450}\left(\frac{10000}{2}\right)^2 < 169\text{ (m}^2\text{)}$$

(chú ý rằng $$x \le 30$$ và $$y \le 22$$).

Nếu diện tích là $$168\text{ m}^2$$, ta có thể có $$(x, y) = (12, 14), (14, 12), (24, 7)$$ nhưng không cặp nào thỏa mãn $$330x + 450y \le 10000$$. Từ $$167$$ là số nguyên tố và $$166$$ chỉ có các ước $$1, 2, 83, 166$$, ta dễ thấy diện tích không thể là $$167\text{ m}^2$$ hoặc $$166\text{ m}^2$$.

Cuối cùng, với $$x = 15, y = 11$$ thỏa mãn tất cả các điều kiện và cho diện tích $$165\text{ m}^2$$. Vậy diện tích lớn nhất là $$165\text{ m}^2$$.

---

**Bài 5.** Có $$16$$ cặp số nguyên $$(x, y)$$ thỏa mãn $$1 \le x \le 4$$ và $$1 \le y \le 4$$. Do đó có $$C_{16}^3 = 560$$ bộ ba điểm. Ta loại bỏ các bộ ba điểm thẳng hàng:
- $$4$$ đường ngang và $$4$$ đường thẳng đứng cho $$(4 + 4)C_4^3 = 32$$ bộ ba thẳng hàng.
- Đường chéo chính $$\{(1,1); (2,2); (3,3); (4,4)\}$$ cho $$C_4^3 = 4$$ bộ ba thẳng hàng.
- Đường chéo phụ $$\{(1,4); (2,3); (3,2); (4,1)\}$$ cho $$C_4^3 = 4$$ bộ ba thẳng hàng.
- Bốn đường chéo gồm $$3$$ điểm: $$\{(1,2); (2,3); (3,4)\}$$, $$\{(2,1); (3,2); (4,3)\}$$, $$\{(1,3); (2,2); (3,1)\}$$, $$\{(2,4); (3,3); (4,2)\}$$ cho $$4$$ bộ ba thẳng hàng.

Số tam giác tạo thành là $$560 - 32 - 4 - 4 - 4 = 516$$.

---

**Bài 6.** Chú ý rằng $$\dfrac{m + 4}{m^2 + 7}$$ là phân số tối giản khi và chỉ khi $$\dfrac{m^2 + 7}{m + 4}$$ là phân số tối giản. Ta biến đổi:

$$\frac{m^2 + 7}{m + 4} = \frac{m^2 - 16}{m + 4} + \frac{23}{m + 4} = m - 4 + \frac{23}{m + 4}.$$

Phân số tối giản trừ khi $$m + 4$$ là bội của $$23$$. Với $$m \in \{1, 2, \dots, 1000\}$$, các bội của $$23$$ từ $$23 \times 1 = 23$$ đến $$23 \times 43 = 989$$ có $$43$$ số. Vậy số các số $$m$$ thỏa mãn là $$1000 - 43 = 957$$.

---

**Bài 7.** Đặt các đường trung tuyến của $$\triangle ABC$$ là $$AD = 9, \; BE = 12, \; CF$$ cắt nhau tại trọng tâm $$G$$.

![Bài 7 Hồng Kông 2005](/public/ttt/119/figures/fig-05-hk2005-b7.svg)

Ta có $$AG = 9 \times \dfrac{2}{3} = 6$$ và $$BG = 12 \times \dfrac{2}{3} = 8$$. Do đó:

$$S_{\triangle ABG} = \frac{1}{2} \times AG \times BG \times \sin\widehat{AGB} = 24\sin\widehat{AGB} \le 24.$$

Dấu bằng xảy ra khi $$\widehat{AGB} = 90^\circ$$. Vì $$S_{\triangle ABG} = \dfrac{1}{3} S_{\triangle ABC}$$ nên diện tích $$\triangle ABC$$ lớn nhất có thể là $$24 \times 3 = 72$$.

---

**Bài 8.** Ta có $$2xy - 3x - 5y = k \iff (2x - 5)(2y - 3) = 2k + 15$$.

Khi $$k$$ là số nguyên dương, số nghiệm nguyên dương của phương trình bằng số ước dương của $$2k + 15$$. Để số ước dương là số lẻ thì $$2k + 15$$ phải là số chính phương. Giá trị nhỏ nhất của $$k$$ là $$5$$ (khi $$2k + 15 = 25$$, phương trình có $$3$$ nghiệm nguyên dương là $$(3; 14), (5; 4), (15; 2)$$).

---

**Bài 9.** Chú ý $$BC = \dfrac{1}{2}, \; AC = \dfrac{\sqrt{3}}{2}, \; \widehat{QAT} = 90^\circ, \; \widehat{QCP} = 150^\circ$$ và $$R, B, P$$ thẳng hàng.

![Bài 9 Hồng Kông 2005](/public/ttt/119/figures/fig-05-hk2005-b9.svg)

Ta có $$S_{AQT} = \dfrac{\sqrt{3}}{4} AT = S_{ART}$$, suy ra $$TQ = TR$$. Do đó:

$$S_{PRT} = S_{PQT} = \frac{1}{2} S_{PQR} = \frac{1}{2}(S_{ABC} + S_{ABR} + S_{BCP} + S_{ACQ} + S_{CPQ} - S_{AQR}) = \frac{1}{2}\left(\frac{\sqrt{3}}{8} + \frac{\sqrt{3}}{4} + \frac{\sqrt{3}}{16} + \frac{3\sqrt{3}}{16} + \frac{\sqrt{3}}{16} - \frac{\sqrt{3}}{8}\right) = \frac{9\sqrt{3}}{32}.$$

*(Kì sau đăng tiếp).*
