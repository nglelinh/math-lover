---
layout: ttt_article
title: "Về một tính chất của số chính phương"
issue: "209-210"
section: "Dành cho các nhà toán học nhỏ"
author: "Nguyễn Tiến Lâm (Trường THPT chuyên KHTN, ĐHQG Hà Nội)"
pages: "29-31"
order: 290
---

Đề thi vào 10 chuyên Toán của Hà Nội năm 2020 có bài toán số học khá hay, nguồn gốc là một đề thi Vùng vịnh (Baltic) năm 2018. Trong bài viết này xin trình bày một tính chất liên quan về số chính phương, từ đó dẫn ra một số bài toán tương tự như bài toán thi chuyên Toán của Hà Nội năm vừa rồi.

### Tính chất số học của số chính phương

Với $$a \in \mathbb{N}$$ thì

- Khi chia $$a^2$$ cho $$3$$ thì được một trong hai số dư là $$0$$ hoặc $$1$$.
- Khi chia $$a^2$$ cho $$4$$ thì được một trong hai số dư là $$0$$ hoặc $$1$$.
- Khi chia $$a^2$$ cho $$5$$ thì được một trong ba số dư là $$0; 1$$ hoặc $$4$$.
- Khi chia $$a^2$$ cho $$8$$ thì được một trong ba số dư là $$0; 1$$ hoặc $$4$$.
- Khi chia $$a^2$$ cho $$7$$ thì được một trong bốn số dư là $$0; 1; 2$$ hoặc $$4$$.

*Chứng minh.* Ta chứng minh một trường hợp, các trường hợp còn lại được chứng minh tương tự.

Ta xét ba trường hợp:

- Nếu $$a \equiv 0 \pmod{3}$$ thì $$a^2 \equiv 0 \pmod{3}$$.
- Nếu $$a \equiv 1 \pmod{3}$$ thì $$a^2 \equiv 1 \pmod{3}$$.
- Nếu $$a \equiv 2 \pmod{3}$$ thì $$a^2 \equiv 4 \pmod{3}$$ tức là $$a^2 \equiv 1 \pmod{3}$$.

Tóm lại, khi chia $$a^2$$ cho $$3$$ thì được một trong hai số dư là $$0$$ hoặc $$1$$.

Lưu ý tính chất trên chỉ là điều kiện cần chứ không phải điều kiện đủ để kiểm tra một số có phải là số chính phương hay không, nghĩa là nếu một số chia $$3$$ dư $$0$$ hoặc $$1$$ thì chưa chắc khẳng định được số đó có phải là số chính phương hay không.

### Một số bài toán áp dụng

**Bài toán 1.** Chứng minh rằng với mọi số tự nhiên $$n$$ thì $$[\sqrt{5n + 1}] = [\sqrt{5n + 2}] = [\sqrt{5n + 3}]$$, trong đó $$[x]$$ là kí hiệu cho số nguyên lớn nhất không vượt quá $$x$$, còn được gọi là phần nguyên của $$x$$.

**Lời giải.** Ta đặt $$a = [\sqrt{5n + 1}]$$ thì $$a$$ là số nguyên và theo định nghĩa về phần nguyên ta phải có $$a \le [\sqrt{5n + 1}] < a + 1$$ hay tương đương với $$a^2 \le 5n + 1 < (a + 1)^2$$.

Từ bất đẳng thức trên, ta suy ra $$a^2 < 5n + 2 \le (a + 1)^2$$.

Tuy nhiên $$5n + 2 \equiv 2 \pmod{5}$$ nên $$5n + 2$$ không là số chính phương, nói cách khác dấu bằng ở bất đẳng thức $$5n + 2 \le (a + 1)^2$$ không xảy ra và kéo theo $$a^2 < 5n + 2 < (a + 1)^2$$.

Từ đó ta lại có $$a^2 < 5n + 3 \le (a + 1)^2$$.

Hoàn toàn tương tự, vì $$5n + 3$$ cũng không phải là số chính phương nên $$a^2 < 5n + 3 < (a + 1)^2$$.

Tóm lại ta chứng minh được

$$
a^2 < 5n + 2 < 5n + 3 < (a + 1)^2 \quad \text{hay} \quad a < \sqrt{5n + 2} < \sqrt{5n + 3} < a + 1.
$$

Suy ra $$[\sqrt{5n + 2}] = [\sqrt{5n + 3}] = a$$. Phép chứng minh hoàn tất.

**Bài toán 2.** Xét các số nguyên dương $$m, n$$ thỏa mãn $$\sqrt{11} - \frac{m}{n} > 0$$. Chứng minh rằng

$$
\sqrt{11} - \frac{m}{n} \ge \frac{3(\sqrt{11} - 3)}{mn}.
$$

*(Đề thi vào 10 chuyên Toán Hà Nội năm 2020)*

**Lời giải.** Bất đẳng thức cần chứng minh tương đương với

$$
11n^2 \ge \left(m + \frac{3(\sqrt{11} - 3)}{m}\right)^2 = m^2 + 6(\sqrt{11} - 3) + \frac{9(\sqrt{11} - 3)^2}{m^2}.
$$

Có thể kiểm tra trực tiếp với $$m \in \{1; 2\}$$ thì vế phải nhỏ hơn $$11$$ và do đó nhỏ hơn $$11n^2$$.

Ta xét với $$m \ge 3$$ ta có

$$
m^2 + 6(\sqrt{11} - 3) + \frac{9(\sqrt{11} - 3)^2}{m^2} \le m^2 + 6(\sqrt{11} - 3) + (\sqrt{11} - 3)^2 = m^2 + 2.
$$

Ta sẽ chứng minh $$11n^2 \ge m^2 + 2$$.

Thật vậy, từ giả thiết suy ra $$11n^2 > m^2$$, kéo theo $$11n^2 \ge m^2 + 1$$.

Tuy nhiên nếu $$11n^2 = m^2 + 1$$ thì $$m^2$$ chia $$11$$ dư $$10$$ điều này không xảy ra do số chính phương chia $$11$$ không thể dư $$10$$.

Do đó $$11n^2 > m^2 + 1$$ và dẫn tới $$11n^2 \ge m^2 + 2$$. Phép chứng minh hoàn tất.

**Nhận xét.** Một câu hỏi đặt ra là hằng số $$\alpha$$ tốt nhất để bất đẳng thức $$\sqrt{11} - \frac{m}{n} \ge \frac{\alpha}{mn}$$ đúng là bao nhiêu?

*Chứng minh.* Tương tự như trên, bất đẳng thức cần chứng minh tương đương với

$$
11n^2 \ge m^2 + \frac{\alpha^2}{m^2} + 2\alpha.
$$

Lưu ý là cặp $$(m, n) = (3; 1)$$ thỏa mãn điều kiện $$\sqrt{11} - \frac{m}{n} > 0$$ nên trong bất đẳng thức trên chọn $$m = 3, n = 1$$ thì ta có

$$
11 \ge 9 + 2\alpha + \frac{\alpha^2}{9} = \left(3 + \frac{\alpha}{3}\right)^2.
$$

Từ đó $$\alpha \le 3(\sqrt{11} - 3)$$.

Chứng minh trên khẳng định $$\alpha = 3(\sqrt{11} - 3)$$ là hằng số tốt nhất theo nghĩa không thể thay bằng số lớn hơn.

**Bài toán 3.** Cho các số nguyên dương $$a, b$$ thỏa mãn $$a\sqrt{3} > b\sqrt{7}$$. Chứng minh rằng

$$
a\sqrt{3} - b\sqrt{7} > \frac{1}{a + b}.
$$

**Lời giải.** Từ giả thiết suy ra $$3a^2 - 7b^2 \ge 1$$. Xét các khả năng sau:

- Nếu $$3a^2 - 7b^2 = 1$$ hay $$3a^2 = 7b^2 + 1$$, dẫn tới $$7b^2 \equiv 2 \pmod{3}$$, suy ra $$b^2 \equiv 2 \pmod{3}$$, vô lí.
- Nếu $$3a^2 - 7b^2 = 2$$ hay $$3a^2 = 7b^2 + 2$$, dẫn tới $$3a^2 \equiv 2 \pmod{7}$$, suy ra $$a^2 \equiv 3 \pmod{7}$$, vô lí.

Từ hai điều trên ta suy ra $$3a^2 - 7b^2 \ge 3$$. Do đó

$$
a\sqrt{3} - b\sqrt{7} = \frac{3a^2 - 7b^2}{a\sqrt{3} + b\sqrt{7}} \ge \frac{3}{a\sqrt{3} + b\sqrt{7}} > \frac{3}{a\sqrt{9} + b\sqrt{9}} = \frac{1}{a + b}.
$$

**Bài toán 4.** Chứng minh rằng với mọi số nguyên dương $$n$$, ta luôn có bất đẳng thức

$$
\{n\sqrt{3}\} > \frac{1}{n\sqrt{3}},
$$

trong đó $$\{x\} = x - [x]$$ là phần lẻ của số thực $$x$$.

**Lời giải.** Đặt $$m = [n\sqrt{3}]$$ thì $$m \in \mathbb{N}$$ và $$m \le n\sqrt{3}$$.

Tuy nhiên đẳng thức không thể xảy ra do $$n\sqrt{3}$$ là số vô tỉ và do đó ta phải có $$3n^2 - m^2 \ge 1$$.

Nếu $$3n^2 - m^2 = 1$$ hay $$m^2 + 1 = 3n^2 \equiv 0 \pmod{3}$$, dẫn tới $$m^2 \equiv 2 \pmod{3}$$, vô lí.

Do đó $$3n^2 - m^2 \ge 2$$. Sử dụng kết quả trên ta có

$$
\{n\sqrt{3}\} = n\sqrt{3} - m = \frac{3n^2 - m^2}{n\sqrt{3} + m} \ge \frac{2}{n\sqrt{3} + n\sqrt{3}} = \frac{1}{n\sqrt{3}}.
$$

**Nhận xét.** Thực ra, ta còn có thể chứng minh hằng số $$c$$ lớn nhất là $$1$$ sao cho bất đẳng thức $$\{n\sqrt{3}\} > \frac{c}{n\sqrt{3}}$$ đúng với mọi số nguyên dương $$n$$.

Thật vậy ta sẽ chỉ ra nếu $$c > 1$$ thì luôn tồn tại số nguyên dương $$n$$ sao cho $$\{n\sqrt{3}\} \le \frac{c}{n\sqrt{3}}$$.

Giả sử ngược lại $$\{n\sqrt{3}\} > \frac{c}{n\sqrt{3}}$$ với mọi số nguyên dương $$n$$. Ta viết lại

$$
n\sqrt{3} - m > \frac{c}{n\sqrt{3}} \Rightarrow m^2 < 3n^2 - 2c + \frac{c^2}{3n^2}. \quad (*)
$$

Ta sẽ chỉ ra tồn tại vô hạn cặp số nguyên dương $$(m, n)$$ là nghiệm của phương trình $$3n^2 - m^2 = 2$$ (lưu ý rằng nếu $$m, n$$ thỏa mãn phương trình $$3n^2 - m^2 = 2$$ thì $$m = [n\sqrt{3}]$$).

Rõ ràng bộ $$(m_0, n_0) = (1; 1)$$ thỏa mãn phương trình $$3n^2 - m^2 = 2$$.

Nếu bộ $$(m_i, n_i)$$ thỏa mãn phương trình thì $$(m_{i+1}, n_{i+1}) = (2m_i + 3n_i, m_i + 2n_i)$$ cũng thỏa mãn phương trình vì

$$
3n_{i+1}^2 - m_{i+1}^2 = 3(m_i + 2n_i)^2 - (2m_i + 3n_i)^2 = 3n_i^2 - m_i^2 = 2.
$$

Từ chứng minh trên ta thấy rằng luôn tồn tại cặp số nguyên dương $$(m_k, n_k)$$ thỏa mãn đồng thời các điều kiện $$3n_k^2 - m_k^2 = 2$$ đồng thời $$3n_k^2 > \frac{c^2}{2c - 2}$$.

Khi đó

$$
\frac{c^2}{3n_k^2} - 2c < -2 \Rightarrow 3n_k^2 + \frac{c^2}{3n_k^2} - 2c < 3n_k^2 - 2 = m_k^2.
$$

Do đó, nếu ta chọn $$n = n_k$$ thì bất đẳng thức $$(*)$$ sẽ sai.

### Một số bài toán luyện tập

**Bài 1.** Chứng minh rằng với mọi $$n$$ là số tự nhiên thì

$$
[\sqrt[3]{9n + 1}] = [\sqrt[3]{9n + 2}] = \dots = [\sqrt[3]{9n + 7}].
$$

**Bài 2.** Cho các số nguyên dương $$m, n$$ thỏa mãn $$\sqrt{7} - \frac{m}{n} > 0$$. Chứng minh rằng

$$
\sqrt{7} - \frac{m}{n} \ge \frac{2(\sqrt{7} - 2)}{mn}.
$$

**Bài 3.** a) *(Israel 2010)* Cho các số nguyên dương $$m, n$$ thỏa mãn $$\sqrt{23} - \frac{m}{n} > 0$$. Chứng minh rằng

$$
\sqrt{23} - \frac{m}{n} \ge \frac{3}{mn}.
$$

b) Xét các số nguyên dương $$m, n$$ thỏa mãn $$\sqrt{23} - \frac{m}{n} > 0$$. Chứng minh rằng hằng số $$\beta$$ tốt nhất để bất đẳng thức $$\sqrt{23} - \frac{m}{n} \ge \frac{\beta}{mn}$$ luôn đúng là $$4(\sqrt{23} - 4)$$.

**Bài 4.** Chứng minh rằng với mọi số nguyên dương $$n$$ thì $$\{n\sqrt{7}\} > \frac{3\sqrt{7}}{14n}$$.

**Bài 5.** Cho $$p$$ là số nguyên tố có dạng $$8k + 7$$. Chứng minh rằng nếu $$a, b$$ là các số nguyên dương thỏa mãn $$\sqrt{p} - \frac{a}{b} > 0$$ thì $$\sqrt{p} - \frac{a}{b} > \frac{1}{ab}$$.
