---
layout: ttt_article
title: "Hướng dẫn giải Đề thi JBMO 2018"
issue: "207"
order: 80
pages: "8"
section: "Nhìn ra thế giới"
author: "Võ Quốc Bá Cẩn (Trường Archimedes Academy, Q. Cầu Giấy, Hà Nội)"
---

*(Đề đăng trên TTT2 số 206)*

**Bài 1.** Nếu trong hai số $$m, n$$ có một số bằng 0 thì hiển nhiên số còn lại cũng bằng 0.

Xét trường hợp $$m \ne 0, n \ne 0$$. Rõ ràng $$m \ne n$$.

Đặt $$d = (m, n)$$ khi đó tồn tại các số nguyên $$x \ne 0, y \ne 0, x \ne y, (x, y) = 1$$ sao cho $$m = dx$$ và $$n = dy$$.

Phương trình đã cho có thể được viết lại thành

$$d^3(x^5 - y^5) = 16xy. \quad (1)$$

Từ (1) suy ra $$16xy$$ chia hết cho $$x^5 - y^5$$.

Mặt khác, do $$(x, y) = 1$$ nên $$(xy, x^5 - y^5) = 1$$.

Do đó $$16$$ chia hết cho $$x^5 - y^5$$.

- Nếu $$x, y$$ là hai số cùng dấu thì ta có

$$\begin{aligned}
\lvert x^5 - y^5 \rvert &= \lvert (x - y)(x^4 + x^3y + x^2y^2 + xy^3 + y^4) \rvert \\
&\ge \lvert x^4 + x^3y + x^2y^2 + xy^3 + y^4 \rvert \\
&= \lvert x \rvert^4 + \lvert x \rvert^3 \lvert y \rvert + \lvert x \rvert^2 \lvert y \rvert^2 + \lvert x \rvert \lvert y \rvert^3 + \lvert y \rvert^4 \\
&> \lvert x \rvert^4 + \lvert y \rvert^4 \ge 2^4 + 1^4 > 16.
\end{aligned}$$

Suy ra $$x^5 - y^5$$ không thể là ước của 16, mâu thuẫn.

- Nếu $$x, y$$ là hai số trái dấu thì ta có $$16xy < 0$$.

Kết hợp với (1), ta được $$x < y$$.

Suy ra $$x < 0 < y$$.

Nếu một trong hai số $$x, y$$ có giá trị tuyệt đối lớn hơn hoặc bằng 2 thì ta có

$$y^5 - x^5 = y^5 + (-x)^5 = \lvert y \rvert^5 + \lvert x \rvert^5 \ge 2^5 + 1^5 > 16.$$

Suy ra $$y^5 - x^5$$ không thể là ước của 16, mâu thuẫn.

Do đó cả hai số đều có giá trị tuyệt đối nhỏ hơn 2.

Mà $$x < 0 < y$$ nên $$x = -1, y = 1$$.

Thay vào (1), ta được $$d^3(-2) = -16 \Leftrightarrow d = 2$$.

Suy ra $$m = -2, n = 2$$.

Thử lại, ta thấy thỏa mãn.

Vậy có hai cặp số $$(m, n)$$ thỏa mãn yêu cầu là $$(0; 0)$$ và $$(-2; 2)$$.

**Bài 2.** Giả sử mỗi số trong các số đã cho có dạng $$\overline{a_i b_i c_i}$$ với $$a_i, b_i, c_i$$ là các chữ số khác 0 và $$a_i + b_i + c_i = 9$$ với mọi $$1 \le i \le n$$.

Đồng thời $$a_i \ne a_j$$, $$b_i \ne b_j$$, $$c_i \ne c_j$$ với mỗi $$i \ne j$$.

Ta có

$$(a_1 + b_1 + c_1) + (a_2 + b_2 + c_2) + \dots + (a_n + b_n + c_n) = 9n$$

hay

$$(a_1 + a_2 + \dots + a_n) + (b_1 + b_2 + \dots + b_n) + (c_1 + c_2 + \dots + c_n) = 9n. \quad (1)$$

Do các số $$a_1, a_2, \dots, a_n$$ đôi một khác nhau nên

$$a_1 + a_2 + \dots + a_n \ge 1 + 2 + \dots + n = \frac{n(n + 1)}{2}.$$

Tương tự, ta cũng có

$$b_1 + b_2 + \dots + b_n \ge \frac{n(n + 1)}{2}, \qquad c_1 + c_2 + \dots + c_n \ge \frac{n(n + 1)}{2}.$$

Sử dụng các đánh giá trên vào (1), ta suy ra

$$3 \cdot \frac{n(n + 1)}{2} \le 9n \Rightarrow n \le 5.$$

Mặt khác, ta có thể tìm được năm số thỏa mãn yêu cầu đề bài là $$144, 252, 315, 423, 531$$.

Vậy giá trị lớn nhất của $$n$$ là 5.

**Bài 3.** a) Nếu $$x_1 = x_2$$ thì từ giả thiết, ta có $$x_2 = x_3$$. Từ đó $$x_3 = x_4$$.

Cứ như vậy, ta chứng minh được $$x_1 = x_2 = \dots = x_n$$, mâu thuẫn. Do đó $$x_1 \ne x_2$$.

Chứng minh tương tự, ta có $$x_i \ne x_{i+1}$$ với mọi $$1 \le i \le 2018$$.

Từ giả thiết, ta có

$$x_1 - x_2 = \frac{k(x_2 - x_3)}{x_2 x_3},\; x_2 - x_3 = \frac{k(x_3 - x_4)}{x_3 x_4},\; \ldots,$$

$$x_{n-1} - x_n = \frac{k(x_n - x_1)}{x_n x_1},\; x_n - x_1 = \frac{k(x_1 - x_2)}{x_1 x_2}.$$

Nhân các phương trình trên lại với chú ý $$(x_1 - x_2)(x_2 - x_3)\ldots(x_n - x_1) \ne 0$$ ta được

$$1 = \frac{k^n}{(x_1 x_2 \cdots x_n)^2} \Rightarrow \left[\begin{array}{l} x_1 x_2 \cdots x_n = \sqrt{k^n} \\ x_1 x_2 \cdots x_n = -\sqrt{k^n}. \end{array}\right.$$

Nếu một trong hai giá trị được thỏa mãn thì bằng cách đổi dấu tất cả các số $$x_1, x_2, \ldots, x_n$$, ta thấy giá trị còn lại cũng thỏa mãn.

b) Từ kết quả trên, với chú ý $$x_1, x_2, \ldots, x_n$$ là các số hữu tỉ.

Ta thấy $$\sqrt{k^n}$$ phải là số hữu tỉ.

Mà $$n$$ lẻ nên $$k$$ phải là số chính phương.

Lại có $$k > 1$$ nên $$k \ge 4$$.

Với $$k = 4$$, ta có thể chọn $$n = 2019$$ và các số $$x_1, x_2, \ldots, x_{2019}$$ như sau:

$$x_{3i} = 4,\; x_{3i-1} = 1,\; x_{3i-2} = -2$$ với $$1 \le i \le 673$$.

Rõ ràng các số được chọn như vậy thỏa mãn yêu cầu đề bài.

Vậy giá trị nhỏ nhất của $$k$$ là $$4$$.

**Bài 4.**

<figure class="ttt-figure">
  <img src="/public/ttt/207/figures/cont-11-fig1.svg" alt="Hình vẽ Bài 4: Tam giác ABC với ba đường tròn ngoại tiếp (O), (O1), (O2) và giao điểm A1">
  <figcaption>Hình vẽ Bài 4: Ba đường tròn ngoại tiếp \((O)\), \((O_1)\), \((O_2)\) của các tam giác \(ABC\), \(ABB'\), \(ACC'\).</figcaption>
</figure>

Gọi $$O$$ là tâm đường tròn ngoại tiếp tam giác $$ABC$$, $$O_1$$ là tâm đường tròn ngoại tiếp tam giác $$ABB'$$ và $$O_2$$ là tâm đường tròn ngoại tiếp tam giác $$ACC'$$.

Do $$AB$$ là trung trực của $$CC'$$ nên $$O_2$$ thuộc đường thẳng $$AB$$.

Ta thấy $$O$$ và $$O_2$$ cùng thuộc trung trực của đoạn $$AC$$ nên $$OO_2 \perp AC$$.

Chứng minh tương tự, ta cũng có $$O_1$$ thuộc $$AC$$ và $$OO_1 \perp AB$$.

Do đó $$O$$ là trực tâm của tam giác $$AO_1 O_2$$.

Suy ra $$AO \perp O_1 O_2$$. (1)

Mặt khác, do $$AA_1$$ là dây chung của hai đường tròn $$(O_1)$$ và $$(O_2)$$ nên $$AA_1 \perp O_1 O_2$$. (2)

Từ (1) và (2) suy ra ba điểm $$A, O, A_1$$ thẳng hàng hay $$AA_1$$ đi qua $$O$$.

Chứng minh tương tự, ta cũng có $$BB_1$$, $$CC_1$$ cũng đi qua $$O$$.

Vậy ba đường thẳng $$AA_1$$, $$BB_1$$, $$CC_1$$ đồng quy tại tâm đường tròn ngoại tiếp tam giác $$ABC$$.
