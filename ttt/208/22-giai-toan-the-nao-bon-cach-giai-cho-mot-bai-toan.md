---
layout: ttt_article
title: "Bốn cách giải cho một bài toán"
issue: "208"
section: "Giải toán thế nào?"
author: "Nguyễn Tiến Lâm"
pages: "22-24"
order: 220
---

*NGUYỄN TIẾN LÂM*  
*Trường THPT chuyên KHTN - ĐHQG Hà Nội*

*Trong quá trình giảng dạy, nếu có thể tôi thường yêu cầu học trò tiếp cận một bài toán theo nhiều cách khác nhau. Thông qua các cách tiếp cận đó, học sinh sẽ có thêm nhiều cái nhìn tổng quan và đa dạng hơn, không chỉ dừng lại ở việc giải một bài toán nhỏ. Dưới đây tôi xin chia sẻ với bạn đọc về các cách giải cho một bài toán. Trước hết ta phát biểu và chứng minh hai bổ đề quan trọng về số chính phương.*

**Bổ đề 1.** Nếu $$a, b$$ là các số nguyên dương thỏa mãn điều kiện $$(a, b) = 1$$ và tích $$ab$$ là số chính phương thì $$a, b$$ là các số chính phương.

**Chứng minh.** Giả sử trong hai số $$a, b$$ có ít nhất một số không là số chính phương. Không mất tính tổng quát ta giả sử số đó là $$a$$.

Khi đó tồn tại một ước nguyên tố $$p$$ của $$a$$ mà trong phân tích $$a$$ thành tích các thừa số nguyên tố thì số mũ của $$p$$ lẻ.

Hơn nữa, do $$(a, b) = 1$$ nên số mũ của $$p$$ trong phân tích $$ab$$ thành tích các thừa số nguyên tố bằng với số mũ của $$p$$ trong phân tích $$a$$ thành tích các thừa số nguyên tố và số này là số lẻ.

Điều này mâu thuẫn với giả thiết $$ab$$ là số chính phương.

Vậy điều giả sử là sai, do đó $$a, b$$ đều là các số chính phương.

**Bổ đề 2.** Nếu $$a, b$$ là các số nguyên dương có ước chung lớn nhất là $$d$$ và tích $$ab$$ là số chính phương thì tồn tại các số nguyên dương $$u, v$$ sao cho $$a = du^2$$, $$b = dv^2$$ đồng thời $$(u, v) = 1$$.

**Chứng minh.** Vì $$(a, b) = d$$ nên $$\left(\dfrac{a}{d}, \dfrac{b}{d}\right) = 1$$ và $$\dfrac{a}{d} \cdot \dfrac{b}{d} = \dfrac{ab}{d^2}$$ là số chính phương nên theo bổ đề 1 thì $$\dfrac{a}{d}, \dfrac{b}{d}$$ đều là các số chính phương.

Điều này có nghĩa là tồn tại các số nguyên dương $$u, v$$ sao cho $$\dfrac{a}{d} = u^2$$, $$\dfrac{b}{d} = v^2$$.

Suy ra $$a = du^2$$, $$b = dv^2$$ và rõ ràng $$(u, v) = 1$$.

*Dưới đây là bài toán tôi rất thích khi dạy cho học sinh trong chuyên đề về số chính phương và các cách tiếp cận bài toán.*

**Bài toán 1.** Xét các số nguyên dương $$x, y$$ thỏa mãn điều kiện $$x^2 + y^2 + x$$ chia hết cho $$xy$$. Chứng minh rằng $$x$$ là số chính phương.

**Cách 1.** Vì $$x^2 + y^2 + x$$ chia hết cho $$xy$$ nên tồn tại số nguyên dương $$k$$ thỏa mãn

$$x^2 + y^2 + x = kxy \Leftrightarrow x(ky - x - 1) = y^2. \quad (1)$$

Ta sẽ chứng minh $$x$$ và $$ky - x - 1$$ là hai số nguyên tố cùng nhau.

Thật vậy, gọi $$d$$ là ước chung lớn nhất của hai số $$x$$ và $$ky - x - 1$$ thì $$x(ky - x - 1) \vdots d^2$$.

Từ $$(1)$$ ta suy ra $$y^2 \vdots d^2 \Rightarrow y \vdots d \Rightarrow ky \vdots d$$.

Vì $$x \vdots d$$, $$ky \vdots d$$, $$ky - x - 1 \vdots d$$ nên $$1 \vdots d$$, dẫn tới $$d = 1$$.

Từ đây, áp dụng bổ đề 1 ta suy ra $$x$$ là số chính phương.

**Cách 2.** *Lời giải này dựa vào ý tưởng, nếu hai số nguyên dương $$m, n$$ thỏa mãn $$m \vdots n$$ và $$n \vdots m$$ thì $$m = n$$.*

Gọi $$t$$ là ước chung lớn nhất của hai số $$x, y$$ thì tồn tại số nguyên dương $$a, b$$ thỏa mãn đồng thời các điều kiện $$(a, b) = 1$$ và $$x = ta$$, $$y = tb$$.

Khi đó $$x^2 + y^2 + x = t(ta^2 + tb^2 + a)$$ và $$xy = t \cdot tab$$.

Suy ra $$ta^2 + tb^2 + a \vdots tab$$ kéo theo $$ta^2 + tb^2 + a$$ chia hết cho cả $$a$$ và $$t$$.

Vì $$ta^2 + tb^2 + a \vdots t$$ nên $$a \vdots t$$.

Vì $$ta^2 + tb^2 + a \vdots a$$ nên $$tb^2 \vdots a$$ mà $$(a, b) = 1$$ nên $$t \vdots a$$.

Từ đó suy ra $$a = t$$. Điều này dẫn tới $$x = a^2$$ là số chính phương.

**Cách 3.** *Lời giải này sử dụng bổ đề 2 và kết hợp tính chất: Điều kiện cần để phương trình bậc hai với các hệ số nguyên có nghiệm nguyên là biệt thức delta phải là số chính phương.*

Đặt $$x^2 + y^2 + x = kxy \Leftrightarrow y^2 - kxy + x^2 + x = 0$$.

Coi phương trình trên là phương trình bậc hai ẩn $$y$$, $$x$$ là tham số.

Ta có $$\Delta = k^2 x^2 - 4(x^2 + x) = x(k^2 x - 4x - 4)$$ phải là số chính phương.

Dễ thấy $$(x, k^2 x - 4x - 4) = d$$ thì $$d \in \{1; 2; 4\}$$.

Do $$\Delta$$ là số chính phương nên tồn tại các số nguyên dương $$u, v$$ sao cho $$x = du^2$$, $$k^2 x - 4x - 4 = dv^2$$.

- Nếu $$d = 1$$ hoặc $$d = 4$$ thì rõ ràng $$x$$ là số chính phương.
- Nếu $$d = 2$$ thì thay $$x = 2u^2$$ vào $$k^2 x - 4x - 4 = 2v^2$$ ta được

$$k^2 u^2 - 4u^2 - 2 = v^2 \quad \text{hay} \quad (ku - v)(ku + v) = 4u^2 + 2.$$

Lại có $$ku - v = (ku + v) - 2v$$ nên $$ku - v$$ và $$ku + v$$ cùng tính chẵn.

Suy ra $$(ku - v)(ku + v) \vdots 4$$ mà $$4u^2 + 2$$ không chia hết cho $$4$$, mâu thuẫn.

Vậy trường hợp $$d = 2$$ không xảy ra. Do đó $$x$$ là số chính phương.

**Cách 4.** *Lời giải này sử dụng khái niệm số mũ đúng. Số mũ đúng của số nguyên tố $$p$$ trong phân tích tiêu chuẩn (phân tích thành tích các thừa số nguyên tố) của số nguyên dương $$n$$ là số tự nhiên $$\alpha$$ thỏa mãn đồng thời các điều kiện $$n$$ chia hết cho $$p^\alpha$$ và không chia hết cho $$p^{\alpha + 1}$$. Ví dụ $$200 = 2^3 \cdot 5^2$$ chia hết cho $$2^3$$ mà không chia hết cho $$2^4$$ nên số mũ đúng của $$2$$ trong phân tích tiêu chuẩn của $$200$$ là $$3$$.*

Nếu $$x = 1$$ thì khẳng định được chứng minh.

Với $$x > 1$$, gọi $$p$$ là ước nguyên tố bất kì của $$x$$, gọi $$\alpha, \beta$$ tương ứng là số mũ đúng của $$p$$ trong $$x$$ và $$y$$.

Khi đó số mũ đúng của $$p$$ trong tích $$xy$$ là $$\alpha + \beta$$.

Ta đi tìm số mũ đúng của $$p$$ trong $$x^2 + y^2 + x$$. Ta có số mũ đúng của $$p$$ trong $$x^2, y^2, x$$ tương ứng là $$2\alpha, 2\beta, \alpha$$. Xét các khả năng:

- Nếu $$\alpha > 2\beta$$ thì $$x^2 + y^2 + x$$ chia hết cho $$p^{2\beta}$$ nhưng không chia hết cho $$p^{2\beta + 1}$$. Suy ra số mũ đúng của $$p$$ trong $$x^2 + y^2 + x$$ là $$2\beta$$.
- Nếu $$0 < \alpha < 2\beta$$ thì $$x^2 + y^2 + x$$ chia hết cho $$p^\alpha$$ nhưng không chia hết cho $$p^{\alpha + 1}$$. Suy ra số mũ đúng của $$p$$ trong $$x^2 + y^2 + x$$ là $$\alpha$$.
- Nếu $$\alpha = 2\beta$$ thì số mũ đúng của $$p$$ trong $$x^2 + y^2 + x$$ không nhỏ hơn $$\alpha = 2\beta$$.

Như vậy trong hai trường hợp đầu thì số mũ của $$p$$ trong $$x^2 + y^2 + x$$ là $$\min\{\alpha, 2\beta\}$$, trong khi đó số mũ của $$p$$ trong $$xy$$ là $$\alpha + \beta$$.

Dễ thấy rằng trong hai trường hợp này thì $$\alpha + \beta > \min\{\alpha, 2\beta\}$$ nghĩa là $$x^2 + y^2 + x$$ không thể chia hết cho $$xy$$. Điều này có nghĩa là $$\alpha = 2\beta$$ tức là nếu $$x \vdots p$$ thì số mũ đúng của $$p$$ trong $$x$$ là số chẵn. Do đó $$x$$ là số chính phương.

Hơn nữa, chứng minh này cũng cho ta thấy nếu $$d$$ là ước chung lớn nhất của $$x$$ và $$y$$ thì $$x = d^2$$.

**Kết luận.** Những chứng minh trên, ở một chừng mực nào đó cho ta những cách tiếp cận khác nhau về một bài toán. Có thể còn có nhiều lời giải hay và tốt hơn cho bài toán nói trên.

Một câu hỏi tự nhiên đặt ra là liệu có tồn tại các số nguyên dương $$x, y$$ thỏa mãn điều kiện $$x^2 + y^2 + x$$ chia hết cho $$xy$$.

Câu trả lời là có, chẳng hạn $$(x, y) = (1; 1)$$. Ngoài ra ta còn có thể chỉ ra rằng tồn tại vô hạn bộ số nguyên dương $$(x, y)$$ thỏa mãn điều kiện bài toán.

Thật vậy, ta xét các cặp $$(x, y) = (a^2, ab)$$ trong đó $$a, b$$ là các số nguyên dương thỏa mãn điều kiện $$a^2 + b^2 + 1$$ chia hết cho $$ab$$ thì $$x^2 + y^2 + x = a^2(a^2 + b^2 + 1)$$ chia hết cho $$xy = a^2 \cdot ab$$.

Ta chỉ ra tồn tại vô hạn cặp số nguyên dương $$(a, b)$$ sao cho $$a^2 + b^2 + 1 \vdots ab$$ bằng cách chứng minh tồn tại vô hạn cặp số nguyên dương $$(a, b)$$ thỏa mãn điều kiện

$$a^2 + b^2 + 1 = 3ab. \quad (*)$$

Rõ ràng cặp $$(a_0, b_0) = (2; 1)$$ thỏa mãn điều kiện trên.

Ta thấy rằng nếu cặp số nguyên dương $$(a_n, b_n)$$ thỏa mãn $$(*)$$ thì hai cặp $$(a_n, 3a_n - b_n)$$ và $$(3b_n - a_n, b_n)$$ cũng thỏa mãn $$(*)$$.

Lưu ý rằng một trong hai cặp $$(a_n, 3a_n - b_n)$$ và $$(3b_n - a_n, b_n)$$ sẽ là cặp số nguyên dương và tổng hai số ở cặp đó sẽ lớn hơn $$a_n + b_n$$.

Chẳng hạn nếu $$a_n > b_n$$ thì $$a_n, 3a_n - b_n$$ sẽ là các số nguyên dương và

$$a_n + (3a_n - b_n) > 2a_n > a_n + b_n.$$

Điều này có nghĩa là từ nghiệm nguyên dương $$(a_n, b_n)$$ của $$(*)$$ ta sẽ xây dựng một nghiệm mới $$(a_{n+1}, b_{n+1})$$ mà $$a_{n+1} + b_{n+1} > a_n + b_n$$. Quá trình này sẽ kéo dài vô hạn, và do đó ta sẽ thu được vô hạn nghiệm của $$(*)$$.

Dãy nghiệm dưới đây minh họa điều đó.

$$(2; 1) \to (2; 5) \to (13; 5) \to (13; 34) \to (89; 34) \to \dots$$

Bạn đọc có thể sử dụng các kĩ thuật ở trên để giải một bài trong đề thi học sinh giỏi của Hàn Quốc năm 2014 được trình bày dưới đây (thực chất là bài toán 1 đã biến đổi).

**Bài toán 2.** Xét các số nguyên dương $$x, y$$ thỏa mãn điều kiện $$x^2 - 4y^2 + 1$$ là bội của $$(x - 2y)(1 - 2y)$$. Chứng minh rằng $$\lvert x - 2y\rvert$$ là số chính phương.

Để kết thúc bài viết, chúng tôi đưa ra một số bài mà bạn đọc có thể giải bằng nhiều cách khác nhau.

**Bài toán 3.** Xét các số nguyên $$a, b, c$$ khác $$0$$ thỏa mãn điều kiện $$\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} = 3$$. Chứng minh $$abc$$ là lập phương của một số nguyên.

**Bài toán 4.** Xét các số nguyên $$a, b, c$$ khác $$0$$ thỏa mãn $$\dfrac{ab}{c} + \dfrac{bc}{a} + \dfrac{ca}{b}$$ là số nguyên. Chứng minh rằng $$\dfrac{ab}{c}, \dfrac{bc}{a}, \dfrac{ca}{b}$$ đều là các số nguyên.

**Bài toán 5.** Cho $$a, b, c$$ là độ dài ba cạnh của một tam giác, $$(a, b, c) = 1$$ và

$$\frac{a^2 + b^2 - c^2}{a + b - c}, \quad \frac{b^2 + c^2 - a^2}{b + c - a}, \quad \frac{c^2 + a^2 - b^2}{c + a - b}$$

đều là các số nguyên. Chứng minh rằng $$(a + b - c)(b + c - a)(c + a - b)$$ hoặc $$2(a + b - c)(b + c - a)(c + a - b)$$ là một số chính phương.

**Bài toán 6.** Cho $$a, b, c$$ là các số nguyên dương thỏa mãn $$(a, b, c) = 1$$ và $$a^3 b^3 + b^3 c^3 + c^3 a^3$$ chia hết cho $$a^2 b^2 c^2$$. Chứng minh rằng $$abc$$ là số chính phương.

**Bài toán 7.** Cho $$a, b, c$$ là các số nguyên dương thỏa mãn các điều kiện $$b^3 \vdots a$$, $$c^3 \vdots b$$, $$a^3 \vdots c$$. Chứng minh rằng $$(a + b + c)^{13} \vdots abc$$.
