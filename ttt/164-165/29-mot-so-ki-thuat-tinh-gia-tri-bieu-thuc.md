---
layout: ttt_article
title: "Một số kĩ thuật tính giá trị biểu thức"
slug: "29-mot-so-ki-thuat-tinh-gia-tri-bieu-thuc"
section: "Học ra sao? - Giải toán thế nào?"
author: "Nguyễn Khánh Chung"
issue: "164-165"
month: 11
year: 2016
magazine_pages: "29–30"
lang: vi
permalink: /ttt/164-165/29-mot-so-ki-thuat-tinh-gia-tri-bieu-thuc/
---

*Trong các đề thi học sinh giỏi cấp tỉnh, thành phố hoặc các đề thi vào THPT chuyên, ta thường gặp bài toán tính giá trị biểu thức với giá trị của ẩn đã cho trước. Sự thú vị ở các bài toán này nằm ở chỗ biểu thức cần tính có lũy thừa bậc cao, phức tạp; giá trị cho trước của ẩn thường chứa căn và rất khó khăn khi thay trực tiếp. Kĩ thuật thường sử dụng đối với các bài toán này thay vì thay số trực tiếp, ta biến đổi tìm các biểu thức trung gian của ẩn rồi thế vào biểu thức cần tính giá trị cũng được biến đổi rút gọn.*

**Ví dụ 1.** Tính giá trị biểu thức $$A = x^5 + 2x^3 - x + 1$$ với $$x = \sqrt{\sqrt{2} - 1}$$.

**Lời giải.** Ta có

$$x = \sqrt{\sqrt{2} - 1} \Rightarrow x^2 = \sqrt{2} - 1 \Rightarrow (x^2 + 1)^2 = 2.$$

Do đó $$x^4 + 2x^2 - 1 = 0$$.

Biến đổi biểu thức $$A$$ ta được

$$A = x(x^4 + 2x^2 - 1) + 1 = 0 + 1 = 1.$$

**Ví dụ 2.** Cho $$x = \sqrt{\dfrac{1}{2\sqrt{3} - 2} - \dfrac{3}{2(\sqrt{3} + 1)}}$$.

Tính giá trị của biểu thức

$$A = \frac{4(x + 1)x^{2013} - 2x^{2012} + 2x + 1}{2x^2 + 3x}.$$

*(Đề thi HSG tỉnh Thái Bình năm 2013)*

**Lời giải.**

- Biến đổi $$x$$ ta có

$$x = \sqrt{\frac{1}{2\sqrt{3} - 2} - \frac{3}{2(\sqrt{3} + 1)}} = \sqrt{\frac{2\sqrt{3} + 2 - 6\sqrt{3} + 6}{8}} = \sqrt{\frac{(\sqrt{3} - 1)^2}{4}} = \frac{\sqrt{3} - 1}{2}.$$

$$\Rightarrow 2x = \sqrt{3} - 1 \Leftrightarrow 2x + 1 = \sqrt{3} \Leftrightarrow 4x^2 + 4x - 2 = 0 \Leftrightarrow 2x^2 + 2x - 1 = 0.$$

- Rút gọn biểu thức $$A$$:

$$A = \frac{4(x + 1)x^{2013} - 2x^{2012} + 2x + 1}{2x^2 + 3x} = \frac{x^{2012}(4x^2 + 4x - 2) + 2x + 1}{(2x^2 + 2x) + x} = \frac{2x + 1}{x + 1} = 2 - \frac{2}{2x + 2}.$$

Thay $$2x = \sqrt{3} - 1$$ vào biểu thức $$A$$ đã rút gọn có

$$A = 2 - \frac{2}{\sqrt{3} + 1} = 3 - \sqrt{3}.$$

**Ví dụ 3.** Chứng minh rằng $$x = \sqrt[3]{2\sqrt{7} - 1} + \sqrt[3]{2\sqrt{7} + 1}$$ là một nghiệm của phương trình $$X^6 - 18X^4 + 81X^2 - 112 = 0$$.

**Nhận xét.** *Đây là dạng toán chứng minh một số đã xác định nhưng ở dạng phức tạp là nghiệm của phương trình cho trước.*

**Lời giải.** Trong bài toán này, ta biến đổi giả thiết để dẫn tới phương trình đã cho. Nâng lên lũy thừa bậc ba của $$x$$ và áp dụng hằng đẳng thức $$(a + b)^3 = a^3 + b^3 + 3ab(a + b)$$, ta có

$$\begin{aligned}
x^3 &= 2\sqrt{7} - 1 + 2\sqrt{7} + 1 + 3\sqrt[3]{2\sqrt{7} - 1} \cdot \sqrt[3]{2\sqrt{7} + 1} \cdot \left(\sqrt[3]{2\sqrt{7} - 1} + \sqrt[3]{2\sqrt{7} + 1}\right) \\
\Rightarrow x^3 &= 4\sqrt{7} + 9x \\
\Rightarrow x^3 - 9x &= 4\sqrt{7} \\
\Rightarrow (x^3 - 9x)^2 &= 112 \\
\Rightarrow x^6 - 18x^4 + 81x^2 - 112 &= 0.
\end{aligned}$$

Điều này chứng tỏ $$x$$ là nghiệm của phương trình $$X^6 - 18X^4 + 81X^2 - 112 = 0$$.

*Sau đây sẽ là 2 ví dụ rút gọn hoặc tính giá trị biểu thức cần sử dụng hệ thức liên hệ của 2 ẩn.*

**Ví dụ 4.** Rút gọn biểu thức

$$A = \left(\sqrt{x - \sqrt{50}} - \sqrt{x + \sqrt{50}}\right) \cdot \sqrt{x + \sqrt{x^2 - 50}}, \quad \text{với } x \ge \sqrt{50}.$$

**Lời giải.** Đặt $$a = \sqrt{x - \sqrt{50}}$$; $$b = \sqrt{x + \sqrt{50}}$$, suy ra $$a^2 + b^2 = 2x$$, $$ab = \sqrt{x^2 - 50}$$.

Thay vào $$A$$ ta có

$$A = (a - b) \cdot \sqrt{\frac{a^2 + b^2}{2} + ab} = (a - b) \cdot \sqrt{\frac{(a + b)^2}{2}} = \frac{a^2 - b^2}{\sqrt{2}} = \frac{\sqrt{50}}{\sqrt{2}} = 5.$$

**Ví dụ 5.** Cho biểu thức $$P = (a^{2013} - 8a^{2012} + 11a^{2011}) + (b^{2013} - 8b^{2012} + 11b^{2011})$$.

Tính giá trị của $$P$$ biết $$a = 4 + \sqrt{5}$$; $$b = 4 - \sqrt{5}$$.

**Lời giải.** Ta thấy $$a + b = 8$$, $$ab = 11$$, thay vào biểu thức $$P$$, ta có

$$P = \left[a^{2013} - (a + b)a^{2012} + ab \cdot a^{2011}\right] + \left[b^{2013} - (a + b)b^{2012} + ab \cdot b^{2011}\right] = 0 + 0 = 0.$$

## Bài tập vận dụng

**Bài 1.** Cho $$x = \sqrt{2} + 1$$. Tính giá trị của biểu thức $$A = (x^4 - 4x^3 + 4x^2 - 2)^5 + (x^3 - 2x^2 - x - 1)^6$$.

**Bài 2.** Cho $$f(x) = (2x^3 - 21x - 29)^{2012}$$.

Tính giá trị của $$f(x)$$ khi $$x = \sqrt[3]{7 + \sqrt{\dfrac{49}{8}}} + \sqrt[3]{7 - \sqrt{\dfrac{49}{8}}}$$.

*(Đề thi HSG lớp 9 TP. Hà Nội năm 2012)*

**Bài 3.** Cho

$$x = \frac{2}{\dfrac{1}{\sqrt{\sqrt{2} + 1} - 1} - \dfrac{1}{\sqrt{\sqrt{2} + 1} + 1}}.$$

Tính giá trị của biểu thức $$A = (x^4 - x^3 - x^2 + 2x - 1)^{2012}$$.

**Bài 4.** Cho $$x, y$$ thỏa mãn

$$x = \sqrt[3]{y - \sqrt{y^2 + 1}} + \sqrt[3]{y + \sqrt{y^2 + 1}}.$$

Tính giá trị của biểu thức $$A = x^4 + x^3y + 3x^2 + xy - 2y^2 + 1$$.

**Bài 5.** Chứng minh rằng

$$a = \sqrt{3 + \sqrt{2} + \sqrt{3} + \sqrt{6}} + \sqrt{3 + \sqrt{2} - \sqrt{3} - \sqrt{6}}$$

là một nghiệm của phương trình $$x^5 - 4x^4 + 3x^3 - 14x + 8 = 0$$.

*(Đề thi HSG lớp 9 tỉnh Thái Bình năm 2014)*
