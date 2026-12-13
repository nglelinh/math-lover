---
layout: ttt_article
title: "Tìm hiểu sâu một bài toán"
issue: "147-148"
order: 360
pages: "36–37"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "Nguyễn Tiến Lâm (GV. Trường THPT chuyên Đại học Khoa học Tự nhiên Hà Nội)"
---

Trên TTT2 số 145 (tháng 3.2015), mục Giải toán qua thư có bài toán suy luận sau.

**Bài 5(145).** Cho $$A$$ là một tập hợp gồm $$5$$ phần tử là những số nguyên. Kí hiệu $$S = \{x + y \mid x, y \in A\}$$. Biết rằng $$S$$ có $$9$$ phần tử. Chứng minh rằng tổng các phần tử của $$A$$ chia hết cho $$5$$.

Bản chất của bài toán trên là chứng minh số phần tử của $$S$$ không nhỏ hơn $$9$$ để từ đó suy ra số phần tử của $$S$$ bằng $$9$$ khi và chỉ khi các phần tử của $$A$$ lập thành một dãy số cách đều nhau (cấp số cộng). Trong bài viết này, ta sẽ đưa ra lời giải cho bài toán tổng quát và tìm hiểu thêm một số bài toán liên quan.

Trước hết ta cần lưu ý một số vấn đề sau:

1. Ta dùng kí hiệu $$\lvert X \rvert$$ để chỉ số phần tử của một tập hợp $$X$$ (hữu hạn).
2. Nếu có $$n$$ người (với $$n \ge 2$$), hai người bất kì đều bắt tay nhau thì số bắt tay sẽ là $$\frac{n(n - 1)}{2}$$. Một phát biểu tương tự là nếu tập $$X$$ có $$n$$ phần tử thì sẽ có $$\frac{n(n - 1)}{2}$$ cách chọn ra hai phần tử từ tập $$X$$.
3. Dãy số $$a_1, a_2, \dots, a_n$$ được gọi là một cấp số cộng với công sai $$d$$ nếu $$a_i - a_{i-1} = d$$, với mọi $$i = 2, 3, \dots, n$$. Khi đó, ta có thể chứng minh được $$a_i = a_1 + (i - 1)d$$, với mọi $$i = 1, 2, \dots, n$$.

**Bài toán 1.** Cho tập hợp $$X = \{a_1, a_2, \dots, a_n\}$$ và đặt $$S = \{a_h + a_k \mid a_h, a_k \in X\}$$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của $$\lvert S \rvert$$.

**Lời giải.** Giả sử $$a_1 < a_2 < \dots < a_n$$.

Theo lưu ý 2 ở trên, có tất cả là $$\frac{n(n - 1)}{2}$$ tổng $$a_h + a_k$$, trong đó $$h, k$$ phân biệt và $$n$$ tổng $$a_h + a_h = 2a_h$$.

**a) Tìm giá trị nhỏ nhất của $$\lvert S \rvert$$.**

Ta thấy

$$2a_1 < a_1 + a_2 < 2a_2 < a_2 + a_3 < \dots < a_{n-1} + a_n < 2a_n.$$

Nghĩa là $$2n - 1$$ tổng này phân biệt. Suy ra $$\lvert S \rvert \ge 2n - 1$$.

Dấu bằng xảy ra khi và chỉ khi mọi số của $$S$$ đều thuộc tập hợp

$$Y = \{2a_1, a_1 + a_2, 2a_2, a_2 + a_3, \dots, a_{n-1} + a_n, 2a_n\}.$$

Xét số $$a_1 + a_3$$. Ta có $$a_1 + a_2 < a_1 + a_3 < a_2 + a_3$$. Mà $$a_1 + a_3 \in Y$$ nên $$a_1 + a_3 = 2a_2$$ hay $$a_2 - a_1 = a_3 - a_2$$.

Xét tiếp tổng $$a_2 + a_4$$, tương tự ta suy ra $$a_3 - a_2 = a_4 - a_3$$.

Cứ tiếp tục như vậy ta sẽ suy ra

$$a_2 - a_1 = a_3 - a_2 = \dots = a_n - a_{n-1}.$$

Đặt mỗi hiệu trên là $$d$$. Khi đó $$a_i = a_1 + (i - 1)d$$, với mọi $$i = 1, 2, \dots, n$$.

Suy ra với mọi $$h, k = 1, 2, \dots, n$$ ta có $$a_h + a_k = 2a_1 + (h + k - 2)d$$.

- Nếu $$h + k$$ chẵn thì

$$a_h + a_k = 2\left[a_1 + \left(\frac{h + k}{2} - 1\right)d\right] = 2a_{\frac{h+k}{2}} \in Y.$$

- Nếu $$h + k$$ lẻ thì

$$a_h + a_k = a_1 + \left(\frac{h + k - 1}{2} - 1\right)d + a_1 + \left(\frac{h + k + 1}{2} - 1\right)d = a_{\frac{h+k-1}{2}} + a_{\frac{h+k+1}{2}} \in Y$$

vì $$\frac{h + k + 1}{2} - \frac{h + k - 1}{2} = 1$$.

Suy ra mọi tổng $$a_h + a_k$$ đều thuộc $$Y$$.

Vậy giá trị nhỏ nhất của $$\lvert S \rvert$$ là $$2n - 1$$, đạt được khi và chỉ khi $$X$$ là một cấp số cộng.

**b) Tìm giá trị lớn nhất của $$\lvert S \rvert$$.**

Ta có

$$\lvert S \rvert \le \frac{n(n - 1)}{2} + n = \frac{n(n + 1)}{2}.$$

Ta sẽ chỉ ra một ví dụ để dấu bằng xảy ra.

Chọn $$a_i = 10^i$$, với mọi $$i = 1, 2, \dots, n$$. Ta cần chứng minh các tổng $$a_h + a_k$$ đôi một phân biệt. Giả sử tồn tại hai tổng bằng nhau là $$a_h + a_k = a_p + a_q$$, với $$k \ge h$$, $$q \ge p$$.

Suy ra $$10^h(10^{k-h} + 1) = 10^p(10^{q-p} + 1)$$.

Do đó $$h = p$$, $$k - h = q - p$$ hay $$k = q$$: vô lí.

Vậy giá trị lớn nhất của $$\lvert S \rvert$$ là $$\frac{n(n + 1)}{2}$$.

**Nhận xét.** Một ví dụ đơn giản khi $$\lvert S \rvert$$ đạt giá trị nhỏ nhất là $$X = \{1, 2, 3, \dots, n\}$$. Khi đó $$S = \{2, 3, 4, \dots, 2n\}$$.

**Bài toán 2.** Trên một đường thẳng, xét $$n$$ điểm phân biệt $$A_1, A_2, \dots, A_n$$. Gọi $$M_{hk}$$ là trung điểm của đoạn thẳng $$A_h A_k$$. Gọi $$S$$ là tập hợp gồm các điểm $$M_{hk}$$, tìm giá trị lớn nhất và nhỏ nhất của $$\lvert S \rvert$$.

*Hướng dẫn.* Trên trục số là đường thẳng chứa các điểm, gọi tọa độ của điểm $$A_i$$ là $$x_i$$ thì tọa độ trung điểm $$M_{hk}$$ là $$\frac{x_h + x_k}{2}$$. Bài toán quy về bài toán 1.

**Bài toán 3.** Cho tập hợp $$X = \{a_1, a_2, \dots, a_n\}$$ và đặt $$D = \{a_h - a_k \mid a_h, a_k \in X\}$$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của $$\lvert D \rvert$$.

**Lời giải.** Giả sử $$a_1 < a_2 < \dots < a_n$$.

**a) Tìm giá trị nhỏ nhất của $$\lvert D \rvert$$.**

Ta thấy

$$a_1 - a_n < a_1 - a_{n-1} < \dots < a_1 - a_2 < a_1 - a_1 < a_2 - a_1 < a_3 - a_1 < \dots < a_n - a_1.$$

Nghĩa là $$2n - 1$$ hiệu này phân biệt. Suy ra $$\lvert D \rvert \ge 2n - 1$$.

Nếu dấu bằng xảy ra thì ta phải có

$$a_2 - a_1 = a_3 - a_2 = a_4 - a_3 = \dots = a_n - a_{n-1} = d$$

hay dãy số $$a_1, a_2, \dots, a_n$$ lập thành cấp số cộng với công sai $$d$$.

Đảo lại, nếu dãy số $$a_1, a_2, \dots, a_n$$ lập thành cấp số cộng với công sai $$d$$ thì $$a_i = a_1 + (i - 1)d$$, với mọi $$i = 1, 2, \dots, n$$.

Suy ra với mọi $$h, k = 1, 2, \dots, n$$ ta có $$a_h - a_k = (h - k)d$$.

- Với $$h \ge k$$ thì $$a_h - a_k = a_{h-k+1} - a_1$$.
- Với $$h < k$$ thì $$a_h - a_k = a_1 - a_{k-h+1}$$.

Đẳng thức trên khẳng định khi dãy số $$a_1, a_2, \dots, a_n$$ lập thành cấp số cộng thì $$\lvert D \rvert = 2n - 1$$.

**b) Tìm giá trị lớn nhất của $$\lvert D \rvert$$.**

Số hiệu $$a_h - a_k$$ với $$h, k$$ phân biệt và $$h, k = 1, 2, \dots, n$$ là $$n(n - 1)$$.

Vì $$a_h - a_h = 0$$, với mọi $$h$$ nên $$\lvert D \rvert \le n^2 - n + 1$$.

Tương tự như bài 1, bằng cách chọn $$a_i = 10^i$$, với mọi $$i = 1, 2, \dots, n$$, ta chỉ ra rằng các hiệu $$a_h - a_k$$ nhận đúng $$n^2 - n + 1$$ giá trị, nghĩa là khi đó $$\lvert D \rvert = n^2 - n + 1$$.

**Nhận xét.** Nếu thay hiệu $$a_h - a_k$$ bằng $$\lvert a_h - a_k \rvert$$ thì ta có thể phát biểu bài toán 3 dưới dạng bài toán hình học sau đây.

**Bài toán 4.** Trên một đường thẳng, xét $$n$$ điểm phân biệt $$A_1, A_2, \dots, A_n$$. Kí hiệu $$d_{hk}$$ là khoảng cách giữa hai điểm $$A_h, A_k$$, trong đó $$h, k$$ không nhất thiết phân biệt. Hỏi số giá trị mà các số $$d_{hk}$$ có thể nhận được nhiều nhất và ít nhất là bao nhiêu?

*Đáp số.* Số giá trị nhỏ nhất là $$n$$, số giá trị lớn nhất là $$\frac{n(n - 1)}{2} + 1 = \frac{n^2 - n + 2}{2}$$.

Cuối cùng để kết thúc bài viết, ta đưa ra một hướng tổng quát cho bài toán 1. Do khuôn khổ bài báo, nên chúng tôi chỉ phát biểu bài toán, việc tìm lời giải được xem như một bài tập “thể thao trí tuệ” dành cho độc giả.

**Bài toán 5.** Xét tập hợp $$A$$ có $$n$$ phần tử và kí hiệu $$S_k$$ là số giá trị khác nhau của tổng $$k$$ phần tử (không nhất thiết phân biệt) thuộc $$A$$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của $$S_k$$.
