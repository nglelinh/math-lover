---
layout: post
title: "Hệ số góc của đường thẳng"
chapter: '30'
order: 4
lang: vi
categories:
- chapter30
lesson_type: required
excerpt: "Ý nghĩa hệ số góc a của đường thẳng y = ax + b, điều kiện để hai đường thẳng song song, trùng nhau và cắt nhau."
---

Trên đường thẳng $$y = ax + b$$ ($$a \neq 0$$), mỗi khi $$x$$ tăng thêm $$1$$ đơn vị thì $$y$$ thay đổi đúng $$a$$ đơn vị — con số $$a$$ đo chính xác độ dốc lên hay dốc xuống của đường thẳng, nên được gọi là **hệ số góc**. Hai con đường có cùng độ dốc (cùng hệ số góc $$a$$) thì chắc chắn song song hoặc trùng nhau, còn khác độ dốc thì nhất định sẽ cắt nhau!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- hiểu khái niệm góc tạo bởi đường thẳng $$y = ax + b$$ ($$a \neq 0$$) với trục $$Ox$$ và ý nghĩa hình học của **hệ số góc $$a$$**;
- nhận biết nhanh hai đường thẳng **song song**, **trùng nhau** hay **cắt nhau** dựa vào $$a$$ và $$b$$;
- lập được phương trình đường thẳng khi biết hệ số góc (hoặc quan hệ song song) và một điểm đi qua, đồng thời tìm được toạ độ giao điểm của hai đường thẳng cắt nhau.

</div>

## Bài toán mở đầu

Hai xe máy cùng chạy đều trên một tuyến đường thẳng hướng về thành phố.
- **Xe thứ nhất** xuất phát tại cột mốc $$10\text{ km}$$ và chạy với vận tốc $$40\text{ km/h}$$, nên vị trí sau $$x$$ giờ là $$y = 40x + 10$$.
- **Xe thứ hai** xuất phát tại cột mốc $$25\text{ km}$$ và cũng chạy với vận tốc $$40\text{ km/h}$$, nên vị trí sau $$x$$ giờ là $$y = 40x + 25$$.

**Câu hỏi:** Nếu vẽ hai đường thẳng biểu diễn chuyển động của hai xe trên cùng một mặt phẳng toạ độ $$Oxy$$, hai đường thẳng đó có bao giờ cắt nhau không? Về mặt thực tế, điều đó có nghĩa là gì đối với khoảng cách giữa hai xe?

## Trực giác và Khám phá

Để hiểu vì sao hệ số $$a$$ lại được gọi là **hệ số góc**, ta hãy quan sát góc $$\alpha$$ tạo bởi phần đường thẳng nằm phía trên trục $$Ox$$ và tia $$Ox$$ (chiều dương của trục hoành):

1. **Dấu của $$a$$ quyết định hướng đi lên hay đi xuống:**
   - Khi **$$a > 0$$**, khi $$x$$ tăng thì $$y$$ tăng, nên đường thẳng đi lên từ trái sang phải và tạo với chiều dương trục $$Ox$$ một **góc nhọn** ($$0^\circ < \alpha < 90^\circ$$).
   - Khi **$$a < 0$$**, khi $$x$$ tăng thì $$y$$ giảm, nên đường thẳng đi xuống từ trái sang phải và tạo với chiều dương trục $$Ox$$ một **góc tù** ($$90^\circ < \alpha < 180^\circ$$).
2. **Độ lớn $$\lvert a \rvert$$ quyết định độ dốc:**
   - Nếu $$a > 0$$, $$a$$ càng lớn thì góc nhọn $$\alpha$$ càng lớn (đường thẳng càng dốc đứng lên).
   - Nếu $$a < 0$$, $$\lvert a \rvert$$ càng lớn (tức $$a$$ càng âm sâu, ví dụ $$-5$$ so với $$-1$$) thì đường thẳng càng dốc xuống mạnh hơn.
3. **Vai trò của $$b$$:** Thay đổi $$b$$ không làm thay đổi độ nghiêng của đường thẳng, mà chỉ **tịnh tiến** đường thẳng lên trên hoặc xuống dưới dọc theo trục $$Oy$$ qua điểm $$(0; b)$$. Do đó, hai đường thẳng có cùng hệ số góc $$a$$ sẽ có cùng độ nghiêng — tức là song song (nếu $$b \neq b'$$) hoặc trùng nhau (nếu $$b = b'$$).

Hãy kéo hai thanh trượt $$a$$ và $$b$$ dưới đây để quan sát đường thẳng xoay quanh giao điểm $$(0; b)$$ khi $$a$$ thay đổi, và trượt song song lên xuống khi $$b$$ thay đổi:

{% include interactive-frame.html path="interactives/chapter30/line-slope.html" title="Minh hoạ: Hệ số góc của đường thẳng" description="Điều chỉnh hệ số góc a và tung độ gốc b của y = ax + b." height="330px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hệ số góc của đường thẳng).** Trong mặt phẳng toạ độ $$Oxy$$, gọi $$\alpha$$ là góc tạo bởi đường thẳng $$y = ax + b$$ ($$a \neq 0$$) và tia $$Ox$$ (góc tạo bởi phần đường thẳng nằm phía trên trục $$Ox$$ và phần trục $$Ox$$ ở bên phải giao điểm).

Hệ số $$a$$ trong phương trình $$y = ax + b$$ ($$a \neq 0$$) được gọi là **hệ số góc** của đường thẳng đó.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Chiều biến thiên và độ dốc của đường thẳng).** Xét đường thẳng $$y = ax + b$$ ($$a \neq 0$$) tạo với trục $$Ox$$ góc $$\alpha$$:
- Khi $$a > 0$$: đường thẳng đi lên từ trái sang phải và $$\alpha$$ là **góc nhọn**. Hệ số $$a$$ càng lớn thì góc $$\alpha$$ càng lớn (nhưng vẫn nhỏ hơn $$90^\circ$$).
- Khi $$a < 0$$: đường thẳng đi xuống từ trái sang phải và $$\alpha$$ là **góc tù**.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Vị trí tương đối của hai đường thẳng).** Cho hai đường thẳng $$d: y = ax + b$$ ($$a \neq 0$$) và $$d': y = a'x + b'$$ ($$a' \neq 0$$):
- **$$d$$ song song với $$d'$$** ($$d \parallel d'$$) $$\iff a = a'$$ và $$b \neq b'$$.
- **$$d$$ trùng với $$d'$$** ($$d \equiv d'$$) $$\iff a = a'$$ và $$b = b'$$.
- **$$d$$ cắt $$d'$$** $$\iff a \neq a'$$.
  *(Đặc biệt: nếu $$a \neq a'$$ và $$b = b'$$ thì hai đường thẳng cắt nhau tại một điểm trên trục tung $$Oy$$, chính là điểm $$(0; b)$$.)*
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi thường gặp cần tránh:**
1. **Quên kiểm tra điều kiện $$b \neq b'$$ khi xét song song:** Nhiều bạn chỉ giải $$a = a'$$ rồi vội kết luận song song, dẫn đến nhận nhầm giá trị $$m$$ làm hai đường thẳng **trùng nhau**!
2. **Quên điều kiện $$a \neq 0, a' \neq 0$$:** Khi hệ số góc chứa tham số $$m$$ (ví dụ $$y = (m - 1)x + 2$$), luôn phải đặt điều kiện $$m - 1 \neq 0 \iff m \neq 1$$ trước khi xét song song hay cắt nhau.
3. **Nhầm vị trí hệ số góc:** Với đường thẳng $$y = 4 - 3x$$, hệ số góc là $$a = -3$$ (không phải $$4$$!).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Nhận biết hệ số góc và độ dốc).** Cho ba đường thẳng:
$$d_1: y = 3x - 1$$, $$\quad d_2: y = 5 - 2x$$, $$\quad d_3: y = \dfrac{1}{2}x + 4$$.
a) Xác định hệ số góc của mỗi đường thẳng và cho biết góc tạo bởi từng đường thẳng với trục $$Ox$$ là góc nhọn hay góc tù.
b) Giữa $$d_1$$ và $$d_3$$, đường thẳng nào tạo với trục $$Ox$$ một góc lớn hơn?

**Lời giải.**
a)
- $$d_1$$ có hệ số góc $$a_1 = 3 > 0 \implies$$ góc nhọn.
- $$d_2: y = -2x + 5$$ có hệ số góc $$a_2 = -2 < 0 \implies$$ góc tù.
- $$d_3$$ có hệ số góc $$a_3 = \dfrac{1}{2} > 0 \implies$$ góc nhọn.

b) Vì $$a_1 = 3 > \dfrac{1}{2} = a_3 > 0$$ nên đường thẳng $$d_1$$ dốc hơn và tạo với trục $$Ox$$ một góc **lớn hơn** so với $$d_3$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Viết phương trình đường thẳng song song đi qua một điểm).** Viết phương trình đường thẳng $$d$$ biết $$d$$ song song với đường thẳng $$\Delta: y = 3x - 2$$ và đi qua điểm $$A(1; 5)$$.

**Lời giải.**
- Gọi phương trình đường thẳng $$d$$ là $$y = ax + b$$ ($$a \neq 0$$).
- Vì $$d \parallel \Delta$$ nên ta có $$a = 3$$ và $$b \neq -2$$. Phương trình $$d$$ có dạng $$y = 3x + b$$.
- Vì $$d$$ đi qua điểm $$A(1; 5)$$, thay $$x = 1, y = 5$$ vào phương trình:

$$5 = 3 \cdot 1 + b \implies b = 5 - 3 = 2.$$

Giá trị $$b = 2$$ thoả mãn điều kiện $$b \neq -2$$.
Vậy phương trình đường thẳng $$d$$ là $$y = 3x + 2$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tìm tham số theo vị trí tương đối của hai đường thẳng).** Cho hai đường thẳng $$d_1: y = (m - 1)x + 2m$$ ($$m \neq 1$$) và $$d_2: y = 2x + m + 1$$. Tìm giá trị của $$m$$ để:
a) $$d_1$$ cắt $$d_2$$;
b) $$d_1$$ song song với $$d_2$$;
c) $$d_1$$ cắt $$d_2$$ tại một điểm trên trục tung $$Oy$$.

**Lời giải.** Điều kiện để $$d_1$$ là đường thẳng của hàm số bậc nhất là $$m - 1 \neq 0 \iff m \neq 1$$.
a) $$d_1$$ cắt $$d_2 \iff m - 1 \neq 2 \iff m \neq 3$$. Kết hợp điều kiện, ta cần $$m \neq 1$$ và $$m \neq 3$$.
b) $$d_1 \parallel d_2 \iff \begin{cases} m - 1 = 2 \\ 2m \neq m + 1 \end{cases} \iff \begin{cases} m = 3 \\ m \neq 1 \end{cases} \implies m = 3$$ (thoả mãn điều kiện $$m \neq 1$$).
c) $$d_1$$ cắt $$d_2$$ tại một điểm trên trục tung $$Oy \iff \begin{cases} m - 1 \neq 2 \\ 2m = m + 1 \end{cases} \iff \begin{cases} m \neq 3 \\ m = 1 \end{cases}$$. Tuy nhiên $$m = 1$$ không thoả mãn điều kiện $$m \neq 1$$ ban đầu, nên **không có giá trị $$m$$ nào** thoả mãn.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tìm toạ độ giao điểm của hai đường thẳng cắt nhau).** Tìm toạ độ giao điểm $$I$$ của hai đường thẳng $$d_1: y = 2x - 1$$ và $$d_2: y = -x + 5$$.

**Lời giải.** Vì $$a_1 = 2 \neq -1 = a_2$$ nên $$d_1$$ chắc chắn cắt $$d_2$$.
Tại giao điểm $$I(x_0; y_0)$$, tung độ của điểm thuộc cả hai đường thẳng phải bằng nhau, nên hoành độ $$x_0$$ là nghiệm của phương trình:

$$2x_0 - 1 = -x_0 + 5 \iff 3x_0 = 6 \iff x_0 = 2.$$

Thay $$x_0 = 2$$ vào phương trình của $$d_1$$: $$y_0 = 2 \cdot 2 - 1 = 3$$.
Kiểm tra lại với $$d_2$$: $$y_0 = -2 + 5 = 3$$ (khớp hoàn toàn!).
Vậy toạ độ giao điểm là $$I(2; 3)$$.
</div>

## Ứng dụng

Hệ số góc và giao điểm của hai đường thẳng là công cụ phân tích rất hữu ích trong thực tế:

- **Kĩ thuật xây dựng và Giao thông:** Độ dốc của mái nhà, đường dốc cho xe lăn hay đường đèo được đo bằng tỉ lệ giữa độ cao thay đổi và quãng đường đi ngang — chính là hệ số góc $$a$$ (thường viết dưới dạng phần trăm, ví dụ dốc $$10\%$$ ứng với $$a = 0{,}1$$).
- **Phân tích điểm hoà vốn trong kinh doanh:** Một tiệm bánh có chi phí sản xuất $$x$$ hộp bánh là $$C(x) = 40x + 600$$ (nghìn đồng) và doanh thu bán được là $$R(x) = 70x$$ (nghìn đồng). Giao điểm của hai đường thẳng xảy ra khi $$70x = 40x + 600 \implies x = 20$$ hộp (tại doanh thu $$1\,400$$ nghìn đồng). Đây gọi là **điểm hoà vốn**: bán từ $$21$$ hộp trở lên tiệm mới bắt đầu có lãi!
- **Khoa học dữ liệu (Hồi quy tuyến tính):** Khi thu thập dữ liệu chiều cao và cân nặng hay giá nhà theo diện tích, các nhà khoa học dữ liệu tìm một đường thẳng xu hướng $$y = ax + b$$ khớp nhất với đám mây điểm để dự báo. Hệ số góc $$a$$ cho biết khi đầu vào tăng $$1$$ đơn vị thì đầu ra tăng trung bình bao nhiêu.
- **Kết nối lên Giải tích (Lớp 11–12):** Khi học về **đạo hàm**, khái niệm hệ số góc của tiếp tuyến tại một điểm trên đường cong chính là sự mở rộng trực tiếp của hệ số góc $$a$$ mà em đang học hôm nay.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa hệ số góc dương tạo góc nhọn và âm tạo góc tù]({{ site.baseurl }}/public/images/chapter30/ex_19_04_slope_angle.svg)

**Bài 1.** Tìm hệ số góc của mỗi đường thẳng sau và xác định góc tạo bởi đường thẳng với trục $$Ox$$ là góc nhọn hay góc tù:
a) $$y = 5x - 3$$; $$\qquad$$ b) $$y = 2 - \dfrac{3}{4}x$$; $$\qquad$$ c) $$y = \dfrac{6x + 1}{2}$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$a = 5 > 0 \implies$$ góc nhọn.
b) $$a = -\dfrac{3}{4} < 0 \implies$$ góc tù.
c) Viết lại $$y = 3x + \dfrac{1}{2}$$, nên $$a = 3 > 0 \implies$$ góc nhọn.

</details>

**Bài 2.** Viết phương trình đường thẳng $$d$$ đi qua điểm $$M(-1; 4)$$ và có hệ số góc bằng $$-2$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì đường thẳng có hệ số góc $$a = -2$$ nên có dạng $$y = -2x + b$$.
Thay $$x = -1, y = 4$$: $$4 = -2(-1) + b \implies 4 = 2 + b \implies b = 2$$.
Vậy phương trình đường thẳng $$d$$ là $$y = -2x + 2$$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa ba vị trí tương đối giữa hai đường thẳng]({{ site.baseurl }}/public/images/chapter30/ex_19_04_two_lines_pos.svg)

**Bài 3.** Cho hai đường thẳng $$d_1: y = (k - 2)x + 3$$ ($$k \neq 2$$) và $$d_2: y = 4x + k - 3$$. Tìm $$k$$ để:
a) $$d_1 \parallel d_2$$; $$\qquad$$ b) $$d_1 \equiv d_2$$; $$\qquad$$ c) $$d_1$$ cắt $$d_2$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$d_1 \parallel d_2 \iff \begin{cases} k - 2 = 4 \\ 3 \neq k - 3 \end{cases} \iff \begin{cases} k = 6 \\ k \neq 6 \end{cases}$$ (vô lí). Vậy **không có giá trị $$k$$ nào** để $$d_1 \parallel d_2$$.
b) $$d_1 \equiv d_2 \iff \begin{cases} k - 2 = 4 \\ 3 = k - 3 \end{cases} \iff k = 6$$ (thoả mãn $$k \neq 2$$).
c) $$d_1$$ cắt $$d_2 \iff k - 2 \neq 4 \iff k \neq 6$$ (kết hợp điều kiện $$k \neq 2$$).

</details>

**Bài 4.** Hãy ghép mỗi đường thẳng $$d_1: y = \dfrac{1}{2}x + 1$$, $$d_2: y = 2x + 1$$, $$d_3: y = -3x + 1$$ với nhận xét đúng về vị trí của chúng trên mặt phẳng toạ độ $$Oxy$$.

<details markdown="1">
<summary>Đáp án</summary>

Cả ba đường thẳng đều có tung độ gốc $$b = 1$$ và các hệ số góc khác nhau ($$\dfrac{1}{2} \neq 2 \neq -3$$), nên chúng **đồng quy (cắt nhau) tại cùng một điểm $$(0; 1)$$ trên trục tung $$Oy$$**. Trong đó $$d_2$$ dốc lên mạnh hơn $$d_1$$, còn $$d_3$$ đi xuống (tạo góc tù với $$Ox$$).

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Chứng minh rằng ba điểm $$A(1; 3)$$, $$B(2; 5)$$ và $$C(-1; -1)$$ thẳng hàng bằng cách viết phương trình đường thẳng đi qua $$A, B$$ rồi kiểm tra điểm $$C$$.

<details markdown="1">
<summary>Đáp án</summary>

Gọi đường thẳng đi qua $$A(1; 3)$$ và $$B(2; 5)$$ là $$y = ax + b$$ ($$a \neq 0$$).
Ta có hệ điều kiện:
$$\begin{cases} a \cdot 1 + b = 3 \\ a \cdot 2 + b = 5. \end{cases}$$
Trừ vế theo vế: $$a = 2$$, suy ra $$b = 3 - 2 = 1$$. Đường thẳng $$AB$$ là $$y = 2x + 1$$.
Thay toạ độ $$C(-1; -1)$$ vào $$y = 2x + 1$$: $$2 \cdot (-1) + 1 = -1 = y_C$$ (đúng).
Vậy $$C$$ thuộc đường thẳng $$AB$$, tức ba điểm $$A, B, C$$ thẳng hàng.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 6.** Hai đường thẳng $$d_1: y = x + 3$$ và $$d_2: y = -x + 3$$ có hệ số góc là $$1$$ và $$-1$$ (tích $$a_1 \cdot a_2 = -1$$).
a) Hãy tìm giao điểm của $$d_1$$ với $$Ox$$, $$d_2$$ với $$Ox$$ và giao điểm chung của hai đường thẳng trên $$Oy$$.
b) Tam giác tạo bởi ba điểm đó là tam giác gì? Từ đó em dự đoán gì về góc giữa hai đường thẳng có tích hệ số góc $$a_1 \cdot a_2 = -1$$?

<details markdown="1">
<summary>Đáp án</summary>

a) $$d_1$$ cắt $$Ox$$ tại $$A(-3; 0)$$; $$d_2$$ cắt $$Ox$$ tại $$B(3; 0)$$; cả hai cùng cắt $$Oy$$ tại $$C(0; 3)$$.
b) Ta có $$OA = OB = OC = 3$$. Vì $$CO$$ vừa là đường cao vừa là đường trung tuyến ứng với cạnh $$AB$$ và $$OC = \dfrac{1}{2}AB$$, nên tam giác $$ABC$$ **vuông cân tại $$C$$**.
Dự đoán (hoàn toàn chính xác ở bậc THPT): hai đường thẳng có tích hệ số góc $$a_1 \cdot a_2 = -1$$ thì **vuông góc** với nhau!

</details>

### Bậc 5: Khám phá mở rộng

**Bài 7 (Câu hỏi mở).** Một người mở quán trà sữa với chi phí cố định mỗi tháng là $$12$$ triệu đồng, chi phí nguyên liệu cho mỗi ly là $$12\,000$$ đồng, và giá bán mỗi ly là $$32\,000$$ đồng.
1. Hãy viết công thức hàm số biểu diễn tổng chi phí $$C(x)$$ và tổng doanh thu $$R(x)$$ theo số ly bán được $$x$$ trong tháng.
2. Vẽ phác thảo (hoặc dùng ứng dụng tương tác) để tìm số ly tối thiểu cần bán trong tháng để không bị lỗ, và giải thích ý nghĩa của hệ số góc trong hai hàm số này.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho ba đường thẳng $$d_1: y = 2x + 1$$, $$d_2: y = 2x - 3$$, $$d_3: y = -x + 1$$. Cặp đường thẳng nào song song với nhau, cặp nào cắt nhau?

<details markdown="1">
<summary>Đáp án</summary>

- $$d_1 \parallel d_2$$ (cùng $$a = 2$$ và $$1 \neq -3$$).
- $$d_3$$ cắt cả $$d_1$$ và $$d_2$$ (vì $$-1 \neq 2$$).

</details>

**Bài tập 2 (Thông hiểu).** Tìm toạ độ giao điểm của hai đường thẳng $$y = 2x - 1$$ và $$y = -x + 5$$.

<details markdown="1">
<summary>Đáp án</summary>

Hoành độ giao điểm là nghiệm của $$2x - 1 = -x + 5 \implies 3x = 6 \implies x = 2$$.
Thay $$x = 2$$ vào một trong hai phương trình: $$y = 2 \cdot 2 - 1 = 3$$.
Vậy giao điểm là $$I(2; 3)$$.

</details>

**Bài tập 3 (Vận dụng).** Tìm $$m$$ để hai đường thẳng $$y = (m + 1)x + 2$$ ($$m \neq -1$$) và $$y = 3x + m$$ song song với nhau.

<details markdown="1">
<summary>Đáp án</summary>

Để hai đường thẳng song song: $$\begin{cases} m + 1 = 3 \\ 2 \neq m \end{cases} \iff \begin{cases} m = 2 \\ m \neq 2 \end{cases}$$ (vô lí!).
Vậy **không có giá trị $$m$$ nào** để hai đường thẳng đó song song (khi $$m = 2$$, chúng trùng nhau!).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hệ số $$a$$ trong $$y = ax + b$$ ($$a \neq 0$$) là **hệ số góc** của đường thẳng: $$a > 0$$ ứng với góc nhọn (đường đi lên), $$a < 0$$ ứng với góc tù (đường đi xuống).
- Với hai đường thẳng $$y = ax + b$$ và $$y = a'x + b'$$ ($$a, a' \neq 0$$): **song song** $$\iff a = a', b \neq b'$$; **trùng nhau** $$\iff a = a', b = b'$$; **cắt nhau** $$\iff a \neq a'$$.
- Toạ độ giao điểm của hai đường thẳng cắt nhau tìm được bằng cách giải phương trình hoành độ giao điểm $$ax + b = a'x + b'$$.
</div>
