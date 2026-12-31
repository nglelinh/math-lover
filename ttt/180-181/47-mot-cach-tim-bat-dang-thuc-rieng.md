---
layout: ttt_article
title: "Một cách tìm bất đẳng thức riêng"
issue: "180-181"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "Nguyễn Đức Trường (GV. THCS Đa Tốn, Gia Lâm, Hà Nội)"
pages: "47-49"
order: 47
---

*Trong kì thi học sinh giỏi Toán lớp 9, thành phố Hà Nội, năm học 2012 – 2013 có một bài toán như sau:*

### Bài toán 1

Cho ba số thực dương $$a, b, c$$ thỏa mãn $$\frac{1}{a} + \frac{2}{b} + \frac{3}{c} = 3$$. Chứng minh rằng

$$\frac{27a^2}{c(c^2 + 9a^2)} + \frac{b^2}{a(4a^2 + b^2)} + \frac{8c^2}{b(9b^2 + 4c^2)} \ge \frac{3}{2}.$$

**Lời giải.** Đặt $$x = \frac{1}{a}$$, $$y = \frac{2}{b}$$, $$z = \frac{3}{c}$$ thì $$a = \frac{1}{x}$$, $$b = \frac{2}{y}$$, $$c = \frac{3}{z}$$ với $$x, y, z$$ đều dương, suy ra $$x + y + z = 3$$.

Bất đẳng thức cần chứng minh tương đương với

$$\frac{z^3}{x^2 + z^2} + \frac{x^3}{y^2 + x^2} + \frac{y^3}{z^2 + y^2} \ge \frac{3}{2}.$$

Ta sẽ chứng minh bất đẳng thức

$$\frac{z^3}{x^2 + z^2} \ge z - \frac{1}{2}x. \quad (1)$$

Thật vậy:

$$\frac{z^3}{x^2 + z^2} \ge z - \frac{1}{2}x \Leftrightarrow z^3 \ge (x^2 + z^2)\left(z - \frac{1}{2}x\right) \Leftrightarrow 2z^3 \ge 2z^3 - xz^2 + 2x^2z - x^3 \Leftrightarrow x(z - x)^2 \ge 0.$$

Bất đẳng thức cuối đúng, suy ra bất đẳng thức $$(1)$$ đúng. Đẳng thức xảy ra khi $$x = z$$.

Chứng minh tương tự, ta được

$$\frac{x^3}{y^2 + x^2} \ge x - \frac{1}{2}y, \quad (2) \qquad \frac{y^3}{z^2 + y^2} \ge y - \frac{1}{2}z. \quad (3)$$

Cộng theo vế của $$(1)$$, $$(2)$$, $$(3)$$, ta được

$$\frac{z^3}{x^2 + z^2} + \frac{x^3}{y^2 + x^2} + \frac{y^3}{z^2 + y^2} \ge \frac{x + y + z}{2} = \frac{3}{2}.$$

Đpcm. Đẳng thức xảy ra khi $$x = y = z = 1 \Leftrightarrow a = 1, b = 2, c = 3$$.

**Nhận xét.** Giải bài toán này cần có hai bước:

- **Bước 1.** Đặt ẩn phụ sao cho các ẩn mới có vai trò bình đẳng trong biểu thức.
- **Bước 2.** Chứng minh bất đẳng thức riêng $$(1)$$.

Bước này không tự nhiên, khó phát hiện. Làm thế nào để phát hiện ra bất đẳng thức riêng $$(1)$$? Chúng ta sẽ phân tích đề bài để tìm bất đẳng thức riêng.

Từ đề bài ta cần phải chứng minh bất đẳng thức

$$\frac{z^3}{x^2 + z^2} + \frac{x^3}{y^2 + x^2} + \frac{y^3}{z^2 + y^2} \ge \frac{x + y + z}{2}.$$

Căn cứ vào bậc của tử (bậc ba) và bậc của mẫu (bậc hai) ta dự đoán bất đẳng thức riêng có dạng

$$\frac{z^3}{x^2 + z^2} \ge \alpha z + \beta x, \quad (4)$$

$$\frac{x^3}{y^2 + x^2} \ge \alpha x + \beta y, \qquad \frac{y^3}{z^2 + y^2} \ge \alpha y + \beta z.$$

Từ đó, cộng theo vế của ba bất đẳng thức trên ta được

$$\frac{z^3}{x^2 + z^2} + \frac{x^3}{y^2 + x^2} + \frac{y^3}{z^2 + y^2} \ge (\alpha + \beta)(x + y + z) = 3(\alpha + \beta).$$

Ta sẽ chọn $$\alpha, \beta$$ sao cho $$\alpha + \beta = \frac{1}{2}$$. Thay $$\alpha = \frac{1}{2} - \beta$$ vào bất đẳng thức $$(4)$$ ta được

$$\frac{z^3}{x^2 + z^2} \ge \left(\frac{1}{2} - \beta\right)z + \beta x \Leftrightarrow z^3 \ge (x^2 + z^2)\left[\left(\frac{1}{2} - \beta\right)z + \beta x\right]. \quad (5)$$

Chúng ta lưu ý rằng dấu bằng xảy ra trong $$(4)$$ khi $$x = z$$ nên biến đổi $$(5)$$ trở thành

$$(z - x)\left[\left(\frac{1}{2} + \beta\right)z^2 + \frac{1}{2}xz + \beta x^2\right] \ge 0.$$

Để bất đẳng thức đúng với mọi $$x, z$$ thì nhân tử thứ hai phải chứa nhân tử $$(z - x)$$ tức là triệt tiêu khi $$z = x$$. Từ đó suy ra:

$$\left(\frac{1}{2} + \beta\right)x^2 + \frac{1}{2}x^2 + \beta x^2 = 0 \text{ với mọi } x > 0 \Leftrightarrow (1 + 2\beta)x^2 = 0 \text{ với mọi } x > 0.$$

Suy ra $$\beta = -\frac{1}{2}$$, từ đó tìm được $$\alpha = \frac{1}{2} - \left(-\frac{1}{2}\right) = 1$$.

Vậy bất đẳng thức riêng là $$\frac{z^3}{x^2 + z^2} \ge z - \frac{1}{2}x$$.

*Sau đây chúng ta xét một số bài toán khác mà trong lời giải có sử dụng bất đẳng thức riêng.*

### Bài toán 2

Cho ba số thực $$a, b, c$$ dương thỏa mãn $$a + b + c = \frac{1}{5}$$. Chứng minh rằng

$$\frac{41a^3 - b^3}{ab + 7a^2} + \frac{41b^3 - c^3}{bc + 7b^2} + \frac{41c^3 - a^3}{ca + 7c^2} \le 1.$$

**Phân tích đề bài, tìm bất đẳng thức riêng.** Từ đề bài ta sẽ chứng minh bất đẳng thức

$$\frac{41a^3 - b^3}{ab + 7a^2} + \frac{41b^3 - c^3}{bc + 7b^2} + \frac{41c^3 - a^3}{ca + 7c^2} \le 5(a + b + c).$$

Căn cứ vào bậc của tử (bậc ba) và bậc của mẫu (bậc hai) ta dự đoán bất đẳng thức riêng có dạng

$$\frac{41a^3 - b^3}{ab + 7a^2} \le \alpha a + \beta b, \quad (6)$$

$$\frac{41b^3 - c^3}{bc + 7b^2} \le \alpha b + \beta c, \qquad \frac{41c^3 - a^3}{ca + 7c^2} \le \alpha c + \beta a.$$

Từ đó, cộng theo vế của ba bất đẳng thức trên ta được

$$\frac{41a^3 - b^3}{ab + 7a^2} + \frac{41b^3 - c^3}{bc + 7b^2} + \frac{41c^3 - a^3}{ca + 7c^2} \le (\alpha + \beta)(a + b + c).$$

Ta chọn $$\alpha, \beta$$ sao cho $$\alpha + \beta = 5$$. Thay $$\beta = 5 - \alpha$$ vào bất đẳng thức $$(6)$$ ta được:

$$\frac{41a^3 - b^3}{ab + 7a^2} \le \alpha a + (5 - \alpha)b \Leftrightarrow (41a^3 - b^3) \le (ab + 7a^2)[\alpha a + (5 - \alpha)b]. \quad (7)$$

Dấu bằng xảy ra trong $$(6)$$ khi $$a = b$$ nên biến đổi $$(7)$$ trở thành

$$(a - b)\left[(7\alpha - 41)a^2 - (6 - \alpha)ab - b^2\right] \ge 0. \quad (8)$$

Để bất đẳng thức $$(8)$$ đúng với mọi $$a, b$$ thì nhân tử thứ hai phải chứa nhân tử $$(a - b)$$ tức là triệt tiêu khi $$a = b$$. Từ đó suy ra

$$(7\alpha - 41)a^2 - (6 - \alpha)a^2 - a^2 = 0 \text{ với mọi } a > 0 \Leftrightarrow (8\alpha - 48)a^2 = 0 \text{ với mọi } a > 0 \Leftrightarrow \alpha = 6.$$

Từ đó ta tìm được $$\beta = 5 - 6 = -1$$. Vậy bất đẳng thức riêng là

$$\frac{41a^3 - b^3}{ab + 7a^2} \le 6a - b.$$

### Bài toán 3

Cho ba số thực dương $$a, b, c$$. Chứng minh rằng

$$\frac{b}{a(a + b)} + \frac{c}{b(b + c)} + \frac{a}{c(c + a)} \ge \frac{1}{2}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right).$$

**Phân tích đề bài, tìm bất đẳng thức riêng.** Căn cứ vào bậc của tử (bậc nhất) và bậc của mẫu (bậc hai) ta dự đoán bất đẳng thức riêng có dạng

$$\frac{b}{a(a + b)} \ge \frac{\alpha}{a} + \frac{\beta}{b}, \quad (9)$$

$$\frac{c}{b(b + c)} \ge \frac{\alpha}{b} + \frac{\beta}{c}, \qquad \frac{a}{c(c + a)} \ge \frac{\alpha}{c} + \frac{\beta}{a}.$$

Từ đó, cộng theo từng vế của ba bất đẳng thức trên ta được

$$\frac{b}{a(a + b)} + \frac{c}{b(b + c)} + \frac{a}{c(c + a)} \ge (\alpha + \beta)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right).$$

Ta chọn $$\alpha, \beta$$ sao cho $$\alpha + \beta = \frac{1}{2}$$. Thay $$\beta = \frac{1}{2} - \alpha$$ vào bất đẳng thức $$(9)$$ rồi quy đồng mẫu số, khử mẫu rồi rút gọn ta được

$$(1 - \alpha)b^2 - \frac{1}{2}ab - \left(\frac{1}{2} - \alpha\right)a^2 \ge 0 \Leftrightarrow (b - a)\left[(1 - \alpha)(b + a) - \frac{1}{2}a\right] \ge 0. \quad (10)$$

Để bất đẳng thức $$(10)$$ đúng với mọi $$a, b$$ thì nhân tử thứ hai phải chứa nhân tử $$(a - b)$$ tức là triệt tiêu khi $$a = b$$. Từ đó suy ra

$$(1 - \alpha)(a + a) - \frac{1}{2}a = 0 \text{ với mọi } a > 0 \Leftrightarrow \alpha = \frac{3}{4} \Rightarrow \beta = \frac{1}{2} - \frac{3}{4} = -\frac{1}{4}.$$

Vậy bất đẳng thức riêng là

$$\frac{b}{a(a + b)} \ge \frac{3}{4a} - \frac{1}{4b}.$$

### Bài toán 4

Cho ba số thực $$x, y, z$$ không âm thỏa mãn $$x + y + z = \sqrt{6}$$. Chứng minh rằng

$$\sqrt{x^2 + 2y^2 + 3xy} + \sqrt{y^2 + 2z^2 + 3yz} + \sqrt{z^2 + 2x^2 + 3zx} \le 6.$$

**Phân tích đề bài, tìm bất đẳng thức riêng.** Từ đề bài ta sẽ chứng minh bất đẳng thức sau

$$\sqrt{6x^2 + 12y^2 + 18xy} + \sqrt{6y^2 + 12z^2 + 18yz} + \sqrt{6z^2 + 12x^2 + 18zx} \le 6(x + y + z).$$

Căn cứ vào bậc của biểu thức trong dấu căn ở vế trái, ta dự đoán bất đẳng thức riêng có dạng

$$\sqrt{6x^2 + 12y^2 + 18xy} \le \alpha x + \beta y, \quad (11)$$

$$\sqrt{6y^2 + 12z^2 + 18yz} \le \alpha y + \beta z, \qquad \sqrt{6z^2 + 12x^2 + 18zx} \le \alpha z + \beta x,$$

với $$\alpha \ge 0, \beta \ge 0$$.

Từ đó, cộng theo từng vế của ba bất đẳng thức trên ta được

$$\sqrt{6x^2 + 12y^2 + 18xy} + \sqrt{6y^2 + 12z^2 + 18yz} + \sqrt{6z^2 + 12x^2 + 18zx} \le (\alpha + \beta)(x + y + z).$$

Ta chọn $$\alpha, \beta$$ sao cho $$\alpha + \beta = 6$$. Thay $$\beta = 6 - \alpha$$ vào bất đẳng thức $$(11)$$ ta được $$\sqrt{6x^2 + 12y^2 + 18xy} \le \alpha x + (6 - \alpha)y$$.

Bình phương hai vế và biến đổi ta được

$$(x - y)\left[(\alpha^2 - 6)x - (\alpha^2 - 12\alpha + 24)y\right] \ge 0. \quad (12)$$

Để bất đẳng thức $$(12)$$ đúng với mọi $$x, y$$ thì nhân tử thứ hai phải chứa nhân tử $$(x - y)$$ tức là triệt tiêu khi $$x = y$$. Từ đó suy ra

$$(\alpha^2 - 6)x - (\alpha^2 - 12\alpha + 24)x = 0 \text{ với mọi } x \ge 0 \Leftrightarrow \alpha = \frac{5}{2} \Rightarrow \beta = 6 - \frac{5}{2} = \frac{7}{2}.$$

Vậy bất đẳng thức riêng là

$$\sqrt{6x^2 + 12y^2 + 18xy} \le \frac{5x}{2} + \frac{7y}{2}.$$

### Bài tập tự luyện

*Với các kĩ thuật tìm bất đẳng thức riêng như đã trình bày, các bạn hãy giải các bài tập sau nhé:*

**Bài 1.** Cho $$x, y, z$$ là các số thực không âm thỏa mãn $$xy + yz + zx = 1$$. Chứng minh rằng

$$x\sqrt{2y^2 + 3z^2} + y\sqrt{2z^2 + 3x^2} + z\sqrt{2x^2 + 3y^2} \ge \sqrt{5}.$$

**Bài 2.** Cho $$x, y, z$$ là các số dương thỏa mãn $$x + 2y + 3z = \frac{1}{4}$$. Tìm giá trị lớn nhất của biểu thức

$$M = \frac{232y^3 - x^3}{2xy + 24y^2} + \frac{783z^3 - 8y^3}{6yz + 54z^2} + \frac{29x^3 - 27z^3}{3xz + 6x^2}.$$

**Bài 3.** Cho $$a, b, c$$ là các số dương. Chứng minh rằng

$$\frac{a^3}{a^2 + 3ab + b^2} + \frac{b^3}{b^2 + 3bc + c^2} + \frac{c^3}{c^2 + 3ca + a^2} \ge \frac{a + b + c}{5}.$$

**Bài 4.** Cho ba số thực $$x, y, z$$ không âm. Chứng minh rằng

$$\sqrt{x^2 + y^2 + 3xy} + \sqrt{y^2 + z^2 + 3yz} + \sqrt{z^2 + x^2 + 3zx} \le \sqrt{5}(x + y + z).$$

**Bài 5.** Cho $$a, b, c, d$$ là các số dương thỏa mãn $$ab + bc + cd + da = 4$$. Chứng minh rằng

$$\frac{a^4}{a^3 + 2b^3} + \frac{b^4}{b^3 + 2c^3} + \frac{c^4}{c^3 + 2d^3} + \frac{d^4}{d^3 + 2a^3} \ge \frac{4}{3}.$$
