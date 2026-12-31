---
layout: ttt_article
title: "Một số bài toán về chứng minh sự tồn tại trong số học"
issue: "276"
section: "Giải toán thế nào?"
author: "Nguyễn Tiến Lâm (CLB Toán A1, Hà Nội)"
pages: "2–5"
permalink: /ttt/276/02-mot-so-bai-toan-ve-chung-minh-su-ton-tai-trong-so-hoc/
---

*Bài viết này trình bày một số cách tiếp cận với các bài toán chứng minh sự tồn tại trong số học. Ba cách tiếp cận chính là chỉ ra trực tiếp, xây dựng sự tồn tại bằng quy nạp và phản chứng.*

### 1. Chỉ ra trực tiếp

**Bài toán 1.** Chứng minh rằng với mọi số tự nhiên $$n > 2$$ thì giữa $$n$$ và $$n!$$ có ít nhất một số nguyên tố $$p$$.

**Lời giải.** Xét số $$n! - 1 < n!$$. Vì $$n > 2$$ nên $$n! \ge 2n > n + 1$$ kéo theo $$n! - 1 > n > 2$$. Gọi $$p$$ là một ước nguyên tố của $$n! - 1$$, thế thì $$p < n!$$. Vì $$(n! - 1, n) = 1$$ nên $$p$$ không là ước của $$n!$$. Do đó $$p > n$$.

Như vậy $$n < p < n!$$ tức là tồn tại một số nguyên tố nằm giữa $$n$$ và $$n!$$.

**Bài toán 2.** Chứng minh rằng tồn tại 2026 số nguyên dương liên tiếp đều là hợp số.

**Lời giải.** Chọn 2026 số liên tiếp $$2027! + 2$$, $$2027! + 3$$, $$\dots$$, $$2027! + 2027$$ thì tất cả các số này đều là hợp số.

**Bài toán 3.** Chứng minh rằng tồn tại vô hạn số nguyên dương $$n$$ sao cho $$n!$$ chia hết cho $$n^2 + 4$$.

**Phân tích.** Quan sát thì số chia là bậc hai $$n^2 + 4 > n$$ nên $$n^2 + 4$$ không xuất hiện trong $$n!$$. Do đó cần phải chọn $$n$$ sao cho $$n^2 + 4$$ có thể phân tích thành tích của các thừa số phân biệt không vượt quá $$n!$$.

**Lời giải.** Chọn $$n = a^2$$ với $$a \in \mathbb{N}^*$$ và $$a \equiv 1 \pmod{5}$$. Thế thì

$$n^2 + 4 = a^4 + 4 = (a^2 - 2a + 2)(a^2 + 2a + 2) = 5(a^2 - 2a + 2) \cdot \frac{a^2 + 2a + 2}{5}.$$

Nhận thấy với $$a \ge 100$$ thì

$$5 < \frac{a^2 + 2a + 2}{5} < a^2 - 2a + 2 < a^2$$

nên các thừa số $$5$$, $$\frac{a^2 + 2a + 2}{5}$$, $$a^2 - 2a + 2$$ đều xuất hiện trong $$n! = (a^2)!$$. Điều này có nghĩa là $$n!$$ chia hết cho $$n^2 + 4$$.

**Bài toán 4.** Chứng minh rằng tồn tại vô hạn số nguyên dương $$x, y, z$$ thỏa mãn $$x^{2015} + y^{2015} = z^{2016}$$.

**Lời giải.**

*Cách 1.* Chọn $$x = a^{2015} + 1$$, $$y = a(a^{2015} + 1)$$ với $$a$$ nguyên dương tùy ý thì $$x^{2015} + y^{2015} = (a^{2015} + 1)^{2016}$$. Từ đó chỉ cần chọn $$z = a^{2015} + 1$$.

*Cách 2.* Chọn $$x = y = 2^n$$, $$z = 2^m$$ với $$m, n \in \mathbb{N}$$ thì $$x^{2015} + y^{2015} = 2^{2015n + 1}$$ và $$z^{2016} = 2^{2016m}$$.

Khi đó chỉ cần chọn $$m, n$$ sao cho $$2015n + 1 = 2016m = 2015m + m$$.

Từ đẳng thức trên suy ra $$m \equiv 1 \pmod{2015}$$ tức $$m = 2015k + 1$$, suy ra $$n = 2016k + 1$$.

Do đó nếu chọn $$m = 2015k + 1$$, $$n = 2016k + 1$$ với $$k$$ nguyên dương tùy ý thì $$2015n + 1 = 2016m$$. Vì $$k$$ có thể chọn tùy ý nên tồn tại vô hạn $$m, n$$.

*Cách 3.* Ta chỉ ra một nghiệm của phương trình là $$(2, 2, 2)$$ vì $$2^{2015} + 2^{2015} = 2^{2016}$$.

Nếu $$(x, y, z)$$ là một nghiệm của phương trình thì bằng cách nhân cả hai vế của phương trình với $$k^{[2015, 2016]} = k^{2015 \cdot 2016}$$ với $$k$$ nguyên dương tùy ý, ta suy ra $$(k^{2016}x, k^{2016}y, k^{2015}z)$$ cũng là một nghiệm của phương trình. Từ đó phương trình đã cho có vô hạn nghiệm.

**Bài toán 5.** Chứng minh rằng tồn tại vô hạn số nguyên dương $$x, y, z, w$$ thỏa mãn $$x^2 + y^3 + z^5 = w^8$$.

**Lời giải.** Cũng tương tự như trên, ta chỉ ra một nghiệm cụ thể của phương trình.

Chú ý là $$2^a + 2^a + 2^{a + 1} = 2^{a + 2}$$. Nếu chọn $$a = 54$$ thì $$2 \mid a$$, $$3 \mid a$$, $$5 \mid a + 1$$, $$8 \mid a + 2$$.

Do đó tồn tại $$x = 2^{27}$$, $$y = 2^{18}$$, $$z = 2^{11}$$, $$w = 2^7$$ để $$x^2 + y^3 + z^5 = w^8$$.

Hơn nữa, nếu bộ nghiệm $$(x, y, z, w)$$ thỏa mãn phương trình thì bằng cách nhân cả hai vế với $$k^{[2, 3, 5, 8]} = k^{120}$$ thì bộ $$(k^{60}x, k^{40}y, k^{24}z, k^{15}w)$$ cũng thỏa mãn, trong đó $$k$$ là số nguyên dương tùy ý.

**Bài toán 6.** Chứng minh rằng với mỗi số nguyên dương $$n$$, luôn tồn tại các số nguyên dương $$x, y, z$$ thỏa mãn $$x^2 + y^2 + z^2 = 6^n$$.

**Lời giải.** Ta có $$6 = 1^2 + 1^2 + 2^2$$ và $$6^2 = 2^2 + 4^2 + 4^2$$.

Thế thì

$$6^3 = 6^2 \cdot 6 = (6 \cdot 1)^2 + (6 \cdot 1)^2 + (6 \cdot 2)^2, \dots$$

Nếu xây dựng được cho các trường hợp $$n - 2, n - 1$$ thì xây dựng được cho trường hợp $$n$$.

Thật vậy, nếu $$6^{n - 2} = x_{n - 2}^2 + y_{n - 2}^2 + z_{n - 2}^2$$ thì

$$6^n = (6x_{n - 2})^2 + (6y_{n - 2})^2 + (6z_{n - 2})^2.$$

**Nhận xét.** Các ví dụ trên cho thấy rằng, từ một nghiệm nào đó của phương trình, bằng cách nhân thêm một hằng số nào đó, ta sinh ra được một nghiệm mới của phương trình. Cứ làm như vậy ta sẽ tạo ra vô hạn nghiệm.

**Bài toán 7.** Chứng minh rằng với mọi số nguyên $$n \ge 3$$, tồn tại hai số nguyên dương $$a, b$$ thỏa mãn $$n$$ số $$a + b, a + 2b, \dots, a + nb$$ đều là hợp số và đôi một nguyên tố cùng nhau.

**Lời giải.** Chọn $$a = m! + 1$$, $$b = n!$$ thì khi đó với $$m > n \cdot n! + 1$$ thì $$a_k = a + bk = m! + (kn! + 1) > kn! + 1$$ luôn chia hết cho $$kn! + 1 > 1$$ nên $$a_k$$ là hợp số với mọi $$k = 1, 2, \dots, n$$. Dễ thấy mọi ước nguyên tố của $$a_k$$ phải lớn hơn $$n$$.

Ta chứng minh $$a_1, a_2, \dots, a_n$$ đôi một nguyên tố cùng nhau.

Giả sử tồn tại $$i, j$$ ($$1 \le i \le j \le n$$) sao cho $$(a_i, a_j) > 1$$. Gọi $$p$$ là ước nguyên tố chung của $$a_i, a_j$$ thì $$p > n$$ và đồng thời $$p \mid (a_j - a_i) = (j - i)n!$$, vô lí vì $$p > n$$.

Vậy $$a_1, a_2, \dots, a_n$$ đều là hợp số và đôi một nguyên tố cùng nhau.

### 2. Quy nạp

Một trong các công cụ hữu hiệu để chứng minh sự tồn tại là xây dựng bằng quy nạp, từ những trường hợp biến nhỏ lên các trường hợp biến lớn hơn.

**Bài toán 8.** Chứng minh rằng tồn tại số nguyên dương $$n$$ thỏa mãn $$5^n + 1$$ chia hết cho $$7^{2026}$$.

**Lời giải.** Với bài toán này, ta xét các số mũ nhỏ hơn của 7, sau đó xây dựng bằng quy nạp.

Với chú ý nếu $$a + 1$$ chia hết cho $$7^k$$ ($$k \in \mathbb{N}$$) thì $$a^7 + 1$$ chia hết cho $$7^{k + 1}$$.

Thật vậy, ta có

$$a^7 + 1 = (a + 1)(a^6 - a^5 + a^4 - a^3 + a^2 - a + 1).$$

Vì $$a + 1$$ chia hết cho $$7^k$$ nên $$a \equiv -1 \pmod{7}$$. Từ đó

$$a^6 - a^5 + a^4 - a^3 + a^2 - a + 1 \equiv 0 \pmod{7}.$$

Suy ra $$a^7 + 1$$ chia hết cho $$7^{k + 1}$$.

Ta có $$5^3 + 1$$ chia hết cho 7 nên nếu đặt $$a_1 = 5^3$$ thì $$a_1^7 + 1$$ chia hết cho $$7^2$$. Đặt $$a_2 = a_1^7$$ thì $$a_2^7 + 1$$ chia hết cho $$7^3$$.

Một cách tổng quát, xét dãy số $$a_1 = 5^3$$ và $$a_{n + 1} = a_n^7$$ với $$n = 1, 2, \dots$$ thì $$a_{n + 1}$$ chia hết cho $$7^n$$. Nói riêng $$a_{2026} + 1$$ chia hết cho $$7^{2026}$$.

Vì $$a_n = 5^{3 \cdot 7^{n - 1}}$$ nên chọn $$n = 3 \cdot 7^{2025}$$ thì $$5^n + 1$$ chia hết cho $$7^{2026}$$.

**Bài toán 9.** Chứng minh rằng tồn tại vô hạn số tự nhiên $$n$$ sao cho $$2^n + 1$$ chia hết cho $$n$$.

**Lời giải.** Trước hết để ý rằng nếu $$a + 1$$ chia hết cho $$3^k$$ ($$k \in \mathbb{N}$$) thì $$a^3 + 1$$ chia hết cho $$3^{k + 1}$$.

Thật vậy, do $$a + 1$$ chia hết cho $$3^k$$ nên $$a \equiv -1 \pmod{3}$$, suy ra $$a^2 - a + 1 \equiv 0 \pmod{3}$$.

Do đó $$a^3 + 1$$ chia hết cho $$3^{k + 1}$$.

Trở lại bài toán, ta thấy $$2^3 + 1$$ chia hết cho 3 nên $$(2^3)^3 + 1 = 2^{3^2} + 1$$ chia hết cho $$3^2$$.

Bằng quy nạp thì $$2^{3^k} + 1$$ chia hết cho $$3^k$$ với mọi số nguyên dương $$k$$. Chọn $$n = 3^k$$ với $$k$$ nguyên dương tùy ý ta hoàn tất chứng minh.

**Bài toán 10.** Chứng minh rằng tồn tại vô hạn số tự nhiên $$n$$ sao cho $$5^n + 1$$ chia hết cho $$n$$.

**Lời giải.** Xây dựng quy nạp. Cụ thể $$n = 1$$ thỏa mãn.

Nếu $$a_{n - 1}$$ thỏa mãn $$a_{n - 1} \mid 5^{a_{n - 1}} + 1$$ thì xét dãy $$a_n = 5^{a_{n - 1}} + 1$$. Khi đó $$a_n \mid 5^{a_n} + 1$$.

Thật vậy, ta cần chứng minh

$$a_n = 5^{a_{n - 1}} + 1 \mid 5^{5^{a_{n - 1}} + 1} + 1.$$

Chú ý là $$a_{n - 1} \mid 5^{a_{n - 1}} + 1$$ và $$\frac{5^{a_{n - 1}} + 1}{a_{n - 1}} = \ell_{n - 1}$$ là số lẻ nên $$5^{a_{n - 1}} \equiv -1 \pmod{5^{a_{n - 1}} + 1}$$, kéo theo

$$5^{5^{a_{n - 1}} + 1} + 1 = 5^{\ell_{n - 1} a_{n - 1}} + 1 \equiv (-1)^{\ell_{n - 1}} + 1 \equiv 0 \pmod{5^{a_{n - 1}} + 1}.$$

### 3. Phản chứng

Trong nhiều bài toán về chứng minh sự tồn tại thì phương pháp phản chứng cũng tỏ ra hữu ích. Nhờ phản chứng, ta có thêm giả thiết để giải quyết bài toán.

**Bài toán 11.** Cho các số nguyên dương $$a < b$$ thỏa mãn $$ab$$ là số chính phương. Chứng minh rằng tồn tại số nguyên dương $$x$$ thỏa mãn $$a \le x^2 \le b$$.

**Lời giải.** Ta cần chứng minh tồn tại số nguyên dương $$x$$ thỏa mãn $$\sqrt{a} \le x \le \sqrt{b}$$.

Gọi $$d = (a, b)$$ thì $$a = dm^2$$, $$b = dn^2$$ với $$m, n \in \mathbb{N}^*$$ và $$m < n$$. Thế thì cần chứng minh tồn tại số nguyên $$x$$ mà $$m\sqrt{d} \le x \le n\sqrt{d}$$.

Giả sử phản chứng là không tồn tại số nguyên $$x$$ thì gọi $$y$$ là số nguyên lớn nhất nhỏ hơn $$m\sqrt{d}$$. Thế thì $$y < m\sqrt{d} < n\sqrt{d} < y + 1$$.

Suy ra

$$1 = (y + 1) - y > n\sqrt{d} - m\sqrt{d} = (n - m)\sqrt{d} \ge 1$$

mâu thuẫn.

**Bài toán 12.** Xét dãy vô hạn các số nguyên dương $$a_1 < a_2 < \dots < a_n < \dots$$ thỏa mãn điều kiện $$a_{i + 1} - a_i \ge 8$$ với mọi $$i = 1, 2, \dots$$ Với mỗi số tự nhiên $$n$$, đặt $$s_n = a_1 + a_2 + \dots + a_n$$. Chứng minh rằng với mọi số tự nhiên $$n$$ trong khoảng $$[s_n, s_{n + 1})$$ tồn tại ít nhất hai số chính phương.

**Lời giải.** Gọi $$m^2$$ là số chính phương lớn nhất thỏa mãn $$m^2 < s_n$$ thì $$s_n \le (m + 1)^2$$.

Ta chứng minh $$(m + 2)^2 < s_{n + 1}$$.

Giả sử phản chứng $$(m + 2)^2 \ge s_{n + 1}$$. Thế thì vì $$m^2 < s_n < s_{n + 1} \le (m + 2)^2$$ nên

$$a_{n + 1} = s_{n + 1} - s_n < (m + 2)^2 - m^2 = 4m + 4.$$

Vì $$a_{i + 1} - a_i \ge 8$$ với mọi $$i = 1, 2, \dots$$ nên

$$a_n \le a_{n + 1} - 8 < 4m - 4, \quad a_{n - 1} < 4m - 12, \dots, \quad a_1 < 4m - 4(2n - 1).$$

Do đó

$$s_n = a_1 + a_2 + \dots + a_n < 4nm - 4(1 + 3 + \dots + 2n - 1) = 4nm - 4n^2.$$

Mà $$m^2 < s_n$$ nên $$m^2 < 4nm - 4n^2$$ hay $$(m - 2n)^2 < 0$$, vô lí.

Vậy giả sử phản chứng là sai, nghĩa là ta phải có $$(m + 2)^2 < s_{n + 1}$$ từ đó suy ra $$s_n \le (m + 1)^2 < (m + 2)^2 < s_{n + 1}$$ tức trong khoảng $$[s_n, s_{n + 1})$$ phải có ít nhất hai số chính phương là $$(m + 1)^2$$ và $$(m + 2)^2$$.

**Bài toán 13.** Chứng minh rằng tồn tại 2026 số nguyên dương liên tiếp mà trong 2026 số đó có đúng hai số nguyên tố.

**Lời giải.** Giả sử phản chứng không tồn tại 2026 số nguyên dương liên tiếp thỏa mãn đề bài. Điều này có nghĩa là mọi tập hợp gồm 2026 số nguyên dương liên tiếp thì số lượng số nguyên tố trong tập đó luôn khác 2.

Với mỗi $$n$$, gọi $$p(n)$$ là số số nguyên tố trong tập $$\{n; n + 1; \dots; n + 2025\}$$.

Ta thấy $$p(1)$$ chính là số số nguyên tố trong tập $$\{1; 2; \dots; 2026\}$$ và $$p(1) \ge 3$$ (hiển nhiên).

Ngoài ra chú ý là $$\lvert p(n + 1) - p(n) \rvert \le 1$$ tức là hoặc $$p(n + 1) = p(n)$$ hoặc $$p(n + 1) = p(n) - 1$$ hoặc $$p(n + 1) = p(n) + 1$$.

Vì $$p(1) \ge 3$$ nên $$p(2) \ge 2$$ và theo phản chứng $$p(2) \ne 2$$ nên $$p(2) > 2$$. Tuy nhiên điều này cũng cho ta $$p(2) \ge 3$$.

Lập luận tương tự thì $$p(n) \ge 3$$ với mọi số nguyên dương $$n$$.

Nhưng điều này là vô lí nếu ta xét tập $$\{2027! + 2; 2027! + 3; \dots; 2027! + 2027\}$$ gồm 2026 số nguyên dương liên tiếp đều là hợp số thì $$p(2027! + 2) = 0$$. Mâu thuẫn này hoàn tất chứng minh.

### Bài tập tự luyện

**Bài 1.** Chứng minh rằng tồn tại vô hạn số nguyên dương $$x, y, z$$ thỏa mãn $$x^3 + y^5 = z^4$$.

**Bài 2.** Chứng minh rằng tồn tại vô hạn số tự nhiên $$n$$ sao cho $$n!$$ chia hết cho $$n^2 + 1$$.

**Bài 3.** Chứng minh rằng tồn tại vô hạn số tự nhiên $$n$$ sao cho $$n!$$ chia hết cho $$3n^2 + 1$$.

**Bài 4.** Cho trước hai số nguyên dương $$a, b$$ nguyên tố cùng nhau. Chứng minh dãy vô hạn $$a + b, a + 2b, a + 3b, \dots$$ chứa 2026 số hạng liên tiếp đều là hợp số.

**Bài 5.** Chứng minh rằng tồn tại vô hạn số tự nhiên $$n$$ sao cho $$3^n + 1$$ chia hết cho $$n$$.

**Bài 6.** Chứng minh rằng tồn tại vô hạn số tự nhiên $$n$$ sao cho $$3^n + 1$$ chia hết cho $$n + 1$$.

**Bài 7.** Với $$n \ge 1$$, chứng minh trong dãy $$n, n + 1, \dots, 2n$$ có ít nhất một số chính phương.

**Bài 8.** Chứng minh rằng tồn tại 2026 số nguyên dương liên tiếp mà trong 2026 số đó có đúng 9 số nguyên tố.
