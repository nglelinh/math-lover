---
layout: ttt_article
title: "Lời giải Đề thi chọn đội tuyển dự thi Olympic Toán Quốc tế của Hồng Kông năm 2010 (Vòng 1)"
slug: "16-loi-giai-de-thi-chon-doi-tuyen-olympic-toan-quoc-te-hong-kong-2010-vong-1"
section: "Nhìn ra thế giới"
author: "Mai Vũ (Sưu tầm, dịch và giới thiệu)"
issue: "159-160"
month: "05+06"
year: 2016
magazine_pages: "16"
lang: vi
permalink: /ttt/159-160/16-loi-giai-de-thi-chon-doi-tuyen-olympic-toan-quoc-te-hong-kong-2010-vong-1/
---

**1.** Chú ý rằng $$f(n) = n^3 - (n - 1)^3$$. Điều này dẫn đến

$$f(1) + f(2) + \dots + f(2010) = (1^3 - 0^3) + (2^3 - 1^3) + \dots + (2010^3 - 2009^3) = 2010^3 = 201^3 \cdot 1000.$$

Vì $$201^3$$ có chữ số hàng đơn vị là $$1$$. Vậy bốn chữ số tận cùng là $$1000$$.

**2.** Theo giả thiết $$n = 2010k$$ và có chữ số tận cùng là $$0$$ nên tất cả các chữ số của $$201k$$ đều là lẻ. Ta phải có $$k \ge 150$$, nếu $$k < 100$$ thì khi đó chữ số hàng trăm của $$201k$$ là chẵn; nếu $$100 \le k < 150$$ thì chữ số hàng chục nghìn của $$201k$$ là $$2$$, đó là số chẵn. Hơn nữa $$k$$ cần phải là số lẻ vì chữ số hàng đơn vị của $$201k$$ phải là lẻ. Do đó ta thử $$201 \cdot 151 = 30351$$, $$201 \cdot 153 = 30753$$ và $$201 \cdot 155 = 31155$$.

Vậy $$n = 311550$$.

**3.** Ta xét các trường hợp sau:

- Nếu $$n$$ có dạng $$2^a$$, khi đó ta có $$n > 2 \cdot 1200 = 2400$$, và số nhỏ nhất $$n$$ của dạng này là $$2^{12} = 4096$$.
- Nếu $$n$$ có dạng $$3^b$$, khi đó ta có $$n > 3 \cdot 1200 = 3600$$, và số nhỏ nhất $$n$$ của dạng này là $$3^8 = 6561$$.
- Nếu $$n$$ có dạng $$2^a 3^b$$, khi đó ta có $$n > 3 \cdot 1200 = 3600$$, sau một số phép thử ta tìm được số nhỏ nhất $$n$$ của dạng này là $$2^4 \cdot 3^5 = 3888$$.
- Nếu $$n$$ chia hết cho một số nguyên tố lớn hơn hoặc bằng $$5$$, khi đó ta có $$n > 5 \cdot 1200 = 6000$$.

Kết hợp với các trường hợp chứng minh ở trên, đáp án là $$n = 3888$$.

**4.** *Do sơ suất, đề bài thiếu quả bóng màu xanh lam.*

- Từ điều kiện "lấy ra $$100$$ quả bóng bất kì trong $$111$$ quả bóng thì đảm bảo có đủ $$4$$ màu" $$(*)$$ suy ra mỗi màu có ít nhất $$12$$ quả bóng. Thực vậy, nếu một màu (chẳng hạn màu đỏ) có $$n$$ quả, với $$n \ge 11$$ thì còn $$111 - n \ge 100$$ quả với $$3$$ màu trắng, xanh lá cây, xanh lam, ta chọn $$100$$ quả đó sẽ chỉ có $$3$$ màu (điều này trái với giả thiết).
- Số bóng cần tìm là $$N > 87$$. Chẳng hạn nếu có $$12$$ quả màu đỏ, $$12$$ quả màu trắng, $$12$$ quả màu xanh lam và $$75$$ quả màu xanh lá cây thì thỏa mãn điều kiện $$(*)$$ vì khi lấy $$100$$ quả thì còn lại $$11$$ quả. Trong $$11$$ quả đó xét $$1$$ màu (chẳng hạn màu đỏ) có $$n$$ quả thì $$n \le 11$$, suy ra có $$12 - n \ge 1$$ quả đã được lấy. Bây giờ lấy ra $$87 = 75 + 12$$ quả màu xanh lá cây và màu đỏ thì trong số $$87$$ quả đó không đủ $$3$$ màu.
- Ta chỉ ra rằng số bóng cần chọn ít nhất là $$N = 88$$. Thật vậy, khi lấy ra $$88$$ quả bóng thì còn lại $$23$$ quả. Nếu thiếu $$2$$ màu thì từ điều kiện $$(*)$$ phải còn lại ít nhất $$2 \cdot 12 = 24$$ quả bóng, trái với điều kiện còn $$23$$ quả bóng. Vậy đáp án là $$N = 88$$.

**5.** Ta có $$a - b \ge 1$$ và $$c - d \ge 1$$. Do vậy $$2010 = a^2 - b^2 + c^2 - d^2 = (a + b)(a - b) + (c + d)(c - d) \ge (a + b) + (c + d) = 2010$$, đẳng thức xảy ra khi ta có $$a - b = c - d = 1$$. Điều này dẫn đến $$(b + 1) + b + (d + 1) + d = 2010$$, hoặc $$b + d = 1004$$, trong đó $$b$$ và $$d$$ là các số nguyên dương với $$b \ge d + 2$$. Do vậy ta có $$501$$ cặp $$(b; d)$$ là $$(1003; 1), \, (1002; 2), \, \dots, \, (503; 501)$$, và có $$501$$ bộ số $$(a; b; c; d)$$ là $$(1004; 1003; 2; 1), \, (1003; 1002; 3; 2), \, \dots, \, (504; 503; 502; 501)$$.

**6.** Chú ý rằng $$(x - 1)^2 + 1 \le P(x) \le 2(x - 1)^2 + 1$$ đúng với bất kì số thực $$x$$. Do vậy ta cần phải có $$P(x) = a(x - 1)^2 + 1$$, $$1 \le a \le 2$$. Từ $$P(11) = 181$$, ta có $$181 = a(11 - 1)^2 + 1$$ tức là $$a = \frac{9}{5}$$. Dẫn đến $$P(21) = \frac{9}{5}(21 - 1)^2$$.

**7.** Giả sử $$n = a_1 + a_2 + \dots + a_k \quad (*)$$ với $$a_i$$ là các số nguyên ($$i = 1, 2, \dots, k$$) thỏa mãn $$135 \le a_i \le 144$$.

Lúc đó $$135k \le n \le 144k \Leftrightarrow \frac{n}{144} \le k \le \frac{n}{135}$$.

Tồn tại số nguyên $$k \ge 1$$ khi

$$\frac{n}{135} \ge 1 + \frac{n}{144} \Leftrightarrow \frac{n}{135} - \frac{n}{144} \ge 1 \Leftrightarrow 9n \ge 135 \cdot 144 \Leftrightarrow n \ge 135 \cdot 16 = 2160.$$

Từ đó ta chỉ xét $$k \le 15$$.

- Với $$k = 15$$ thì $$n \ge 135 \cdot 15 = 2025$$.
- Với $$k = 14$$ thì $$n \le 144 \cdot 14 = 2016$$.

Như vậy với $$2017 \le n \le 2024$$ thì $$n$$ không biểu diễn được trong dạng $$(*)$$.

Đáp án là $$n = 2024$$.

*(Kì sau đăng tiếp)*
