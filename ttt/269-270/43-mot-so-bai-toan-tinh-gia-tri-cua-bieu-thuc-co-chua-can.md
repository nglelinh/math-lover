---
layout: ttt_article
title: "Một số bài toán tính giá trị của biểu thức có chứa căn"
issue: "269-270"
month: 9
year: 2025
lang: vi
section: "Dạy - Học (Chương trình Giáo dục Phổ thông mới - Chương trình 2018)"
author: "Phạm Văn Tưởng (TP. Hồ Chí Minh), Nguyễn Văn Bản (Trường THCS Thanh Yên, Điện Biên)"
pages: "43"
order: 43
permalink: /ttt/269-270/43-mot-so-bai-toan-tinh-gia-tri-cua-bieu-thuc-co-chua-can/
---

Trong các kì thi HSG lớp 9, thi tuyển sinh vào lớp 10 của một số trường THPT chuyên thường có các dạng toán tính giá trị của biểu thức có ràng buộc thêm một số điều kiện nào đó và thường được chia thành hai dạng là Biểu thức có liên quan đến căn thức và Biểu thức không chứa căn thức. Các bài toán dạng này thường là sử dụng các phép biến đổi đồng nhất, sử dụng tính chất của các hằng đẳng thức, tính chất của dãy tỉ số bằng nhau,... Bài viết này chúng tôi xin giới thiệu tới bạn đọc một số dạng toán liên quan đến tính giá trị của biểu thức có liên quan đến căn thức.

### Bài toán 1

Cho $$x = \sqrt{3 - 2\sqrt{2}} + \sqrt{9 - 4\sqrt{2}}$$. Tính giá trị của biểu thức

$$T = \frac{x^4 + 4x^3 - 12x^2 + 8x + 1}{x^2 + 4x - 13}.$$

**Hướng dẫn.** Ta có

$$x = \sqrt{3 - 2\sqrt{2}} + \sqrt{9 - 4\sqrt{2}} = \sqrt{(\sqrt{2} - 1)^2} + \sqrt{(2\sqrt{2} - 1)^2} = 3\sqrt{2} - 2,$$

suy ra $$x + 2 = 3\sqrt{2}$$.

Khi đó $$(x + 2)^2 = 18$$ hay $$x^2 + 4x - 14 = 0$$.

Do đó

$$T = \frac{x^4 + 4x^3 - 12x^2 + 8x + 1}{x^2 + 4x - 13} = \frac{x^2(x^2 + 4x - 14) + 2(x^2 + 4x - 14) + 29}{x^2 + 4x - 14 + 1} = 29.$$

Với dạng toán này, chúng ta lưu ý không thể thế giá trị của biến tìm được vào biểu thức, như vậy sẽ rất cồng kềnh, thậm chí không thể tính toán được nếu số mũ quá lớn. Do đó, ta sẽ tìm cách nhóm các hạng tử thành từng nhóm để việc tính toán dễ dàng nhất dựa vào việc biến đổi theo biến.

### Bài toán 2

Tính giá trị của biểu thức

$$A = \frac{x^4 - 2x^3 + 3x^2 - 38x + 5}{\sqrt{x^2 - 4x + 5}}$$

khi $$x = 2 + \sqrt{3}$$. *(Trích đề thi vào lớp 10 chuyên Toán, tỉnh Bắc Ninh, năm học 2019 – 2020)*

**Hướng dẫn.** Ta có $$(x - 2)^2 = 3$$, suy ra $$x^2 - 4x + 1 = 0$$.

Do đó

$$\begin{aligned}
x^4 - 2x^3 + 3x^2 - 38x + 5 &= (x^4 - 4x^3 + x^2) + (2x^3 - 8x^2 + 2x) \\
&\quad + (10x^2 - 40x + 10) - 5 = -5.
\end{aligned}$$

Từ đó ta tính được $$A = -\dfrac{5}{2}$$.

### Bài toán 3

Cho biểu thức $$P = x^5 - 2x^4 - 7x^3 - 2x^2 + 4x + 15$$. Tính giá trị biểu thức $$P$$ khi

$$x = \frac{-7}{\sqrt{9 + 4\sqrt{2}}}.$$

**Hướng dẫn.** Ta có

$$x = \frac{-7}{\sqrt{9 + 4\sqrt{2}}} = \frac{-7}{\sqrt{(2\sqrt{2} + 1)^2}} = \frac{-7}{2\sqrt{2} + 1} = \frac{-7(2\sqrt{2} - 1)}{(2\sqrt{2} + 1)(2\sqrt{2} - 1)} = 1 - 2\sqrt{2},$$

suy ra $$1 - x = 2\sqrt{2}$$ hay $$x^2 - 2x - 7 = 0$$.

$$= x^3(x^2 - 2x - 7) - 2(x^2 - 2x - 7) + 1 = 1.$$

### Bài toán 4

Cho

$$f(x) = \left(\frac{x^5 + 13x^3 - 32x^2 + 12x - 31}{x^3 + 12x - 33}\right)^{2025}.$$

Tính $$f(a)$$ với $$a = \sqrt[3]{16 - 8\sqrt{5}} + \sqrt[3]{16 + 8\sqrt{5}}$$.

**Hướng dẫn.** Với $$a = \sqrt[3]{16 - 8\sqrt{5}} + \sqrt[3]{16 + 8\sqrt{5}}$$ ta có $$a^3 = 32 + 3\sqrt[3]{(16 - 8\sqrt{5})(16 + 8\sqrt{5})} \cdot a$$ hay $$a^3 + 12a - 32 = 0$$.

Do đó:

$$f(a) = \left(\frac{a^5 + 13a^3 - 32a^2 + 12a - 31}{a^3 + 12a - 33}\right)^{2025} = \left[\frac{a^2(a^3 + 12a - 32) + (a^3 + 12a - 32) + 1}{(a^3 + 12a - 32) - 1}\right]^{2025} = -1.$$

### Bài toán 5

Cho $$f(x) = x^5 + 2x^4 - 14x^3 - 28x^2 + 9x + 2043$$. Tính $$f(a)$$ biết $$a = \sqrt{2} + \sqrt{7 - \sqrt[3]{61 + 46\sqrt{5}}} + 1$$.

**Hướng dẫn.** Ta có

$$a = \sqrt{2} + \sqrt{7 - \sqrt[3]{61 + 46\sqrt{5}}} + 1 = \sqrt{2} + \sqrt{7 - \sqrt[3]{(2\sqrt{5} + 1)^3}} + 1 = \sqrt{2} + \sqrt{6 - 2\sqrt{5}} + 1 = \sqrt{2} + \sqrt{(\sqrt{5} - 1)^2} + 1 = \sqrt{2} + \sqrt{5},$$

suy ra $$a^2 = 7 + 2\sqrt{10}$$ hay $$(a^2 - 7)^2 = 40$$ hay $$a^4 - 14a^2 + 9 = 0$$.

Do đó:

$$f(a) = a^5 + 2a^4 - 14a^3 - 28a^2 + 9a + 2043 = (a^5 - 14a^3 + 9a) + (2a^4 - 28a^2 + 18) + 2025 = a(a^4 - 14a^2 + 9) + 2(a^4 - 14a^2 + 9) + 2025 = 2025.$$

### Bài toán 6

Cho $$x = \frac{1}{2}\sqrt{\frac{\sqrt{2} - 1}{\sqrt{2} + 1}}$$. Tính giá trị biểu thức

$$T = (4x^5 + 4x^4 - x^3 + 1)^{2026} + \left(\sqrt{4x^5 + 4x^4 - 5x^3 + 5x + 3}\right)^3 + \left(\frac{1 - \sqrt{2}x}{\sqrt{2x^2 + 2x}}\right)^{2025}.$$

**Hướng dẫn.** Ta có $$x = \frac{1}{2}\sqrt{\frac{\sqrt{2} - 1}{\sqrt{2} + 1}} = \frac{1}{2}\sqrt{(\sqrt{2} - 1)^2} = \frac{\sqrt{2} - 1}{2}$$, suy ra $$2x + 1 = \sqrt{2}$$, suy ra $$4x^2 + 4x - 1 = 0$$.

Do đó:

$$4x^5 + 4x^4 - x^3 + 1 = x^3(4x^2 + 4x - 1) + 1 = 1,$$

$$4x^5 + 4x^4 - 5x^3 + 5x + 3 = x^3(4x^2 + 4x - 1) - x(4x^2 + 4x - 1) + (4x^2 + 4x - 1) + 4 = 4,$$

$$\frac{1 - \sqrt{2}x}{\sqrt{2x^2 + 2x}} = \frac{1 - \sqrt{2}x}{\frac{1}{\sqrt{2}}} = \sqrt{2} - 2x = 1.$$

Vậy $$T = 1^{2026} + (\sqrt{4})^3 + 1^{2025} = 10$$.

*Có những bài toán chúng ta cần phải biến đổi khéo léo giả thiết và thế vào biểu thức để tính được giá trị của biểu thức như bài toán dưới đây:*

### Bài toán 7

Tính giá trị của biểu thức

$$P = \frac{\sqrt{x^3 + x^2 + 5x + 3} - 6}{\sqrt{x^3 - 2x^2 - 7x + 3}} \quad \text{tại } x = 1 + \sqrt[3]{2} + \sqrt[3]{4}.$$

**Hướng dẫn.** Ta có $$(\sqrt[3]{2} - 1)x = (\sqrt[3]{2} - 1)(1 + \sqrt[3]{2} + \sqrt[3]{4}) = 1$$, suy ra $$\sqrt[3]{2}x = x + 1$$, suy ra $$2x^3 = (x + 1)^3$$ hay $$x^3 = 3x^2 + 3x + 1$$.

Do đó:

$$P = \frac{\sqrt{x^3 + x^2 + 5x + 3} - 6}{\sqrt{x^3 - 2x^2 - 7x + 3}} = \frac{\sqrt{3x^2 + 3x + 1 + x^2 + 5x + 3} - 6}{\sqrt{3x^2 + 3x + 1 - 2x^2 - 7x + 3}}$$

$$= \frac{\sqrt{4x^2 + 8x + 4} - 6}{\sqrt{x^2 - 4x + 4}} = \frac{\sqrt{4(x + 1)^2} - 6}{\sqrt{(x - 2)^2}} = \frac{2\lvert x + 1 \rvert - 6}{\lvert x - 2 \rvert} = \frac{2(x + 1) - 6}{x - 2} = \frac{2x - 4}{x - 2} = 2$$

(do $$x = 1 + \sqrt[3]{2} + \sqrt[3]{4} > 2$$).

*Có những bài toán ngoài biến đổi giả thiết, ta phải biến đổi biểu thức để phù hợp với giả thiết rồi mới thế vào như bài toán sau:*

### Bài toán 8

Cho $$a > 0$$ thỏa mãn điều kiện $$4a^2 + \sqrt{2}(a - 1) = 0$$. Tính giá trị của biểu thức

$$T = \frac{a + 1}{\sqrt{a^4 + a + 1} - a^2}.$$

**Hướng dẫn.** Từ $$4a^2 + \sqrt{2}(a - 1) = 0$$ suy ra $$a^2 = \frac{\sqrt{2}(1 - a)}{4}$$ hay $$a^4 = \frac{a^2 - 2a + 1}{8}$$. Cũng từ giả thiết cho ta $$0 < a < 1$$.

Do đó:

$$T = \frac{a + 1}{\sqrt{a^4 + a + 1} - a^2} = \frac{(a + 1)\left(\sqrt{a^4 + a + 1} + a^2\right)}{\left(\sqrt{a^4 + a + 1} - a^2\right)\left(\sqrt{a^4 + a + 1} + a^2\right)} = \sqrt{a^4 + a + 1} + a^2$$

$$= \sqrt{\frac{a^2 - 2a + 1}{8} + a + 1} + \frac{\sqrt{2}(1 - a)}{4} = \sqrt{\frac{a^2 + 6a + 9}{8}} + \frac{1 - a}{2\sqrt{2}} = \frac{a + 3}{2\sqrt{2}} + \frac{1 - a}{2\sqrt{2}} = \sqrt{2}.$$

Bài toán này, dễ nhận ra giả thiết là một phương trình bậc hai ẩn $$a$$. Do đó, dễ dẫn tới việc giải phương trình này để tìm ra giá trị cụ thể của $$a$$ và thế vào biểu thức. Điều này sẽ dẫn tới hai vấn đề: Thứ nhất, phương trình có hai nghiệm $$a_1, a_2$$ trong khi biểu thức là một hàm số không chẵn, không lẻ, dẫn tới phải thế hai lần. Thứ hai, khi thế $$a$$ vào biểu thức có chứa mũ 4 sẽ rất khó tính ra kết quả.

*Nếu biểu thức yêu cầu tính giá trị đơn giản, ta có thể thế trực tiếp giá trị của biến (sau khi rút gọn) vào biểu thức và tính như bài toán dưới đây:*

### Bài toán 9

Cho $$x = \sqrt{4 - \sqrt{10 - 2\sqrt{5}}} - \sqrt{4 + \sqrt{10 - 2\sqrt{5}}} + \sqrt{2}\left(\sqrt{2 + \sqrt{3}} + \sqrt{14 - 5\sqrt{3}}\right)$$. Tính giá trị của biểu thức $$T = x^2 - 14x + 45$$.

**Hướng dẫn.** Ta có

$$x = \sqrt{4 - \sqrt{10 - 2\sqrt{5}}} - \sqrt{4 + \sqrt{10 - 2\sqrt{5}}} + \sqrt{4 + 2\sqrt{3}} + \sqrt{28 - 10\sqrt{3}}$$

$$= \sqrt{4 - \sqrt{10 - 2\sqrt{5}}} - \sqrt{4 + \sqrt{10 - 2\sqrt{5}}} + \sqrt{(\sqrt{3} + 1)^2} + \sqrt{(5 - \sqrt{3})^2},$$

suy ra $$x - 6 = \sqrt{4 - \sqrt{10 - 2\sqrt{5}}} - \sqrt{4 + \sqrt{10 - 2\sqrt{5}}} < 0$$.

Suy ra $$(x - 6)^2 = 8 - 2\sqrt{16 - 10 + 2\sqrt{5}} = 8 - 2\sqrt{(\sqrt{5} + 1)^2} = 6 - 2\sqrt{5} = (\sqrt{5} - 1)^2$$.

Suy ra $$x - 6 = 1 - \sqrt{5}$$ hay $$x = 7 - \sqrt{5}$$.

Do đó $$T = x^2 - 14x + 45 = (7 - \sqrt{5})^2 - 14(7 - \sqrt{5}) + 45 = 54 - 14\sqrt{5} - 98 + 14\sqrt{5} + 45 = 1$$.

### Bài toán 10

Tính giá trị biểu thức $$A = x^3 + y^3 - 3(x + y)$$, biết rằng $$x = \sqrt[3]{3 + 2\sqrt{2}} + \sqrt[3]{3 - 2\sqrt{2}}$$ và $$y = \sqrt[3]{17 + 12\sqrt{2}} + \sqrt[3]{17 - 12\sqrt{2}}$$.

*(Trích đề thi HSG lớp 9, tỉnh Bình Định, năm học 2018 – 2019)*

**Hướng dẫn.** Ta có

$$x^3 = 3 + 2\sqrt{2} + 3 - 2\sqrt{2} + 3\sqrt[3]{(3 + 2\sqrt{2})(3 - 2\sqrt{2})} \cdot x = 6 + 3x.$$

$$y^3 = 17 + 12\sqrt{2} + 17 - 12\sqrt{2} + 3\sqrt[3]{(17 + 12\sqrt{2})(17 - 12\sqrt{2})} \cdot y = 34 + 3y.$$

Vậy $$A = 6 + 3x + 34 + 3y - 3(x + y) = 40$$.

### Bài toán 11

Tính giá trị của biểu thức $$Q = \frac{2x - 3\sqrt{x} - 2}{\sqrt{x} - 2}$$ khi $$x = 2020 - 2\sqrt{2019}$$.

*(Trích đề thi vào lớp 10, THPT chuyên Nguyễn Tất Thành, tỉnh Kon Tum, năm học 2019 – 2020)*

**Hướng dẫn.** Điều kiện xác định: $$x \ge 0, x \ne 4$$.

Ta có $$x = (\sqrt{2019} - 1)^2$$ nên $$\sqrt{x} = \sqrt{2019} - 1$$.

$$Q = \frac{2x - 3\sqrt{x} - 2}{\sqrt{x} - 2} = \frac{(2\sqrt{x} + 1)(\sqrt{x} - 2)}{\sqrt{x} - 2} = 2\sqrt{x} + 1 = 2(\sqrt{2019} - 1) + 1 = 2\sqrt{2019} - 1.$$

### Bài toán 12

Tính giá trị biểu thức $$P = x^3(x^2 + 3x + 9)^3$$ khi $$x = \sqrt[3]{2 + 2\sqrt{3}} + \sqrt[3]{2 - 2\sqrt{3}} - 1$$.

*(Trích đề thi vào lớp 10 chuyên toán, tỉnh Tiền Giang, năm học 2019 – 2020)*

**Hướng dẫn.** Ta có $$x + 1 = \sqrt[3]{2 + 2\sqrt{3}} + \sqrt[3]{2 - 2\sqrt{3}}$$

$$\Rightarrow (x + 1)^3 = 4 - 6(x + 1) \Rightarrow x^3 + 3x^2 + 9x = -3.$$

$$P = x^3(x^2 + 3x + 9)^3 = (x^3 + 3x^2 + 9x)^3 = -27.$$

### Bài toán 13

Tính giá trị biểu thức $$B = (x^2 + 4x - 2)^{2019}$$ tại $$x = \frac{(\sqrt{3} - 1)\sqrt[3]{10 + 6\sqrt{3}}}{\sqrt{21 + 4\sqrt{5}} + 3}$$.

*(Trích đề thi vào lớp 10 chuyên toán, tỉnh Sơn La, năm học 2019 – 2020)*

**Hướng dẫn.** Ta có

$$x = \frac{(\sqrt{3} - 1)\sqrt[3]{10 + 6\sqrt{3}}}{\sqrt{21 + 4\sqrt{5}} + 3} = \frac{(\sqrt{3} - 1)\sqrt[3]{(\sqrt{3} + 1)^3}}{\sqrt{(2\sqrt{5} + 1)^2} + 3} = \frac{2}{2(\sqrt{5} + 2)} = \frac{1}{\sqrt{5} + 2} = \sqrt{5} - 2.$$

Suy ra $$x^2 + 4x - 2 = -1$$. Do đó $$B = -1$$.

### Bài toán 14

Cho biểu thức

$$A = \left(1 - \frac{2\sqrt{a}}{a + 1}\right) : \left(\frac{1}{\sqrt{a} + 1} - \frac{2\sqrt{a}}{a\sqrt{a} + \sqrt{a} + a + 1}\right)$$

với $$a \ge 0$$. Tính giá trị của biểu thức $$A$$ khi $$a = 2027 - 2\sqrt{2026}$$.

**Hướng dẫn.** Ta có

$$A = \frac{a - 2\sqrt{a} + 1}{a + 1} : \left(\frac{1}{\sqrt{a} + 1} - \frac{2\sqrt{a}}{(a + 1)(\sqrt{a} + 1)}\right) = \frac{(\sqrt{a} - 1)^2}{a + 1} : \frac{a + 1 - 2\sqrt{a}}{(\sqrt{a} + 1)(a + 1)} = \frac{(\sqrt{a} - 1)^2(\sqrt{a} + 1)(a + 1)}{(a + 1)(\sqrt{a} - 1)^2} = \sqrt{a} + 1.$$

Khi $$a = 2027 - 2\sqrt{2026} = (\sqrt{2026} - 1)^2$$ thì $$A = \sqrt{2026}$$.

### Bài toán 15

Cho biểu thức

$$A = \left(\frac{\sqrt{a} + 1}{\sqrt{a} - 1} - \frac{\sqrt{a} - 1}{\sqrt{a} + 1} + a\sqrt{a}\right)\left(\sqrt{a} - \frac{1}{\sqrt{a}}\right)$$

với $$a > 0, a \ne 1$$. Tính giá trị của $$A$$ khi $$a = (4 + \sqrt{15})(\sqrt{10} - \sqrt{6})\sqrt{4 - \sqrt{15}}$$.

**Hướng dẫn.** Rút gọn $$A$$ ta được $$A = 4a$$.

$$a = \sqrt{2}(\sqrt{5} - \sqrt{3})\sqrt{(4 + \sqrt{15})^2(4 - \sqrt{15})} = \sqrt{2}(\sqrt{5} - \sqrt{3})\sqrt{4 + \sqrt{15}} = (\sqrt{5} - \sqrt{3})\sqrt{8 + 2\sqrt{15}} = (\sqrt{5} - \sqrt{3})(\sqrt{5} + \sqrt{3}) = 2.$$

Vậy $$A = 8$$.

### Bài toán 16

Cho biểu thức

$$N = \frac{a}{\sqrt{ab} + b} + \frac{b}{\sqrt{ab} - a} - \frac{a + b}{\sqrt{ab}}$$

với $$ab > 0, a \ne b$$. Tính $$N$$ khi $$a = \sqrt{4 + 2\sqrt{3}}, b = \sqrt{4 - 2\sqrt{3}}$$.

**Hướng dẫn.**

$$N = \frac{a(\sqrt{ab} - a) + b(\sqrt{ab} + b)}{(\sqrt{ab} + b)(\sqrt{ab} - a)} - \frac{a + b}{\sqrt{ab}} = \frac{(a + b)\sqrt{ab} + b^2 - a^2}{ab + b\sqrt{ab} - a\sqrt{ab} - ab} - \frac{a + b}{\sqrt{ab}}$$

$$= \frac{(a + b)\sqrt{ab} + (b - a)(b + a)}{\sqrt{ab}(b - a)} - \frac{a + b}{\sqrt{ab}} = \frac{(a + b)(\sqrt{ab} + b - a)}{\sqrt{ab}(b - a)} - \frac{a + b}{\sqrt{ab}}$$

$$= \frac{(a + b)(\sqrt{ab} + b - a) - (b^2 - a^2)}{\sqrt{ab}(b - a)} = \frac{(a + b)\sqrt{ab} + b^2 - a^2 - b^2 + a^2}{\sqrt{ab}(b - a)}$$

$$= \frac{(a + b)\sqrt{ab}}{\sqrt{ab}(b - a)} = \frac{a + b}{b - a} = \frac{\sqrt{3} + 1 + \sqrt{3} - 1}{\sqrt{3} - 1 - \sqrt{3} - 1} = -\sqrt{3}.$$

### Bài toán 17

Cho biểu thức

$$Q = \frac{x\sqrt{x} - 3}{x - 2\sqrt{x} - 3} - \frac{2(\sqrt{x} - 3)}{\sqrt{x} + 1} + \frac{\sqrt{x} + 3}{3 - \sqrt{x}}$$

với $$x \ge 0, x \ne 9$$. Tính giá trị của $$Q$$ khi $$x = 14 - 6\sqrt{5}$$.

**Hướng dẫn.**

$$Q = \frac{x\sqrt{x} - 3}{(\sqrt{x} + 1)(\sqrt{x} - 3)} - \frac{2(\sqrt{x} - 3)}{\sqrt{x} + 1} - \frac{\sqrt{x} + 3}{\sqrt{x} - 3} = \frac{x\sqrt{x} - 3 - 2(\sqrt{x} - 3)^2 - (\sqrt{x} + 3)(\sqrt{x} + 1)}{(\sqrt{x} + 1)(\sqrt{x} - 3)}$$

$$= \frac{x\sqrt{x} + 8\sqrt{x} - 3x - 24}{(\sqrt{x} + 1)(\sqrt{x} - 3)} = \frac{(x + 8)(\sqrt{x} - 3)}{(\sqrt{x} + 1)(\sqrt{x} - 3)} = \frac{x + 8}{\sqrt{x} + 1}.$$

Thay $$x = 14 - 6\sqrt{5} = (3 - \sqrt{5})^2$$ vào $$Q$$ ta được $$Q = \frac{58 - 2\sqrt{5}}{11}$$.

### Bài toán 18

Cho biểu thức

$$A = \frac{1}{\sqrt{x} + 2} - \frac{5}{x - \sqrt{x} - 6} - \frac{\sqrt{x} - 2}{3 - \sqrt{x}}$$

với $$x \ge 0, x \ne 9$$. Tính giá trị của biểu thức $$A$$ khi $$x = \sqrt{\sqrt{5} - \sqrt{3 + \sqrt{29 + 12\sqrt{5}}} + 10}$$.

*(Trích đề thi HSG huyện Điện Biên, năm học 2020 – 2021)*

**Hướng dẫn.**

$$A = \frac{1}{\sqrt{x} + 2} - \frac{5}{(\sqrt{x} + 2)(\sqrt{x} - 3)} + \frac{\sqrt{x} - 2}{\sqrt{x} - 3} = \frac{\sqrt{x} - 3 - 5 + (\sqrt{x} - 2)(\sqrt{x} + 2)}{(\sqrt{x} + 2)(\sqrt{x} - 3)}$$

$$= \frac{x + \sqrt{x} - 12}{(\sqrt{x} + 2)(\sqrt{x} - 3)} = \frac{(\sqrt{x} - 3)(\sqrt{x} + 4)}{(\sqrt{x} + 2)(\sqrt{x} - 3)} = \frac{\sqrt{x} + 4}{\sqrt{x} + 2}.$$

$$x = \sqrt{\sqrt{5} - \sqrt{3 + \sqrt{(2\sqrt{5} + 3)^2}} + 10} = \sqrt{\sqrt{5} - \sqrt{6 + 2\sqrt{5}} + 10} = \sqrt{\sqrt{5} - \sqrt{5} - 1 + 10} = 3.$$

Thay $$x = 3$$ vào biểu thức $$A$$ ta được $$A = \frac{\sqrt{3} + 4}{\sqrt{3} + 2} = 5 - 2\sqrt{3}$$.

### Bài toán 19

Cho biểu thức

$$P = \frac{(a + 1)^2(a - 2) + (a^2 - 1)\sqrt{a^2 - 4}}{(a - 1)^2(a + 2) + (a^2 - 1)\sqrt{a^2 - 4}} \cdot \sqrt{\frac{a + 2}{a - 2}}$$

với $$a < -2$$ hoặc $$a > 2$$. Tính giá trị của biểu thức $$P$$ khi $$a = \frac{\sqrt{2}\left(\sqrt{\sqrt{5} + 2} + \sqrt{\sqrt{5} - 2}\right)}{\sqrt{\sqrt{5} + 1}} + 5$$.

**Hướng dẫn.** Đặt $$t = \frac{\sqrt{2}\left(\sqrt{\sqrt{5} + 2} + \sqrt{\sqrt{5} - 2}\right)}{\sqrt{\sqrt{5} + 1}} > 0$$ ta có

$$t^2 = 2\left(\frac{\sqrt{\sqrt{5} + 2} + \sqrt{\sqrt{5} - 2}}{\sqrt{\sqrt{5} + 1}}\right)^2 = \frac{4(\sqrt{5} + 1)}{\sqrt{5} + 1} = 4$$

suy ra $$t = 2$$ dẫn đến $$a = 7$$. Với $$a = 7 > 2$$ ta có

$$P = \frac{(a + 1)\sqrt{a - 2}\left[(a + 1)\sqrt{a - 2} + (a - 1)\sqrt{a + 2}\right]}{(a - 1)\sqrt{a + 2}\left[(a - 1)\sqrt{a + 2} + (a + 1)\sqrt{a - 2}\right]} \cdot \sqrt{\frac{a + 2}{a - 2}} = \frac{a + 1}{a - 1} = \frac{7 + 1}{7 - 1} = \frac{4}{3}.$$

### Bài toán 20

Cho biểu thức

$$A = \frac{\sqrt{x + 2 - 4\sqrt{x - 2}} + \sqrt{x + 2 + 4\sqrt{x - 2}}}{\sqrt{\frac{4}{x^2} - \frac{4}{x} + 1}}$$

với $$x > 2$$. Tính giá trị của biểu thức $$A$$ khi $$x = \frac{\sqrt{5} + \sqrt{14 - 6\sqrt{5}}}{(\sqrt{5} + 2)\sqrt[3]{17\sqrt{5} - 38}}$$.

**Hướng dẫn.** Ta có

$$A = \frac{\sqrt{(\sqrt{x - 2} - 2)^2} + \sqrt{(\sqrt{x - 2} + 2)^2}}{\sqrt{\left(\frac{x - 2}{x}\right)^2}} = \frac{x\left(\lvert \sqrt{x - 2} - 2 \rvert + \sqrt{x - 2} + 2\right)}{x - 2}.$$

- Với $$2 < x < 6$$ thì $$A = \frac{x(2 - \sqrt{x - 2} + \sqrt{x - 2} + 2)}{x - 2} = \frac{4x}{x - 2}$$.
- Với $$x \ge 6$$ thì $$A = \frac{x(\sqrt{x - 2} - 2 + \sqrt{x - 2} + 2)}{x - 2} = \frac{2x\sqrt{x - 2}}{x - 2}$$.

Ta có

$$x = \frac{\sqrt{5} + \sqrt{14 - 6\sqrt{5}}}{(\sqrt{5} + 2)\sqrt[3]{17\sqrt{5} - 38}} = \frac{\sqrt{5} + \sqrt{(3 - \sqrt{5})^2}}{(\sqrt{5} + 2)\sqrt[3]{(\sqrt{5} - 2)^3}} = \frac{\sqrt{5} + 3 - \sqrt{5}}{(\sqrt{5} + 2)(\sqrt{5} - 2)} = 3.$$

Do đó $$A = \frac{4 \cdot 3}{3 - 2} = 12$$.

### Bài toán 21

Cho đa thức $$P(x) = x^5 - 3x^4 + 4x^3 + ax^2 + 3x - 3$$ trong đó $$a$$ là số thực. Tính $$P(1)$$ biết $$P(1 + \sqrt[3]{2}) = 0$$.

*(Trích đề thi vào lớp 10 chuyên Toán, tỉnh Hải Dương, năm học 2025 – 2026)*

**Hướng dẫn.** Ta có $$P(x) = x^5 - 3x^4 + 4x^3 + ax^2 + 3x - 3 = (x^2 + 1)(x^3 - 3x^2 + 3x - 3) + (a + 6)x^2$$.

Đặt $$k = 1 + \sqrt[3]{2}$$ thì ta có $$(k - 1)^3 = 2$$ hay $$k^3 - 3k^2 + 3k - 3 = 0$$.

Từ $$P(1 + \sqrt[3]{2}) = 0$$ ta có $$(k^2 + 1)(k^3 - 3k^2 + 3k - 3) + (a + 6)k^2 = 0 \Leftrightarrow a = -6$$.

Suy ra $$P(x) = x^5 - 3x^4 + 4x^3 - 6x^2 + 3x - 3$$ và ta có được $$P(1) = -4$$.

### Bài toán 22

Cho biểu thức

$$Q = \frac{\sqrt{x}}{\sqrt{x} - 1} + \frac{\sqrt{x} + 1}{\sqrt{x} - 3} - \frac{x - \sqrt{x} - 2}{x - 4\sqrt{x} + 3}$$

với $$x \ge 0, x \ne 1, x \ne 9$$. Tính giá trị của biểu thức $$Q$$ khi $$x = 11 + 6\sqrt{2}$$.

*(Trích đề thi vào lớp 10 chuyên Toán, tỉnh Quảng Ngãi, năm học 2025 – 2026)*

**Hướng dẫn.** Rút gọn được $$Q = \frac{\sqrt{x} - 1}{\sqrt{x} - 3}$$. Thay $$x = 11 + 6\sqrt{2} = (3 + \sqrt{2})^2$$ vào biểu thức $$Q$$ ta được $$Q = \sqrt{2} + 1$$.

### Bài toán 23

Cho $$a, b$$ là các số thực dương khác nhau thỏa mãn $$a - b = \sqrt{2025 - b^2} - \sqrt{2025 - a^2}$$. Tính giá trị của biểu thức $$A = a^2 + b^2$$.

*(Trích đề thi vào lớp 10 chuyên Toán, tỉnh Phú Thọ, năm học 2025 – 2026)*

**Hướng dẫn.** Ta có

$$(a - b)\left(\sqrt{2025 - b^2} + \sqrt{2025 - a^2}\right) = \left(\sqrt{2025 - b^2} - \sqrt{2025 - a^2}\right)\left(\sqrt{2025 - b^2} + \sqrt{2025 - a^2}\right) = a^2 - b^2$$

$$\Rightarrow a + b = \sqrt{2025 - b^2} + \sqrt{2025 - a^2} \Rightarrow a = \sqrt{2025 - b^2}.$$

Từ đó suy ra $$A = a^2 + b^2 = 2025$$.

### Bài toán 24

Cho $$x, y, z$$ là các số thực dương thỏa mãn $$xyz = 1$$. Tính giá trị của biểu thức

$$P = \frac{\sqrt{x}}{\sqrt{xy} + \sqrt{x} + 1} + \frac{\sqrt{y}}{\sqrt{yz} + \sqrt{y} + 1} + \frac{\sqrt{z}}{\sqrt{xz} + \sqrt{z} + 1}.$$

*(Trích đề thi vào lớp 10 chuyên Toán, tỉnh Bạc Liêu, năm học 2025 – 2026)*

**Hướng dẫn.** Với $$x, y, z$$ là các số thực dương thỏa mãn $$xyz = 1$$, ta có

$$P = \frac{\sqrt{xz}}{\sqrt{xyz} + \sqrt{xz} + \sqrt{z}} + \frac{\sqrt{yxz}}{\sqrt{xyz^2} + \sqrt{yxz} + \sqrt{xz}} + \frac{\sqrt{z}}{\sqrt{xz} + \sqrt{z} + 1}$$

$$= \frac{\sqrt{xz}}{1 + \sqrt{xz} + \sqrt{z}} + \frac{1}{\sqrt{z} + 1 + \sqrt{xz}} + \frac{\sqrt{z}}{\sqrt{xz} + \sqrt{z} + 1} = 1.$$

### Bài toán 25

Cho $$a, b$$ là các số thực dương thỏa mãn $$(a - b)(a + b) = 1$$. Tính giá trị của biểu thức

$$P = \sqrt{(4a + 5)^2 + 9b^2} - \sqrt{(4a - 5)^2 + 9b^2}.$$

*(Trích đề thi vào lớp 10 chuyên Toán, TP Hồ Chí Minh, năm học 2025 – 2026)*

**Hướng dẫn.** Từ $$(a - b)(a + b) = 1$$ ta có $$b^2 = a^2 - 1$$, suy ra $$a > 1$$. Khi đó

$$P = \sqrt{25a^2 + 40a + 16} - \sqrt{25a^2 - 40a + 16} = \sqrt{(5a + 4)^2} - \sqrt{(5a - 4)^2} = 5a + 4 - 5a + 4 = 8.$$

**Kết luận.** Với dạng bài Tính giá trị của biểu thức có chứa căn, thường thì không quá khó nhưng đôi khi gây "hoảng" vì sự cồng kềnh và phức tạp của nó, tuy vậy kết quả sau khi tính toán thường là gọn gàng và khá đẹp. Đối với các bài toán dạng này, việc đầu tiên là ta cần xem xét điều kiện xác định của các biểu thức có trong bài (nếu cần), bước tiếp theo ta cần rút gọn các biểu thức cồng kềnh có trong đó, thường thì căn bậc hai thì ta nghĩ đến bình phương của một biểu thức nào đó dưới căn, căn bậc ba thì ta thường nghĩ tới lập phương của một biểu thức nào đó dưới căn,... đôi khi việc rút gọn là không cần thiết mà ta có thể bóc tách các đa thức trong biểu thức đã cho để thuận tiện hơn trong quá trình tính toán.

### Một số bài tập tự luyện

**Bài 1.** Cho $$x = \frac{\sqrt{4 + 2\sqrt{3}} - \sqrt{3}}{(\sqrt{5} + 2)\sqrt[3]{17\sqrt{5} - 38} - 2}$$. Tính giá trị của biểu thức $$P = (3x^4 - x^2 - 1)^{2025}$$.

**Bài 2.** Cho $$x = \frac{\sqrt{2 + \sqrt{3}} - \sqrt{2 - \sqrt{3}}}{\sqrt{2}}$$. Tính giá trị của biểu thức $$P = (1 + 3x^3 - 3x^5)^{2025}$$.

**Bài 3.** Cho $$x = \sqrt{2 + \sqrt{3}} - \sqrt{\frac{\sqrt[3]{6\sqrt{3} - 10}}{\sqrt{3} + 1}}$$. Tính giá trị của $$T = (x^4 + x^3 - x^2 - 2x - 1)^{2025}$$.

**Bài 4.** Tính giá trị của biểu thức $$P = \frac{4(x + 1)x^{2026} - 2x^{2025} + 2x + 1}{2x^2 + 3x}$$ với $$x = \sqrt{\frac{1}{2\sqrt{3} - 2} - \frac{3}{2\sqrt{3} + 2}}$$.

**Bài 5.** Cho $$x = \sqrt[3]{5 + 2\sqrt{13}} + \sqrt[3]{5 - 2\sqrt{13}}$$. Tính giá trị biểu thức $$P = \frac{x^4 - 4x^3 + x^2 + 6x + 12}{x^2 - 2x + 12}$$.

**Bài 6.** Tính giá trị của biểu thức $$T = (10x^2 - 30x + 11)^{2026} + \frac{(2x^2 - 6x + 3)^{2025}}{x^5 - 3x^4 + x^3 - 1}$$ khi $$x = \frac{\sqrt{41 - 12\sqrt{5}} + \sqrt{29 - 12\sqrt{5}}}{2}$$.

**Bài 7.** Cho $$x = \sqrt{\frac{2\sqrt{10} + 3\sqrt{5} - 2\sqrt{2} - 3}{\sqrt{5} - 1}}$$. Tính giá trị của $$A = \frac{x^{2026} + 3x - 1 - x^{2024}(2x + 1)}{x^3 - 3x^2 + 2x + 1}$$.
