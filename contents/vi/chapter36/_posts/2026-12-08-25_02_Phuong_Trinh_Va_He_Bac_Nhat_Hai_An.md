---
layout: post
title: "Phương trình và hệ hai phương trình bậc nhất hai ẩn"
chapter: '36'
order: 2
lang: vi
categories:
- chapter36
lesson_type: required
excerpt: "Khái niệm phương trình bậc nhất hai ẩn ax + by = c, tập nghiệm là đường thẳng và ý nghĩa hình học của hệ hai phương trình."
---

Một vé người lớn giá $$50\,000$$ đồng, vé trẻ em giá $$30\,000$$ đồng. Nếu tổng tiền bán vé thu được là $$4\,500\,000$$ đồng, ta có ngay một phương trình với hai ẩn số. Nhưng chỉ một phương trình như vậy lại có vô số cặp giá trị $$(x; y)$$ thỏa mãn — muốn xác định chính xác từng loại vé, ta cần ghép thêm một điều kiện nữa để tạo thành **hệ phương trình**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết **phương trình bậc nhất hai ẩn** $$ax + by = c$$ ($$a \neq 0$$ hoặc $$b \neq 0$$);
- kiểm tra một cặp số $$(x_0; y_0)$$ có phải là nghiệm của phương trình hoặc của **hệ hai phương trình** không;
- hiểu ý nghĩa hình học: tập nghiệm của mỗi phương trình là một đường thẳng, và nghiệm của hệ chính là **giao điểm** của hai đường thẳng.

</div>

## Bài toán mở đầu

Tại một rạp chiếu phim, giá vé người lớn là $$50\,000$$ đồng và giá vé trẻ em là $$30\,000$$ đồng. Kết thúc buổi chiếu tối, nhân viên thu ngân tổng kết doanh thu tiền vé là $$4\,500\,000$$ đồng. Gọi số vé người lớn là $$x$$ và số vé trẻ em là $$y$$ ($$x, y \in \mathbb{N}$$), ta viết được phương trình (theo đơn vị nghìn đồng):

$$50x + 30y = 4\,500 \quad \text{hay rút gọn thành} \quad 5x + 3y = 450.$$

Chỉ với phương trình này, ta có thể chọn $$x = 30, y = 100$$ hoặc $$x = 60, y = 50$$ — có rất nhiều phương án cùng cho tổng tiền $$4\,500\,000$$ đồng! Nhưng nếu người quản lí cho biết thêm tổng số vé đã bán trong buổi tối là $$110$$ vé (tức $$x + y = 110$$), lập tức chỉ còn duy nhất một cặp $$(x; y)$$ thỏa mãn cả hai điều kiện.

**Câu hỏi:** Tập nghiệm của một phương trình bậc nhất hai ẩn trông như thế nào trên mặt phẳng tọa độ, và vì sao việc ghép thêm phương trình thứ hai lại quyết định hệ có nghiệm duy nhất, vô nghiệm hay vô số nghiệm?

## Trực giác và Khám phá

Ở lớp 8, các em đã biết hàm số bậc nhất $$y = mx + n$$ có đồ thị là một đường thẳng trên mặt phẳng tọa độ $$Oxy$$. Thực chất, phương trình $$ax + by = c$$ cũng chỉ là một cách viết khác (dạng tổng quát) của đường thẳng đó: khi $$b \neq 0$$, ta rút được $$y = -\dfrac{a}{b}x + \dfrac{c}{b}$$; còn khi $$b = 0$$ (thì $$a \neq 0$$), ta có $$x = \dfrac{c}{a}$$, biểu diễn một đường thẳng thẳng đứng song song hoặc trùng với trục tung $$Oy$$.

Vì vậy:
- **Một phương trình bậc nhất hai ẩn** ứng với **một đường thẳng** (chứa vô số điểm).
- **Một hệ hai phương trình bậc nhất hai ẩn** ứng với **hai đường thẳng** cùng nằm trên mặt phẳng $$Oxy$$. Nghiệm chung của hệ chính là điểm nằm trên cả hai đường thẳng — tức là **giao điểm** của chúng!

Hãy chuyển qua lại giữa $$3$$ trường hợp (cắt nhau, song song, trùng nhau) và kéo thanh trượt trong hình minh hoạ tương tác dưới đây để quan sát nghiệm của hệ trên đồ thị:

{% include interactive-frame.html path="interactives/chapter36/linear-system-graph.html" title="Minh hoạ: Hệ hai phương trình bậc nhất hai ẩn" description="Quan sát giao điểm của hai đường thẳng ứng với nghiệm duy nhất, vô nghiệm và vô số nghiệm." height="450px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phương trình bậc nhất hai ẩn).** Phương trình bậc nhất hai ẩn $$x$$ và $$y$$ là phương trình có dạng:

$$ax + by = c,$$

trong đó $$a, b, c$$ là các số đã biết (gọi là hệ số) và **$$a \neq 0$$ hoặc $$b \neq 0$$**.

Nếu tại giá trị $$x = x_0$$ và $$y = y_0$$ ta có đẳng thức đúng $$ax_0 + by_0 = c$$ thì cặp số $$(x_0; y_0)$$ được gọi là một **nghiệm** của phương trình. Trên mặt phẳng tọa độ $$Oxy$$, tập hợp các điểm biểu diễn tất cả các nghiệm của phương trình $$ax + by = c$$ là một **đường thẳng**.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Hệ hai phương trình bậc nhất hai ẩn).** Cho hai phương trình bậc nhất hai ẩn $$ax + by = c$$ và $$a'x + b'y = c'$$. Khi đó ta có một **hệ hai phương trình bậc nhất hai ẩn**:

$$\begin{cases} ax + by = c \\ a'x + b'y = c'. \end{cases}$$

Cặp số $$(x_0; y_0)$$ được gọi là một **nghiệm của hệ phương trình** nếu nó đồng thời là nghiệm của **cả hai** phương trình trong hệ.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Số nghiệm của hệ và vị trí tương đối của hai đường thẳng).** Gọi $$d$$ và $$d'$$ lần lượt là hai đường thẳng biểu diễn tập nghiệm của hai phương trình $$ax + by = c$$ và $$a'x + b'y = c'$$. Số nghiệm của hệ tương ứng với vị trí tương đối giữa $$d$$ và $$d'$$ như sau:

| Vị trí tương đối của $$d$$ và $$d'$$ | Số giao điểm | Số nghiệm của hệ | Điều kiện hệ số (khi $$a', b', c' \neq 0$$) |
| :--- | :--- | :--- | :--- |
| $$d$$ và $$d'$$ **cắt nhau** | $$1$$ điểm | **Nghiệm duy nhất** | $$\dfrac{a}{a'} \neq \dfrac{b}{b'}$$ |
| $$d$$ và $$d'$$ **song song** | $$0$$ điểm | **Vô nghiệm** | $$\dfrac{a}{a'} = \dfrac{b}{b'} \neq \dfrac{c}{c'}$$ |
| $$d$$ và $$d'$$ **trùng nhau** | Vô số điểm | **Vô số nghiệm** | $$\dfrac{a}{a'} = \dfrac{b}{b'} = \dfrac{c}{c'}$$ |

</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý về lỗi sai thường gặp.**

- **Nhầm thứ tự cặp nghiệm:** Nghiệm của hệ là một cặp số có thứ tự $$(x_0; y_0)$$ viết theo thứ tự $$(x; y)$$. Chẳng hạn $$(2; 1)$$ nghĩa là $$x = 2, y = 1$$, hoàn toàn khác với $$(1; 2)$$.
- **Chỉ kiểm tra một phương trình:** Để khẳng định $$(x_0; y_0)$$ là nghiệm của hệ, bắt buộc phải thay vào **cả hai** phương trình và cả hai đều cho kết quả đúng. Chỉ cần sai một phương trình thì $$(x_0; y_0)$$ không phải nghiệm của hệ.
- **Quên điều kiện $$a \neq 0$$ hoặc $$b \neq 0$$:** Biểu thức $$0x + 0y = 5$$ hay $$0x + 0y = 0$$ **không phải** là phương trình bậc nhất hai ẩn.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Công thức nghiệm tổng quát và đường thẳng nghiệm).** Xét phương trình $$3x - y = 6$$.

- Đây là phương trình bậc nhất hai ẩn với $$a = 3, b = -1, c = 6$$.
- Rút $$y$$ theo $$x$$: $$y = 3x - 6$$. Do đó công thức nghiệm tổng quát là $$(x; 3x - 6)$$ với $$x \in \mathbb{R}$$ tùy ý.
- Cho hai giá trị cụ thể:
  - Khi $$x = 0 \implies y = -6$$, ta được nghiệm $$(0; -6)$$.
  - Khi $$x = 2 \implies y = 0$$, ta được nghiệm $$(2; 0)$$.
- Đường thẳng biểu diễn tập nghiệm của phương trình chính là đường thẳng đi qua hai điểm $$A(0; -6)$$ và $$B(2; 0)$$ trên mặt phẳng $$Oxy$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Kiểm tra nghiệm của hệ phương trình).** Trong hai cặp số $$(2; 1)$$ và $$(1; 2)$$, cặp nào là nghiệm của hệ $$\begin{cases} 3x - 2y = 4 \\ x + y = 3 \end{cases}$$?

- Thử cặp $$(2; 1)$$ (tức $$x = 2, y = 1$$):
  - Phương trình (1): $$3(2) - 2(1) = 6 - 2 = 4$$ (đúng).
  - Phương trình (2): $$2 + 1 = 3$$ (đúng).
  Suy ra **$$(2; 1)$$ là nghiệm của hệ**.
- Thử cặp $$(1; 2)$$ (tức $$x = 1, y = 2$$):
  - Phương trình (1): $$3(1) - 2(2) = 3 - 4 = -1 \neq 4$$ (sai).
  Dù $$(1; 2)$$ thỏa mãn phương trình (2) ($$1 + 2 = 3$$), nó vẫn **không phải là nghiệm của hệ**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Dự đoán số nghiệm qua vị trí tương đối).** Xác định số nghiệm của các hệ sau mà không cần giải chi tiết:

a) $$\begin{cases} x - 2y = 3 \\ 2x - 4y = 6 \end{cases}$$ \qquad b) $$\begin{cases} 2x + y = 5 \\ x - y = 1 \end{cases}$$ \qquad c) $$\begin{cases} 3x - y = 2 \\ 6x - 2y = 7 \end{cases}$$

- **Câu a:** Ta có $$\dfrac{1}{2} = \dfrac{-2}{-4} = \dfrac{3}{6} = \dfrac{1}{2}$$ (phương trình thứ hai thu được bằng cách nhân phương trình thứ nhất với $$2$$). Hai đường thẳng **trùng nhau**, nên hệ có **vô số nghiệm**.
- **Câu b:** Ta có $$\dfrac{2}{1} \neq \dfrac{1}{-1}$$ (hai đường thẳng có hệ số góc khác nhau: $$-2$$ và $$1$$). Hai đường thẳng **cắt nhau**, nên hệ có **nghiệm duy nhất**.
- **Câu c:** Ta có $$\dfrac{3}{6} = \dfrac{-1}{-2} \neq \dfrac{2}{7}$$. Hai đường thẳng **song song**, nên hệ **vô nghiệm**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tìm tham số khi biết trước nghiệm).** Tìm giá trị của $$m$$ để cặp số $$(2; -1)$$ là nghiệm của hệ phương trình $$\begin{cases} mx + y = 3 \\ 2x - my = 6. \end{cases}$$

- Vì $$(2; -1)$$ là nghiệm của hệ nên thay $$x = 2, y = -1$$ vào phương trình thứ nhất:
  $$m(2) + (-1) = 3 \iff 2m = 4 \iff m = 2.$$
- Thay $$m = 2$$, $$x = 2$$, $$y = -1$$ vào phương trình thứ hai để kiểm tra lại:
  $$2(2) - 2(-1) = 4 + 2 = 6\text{ (đúng)}.$$
- Vậy $$m = 2$$ là giá trị cần tìm.
</div>

## Ứng dụng

Quay lại bài toán bán vé rạp chiếu phim ở phần mở đầu: tổng doanh thu là $$5x + 3y = 450$$ (nghìn đồng) và tổng số vé là $$x + y = 110$$. Ta có hệ:

$$\begin{cases} 5x + 3y = 450 \\ x + y = 110. \end{cases}$$

Vì $$\dfrac{5}{1} \neq \dfrac{3}{1}$$, hai đường thẳng biểu diễn hai phương trình này cắt nhau tại một giao điểm duy nhất. Thử kiểm tra cặp $$(60; 50)$$:
- $$5(60) + 3(50) = 300 + 150 = 450$$ (đúng).
- $$60 + 50 = 110$$ (đúng).

Vậy buổi tối đó rạp đã bán đúng $$60$$ vé người lớn và $$50$$ vé trẻ em. Trong kinh tế học, giao điểm của đường **cung** và đường **cầu** (hay giao điểm của đường **doanh thu** và đường **chi phí** — tức *điểm hòa vốn*) cũng chính là biểu diễn hình học của nghiệm hệ hai phương trình bậc nhất hai ẩn!

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa đường thẳng nghiệm của phương trình x + 3y = 7]({{ site.baseurl }}/public/images/chapter36/ex_25_02_line_solutions.svg)

**Câu 1.** Viết công thức nghiệm tổng quát và tìm $$2$$ nghiệm nguyên cụ thể của phương trình $$x + 3y = 7$$.

<details markdown="1">
<summary>Đáp án</summary>

Từ $$x + 3y = 7 \implies x = 7 - 3y$$. Công thức nghiệm tổng quát: $$(7 - 3y; y)$$ với $$y \in \mathbb{R}$$.

Hai nghiệm nguyên cụ thể: chọn $$y = 1 \implies (4; 1)$$; chọn $$y = 2 \implies (1; 2)$$.

</details>

**Câu 2.** Kiểm tra xem cặp số $$(-1; 3)$$ có phải là nghiệm của hệ $$\begin{cases} 2x + y = 1 \\ x - 2y = -7 \end{cases}$$ hay không.

<details markdown="1">
<summary>Đáp án</summary>

Thay $$x = -1, y = 3$$:
- Phương trình (1): $$2(-1) + 3 = 1$$ (đúng).
- Phương trình (2): $$-1 - 2(3) = -7$$ (đúng).
Vậy $$(-1; 3)$$ là nghiệm của hệ.

</details>

### Bậc 2: Hiểu khái niệm

**Câu 3.** Trong các phương trình sau, phương trình nào là phương trình bậc nhất hai ẩn? Xác định các hệ số $$a, b, c$$:
a) $$0x + 4y = -8$$;
b) $$2x^2 - y = 3$$;
c) $$0x + 0y = 0$$.

<details markdown="1">
<summary>Đáp án</summary>

a) Là phương trình bậc nhất hai ẩn với $$a = 0, b = 4, c = -8$$ (vì $$b = 4 \neq 0$$). Đường thẳng biểu diễn là $$y = -2$$, song song với trục hoành $$Ox$$.

b) Không phải vì có $$x^2$$ (bậc hai).

c) Không phải vì $$a = 0$$ và $$b = 0$$ đồng thời.

</details>

**Câu 4.** Đường thẳng biểu diễn tập nghiệm của phương trình $$0x + 2y = 6$$ và phương trình $$3x + 0y = -9$$ cắt nhau tại điểm nào?

<details markdown="1">
<summary>Đáp án</summary>

Phương trình thứ nhất cho $$y = 3$$ (đường thẳng nằm ngang qua tung độ $$3$$). Phương trình thứ hai cho $$x = -3$$ (đường thẳng thẳng đứng qua hoành độ $$-3$$). Chúng vuông góc và cắt nhau tại điểm $$(-3; 3)$$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Câu 5.** Cho hệ phương trình $$\begin{cases} mx + 2y = 4 \\ 3x + 6y = 12. \end{cases}$$ Tìm giá trị của $$m$$ để hệ có vô số nghiệm.

<details markdown="1">
<summary>Đáp án</summary>

Để hai đường thẳng trùng nhau (hệ có vô số nghiệm), các hệ số tương ứng phải tỉ lệ:
$$\dfrac{m}{3} = \dfrac{2}{6} = \dfrac{4}{12} = \dfrac{1}{3} \implies m = 1.$$
Thử lại với $$m = 1$$: hệ trở thành $$x + 2y = 4$$ và $$3x + 6y = 12$$, hai phương trình hoàn toàn tương đương nên có vô số nghiệm.

</details>

**Câu 6.** Chứng tỏ rằng với mọi giá trị của tham số $$m$$, đường thẳng $$mx - y = 2m - 1$$ luôn đi qua một điểm cố định trên mặt phẳng $$Oxy$$.

<details markdown="1">
<summary>Đáp án</summary>

Viết lại phương trình dưới dạng nhóm theo $$m$$:
$$m(x - 2) - (y - 1) = 0.$$
Đẳng thức này đúng với mọi $$m \in \mathbb{R}$$ khi $$x - 2 = 0$$ và $$y - 1 = 0$$, tức là $$x = 2, y = 1$$. Vậy đường thẳng luôn đi qua điểm cố định $$I(2; 1)$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Câu 7.** Bạn Bình cho rằng: *"Hệ hai phương trình bậc nhất hai ẩn có thể có đúng $$2$$ nghiệm phân biệt nếu hai đường thẳng uốn cong cắt nhau $$2$$ lần."* Nhận xét của bạn Bình đúng hay sai? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Nhận xét của bạn Bình **sai**. Tập nghiệm của mỗi phương trình bậc nhất hai ẩn là một **đường thẳng** (không bao giờ uốn cong). Hai đường thẳng phân biệt trên mặt phẳng chỉ có thể cắt nhau tại tối đa $$1$$ điểm hoặc song song ($$0$$ điểm), hoặc trùng nhau (vô số điểm). Do đó, một hệ hai phương trình bậc nhất hai ẩn không bao giờ có đúng $$2$$ nghiệm.

</details>

**Câu 8.** So sánh tập nghiệm của hai hệ: Hệ (I) $$\begin{cases} x + y = 2 \\ 2x + 2y = 5 \end{cases}$$ và Hệ (II) $$\begin{cases} x + y = 2 \\ x - y = 0. \end{cases}$$ Tại sao chỉ thay đổi một số ở phương trình thứ hai lại làm số nghiệm nhảy từ $$0$$ lên $$1$$?

<details markdown="1">
<summary>Đáp án</summary>

Hệ (I) gồm hai đường thẳng song song ($$y = -x + 2$$ và $$y = -x + 2{,}5$$) nên vô nghiệm ($$0$$ nghiệm). Hệ (II) thay đổi hệ số góc của đường thẳng thứ hai từ $$-1$$ thành $$1$$, khiến hai đường thẳng không còn song song mà cắt nhau tại $$(1; 1)$$, nên có $$1$$ nghiệm duy nhất.

</details>

### Bậc 5: Khám phá mở rộng

**Câu 9.** Nếu mở rộng lên không gian $$3$$ chiều ($$Oxyz$$) với **hệ ba phương trình bậc nhất ba ẩn** (mỗi phương trình là một *mặt phẳng*), hãy dự đoán xem có những trường hợp vị trí tương đối nào khiến hệ vô nghiệm mặc dù không có cặp mặt phẳng nào song song với nhau? (Gợi ý: nghĩ về hình lăng trụ tam giác!).

**Câu 10.** Dùng công cụ minh họa tương tác ở trên, hãy thử đặt hai đường thẳng gần như song song (hệ số góc rất gần nhau nhưng khác nhau một chút). Khi thay đổi nhẹ hệ số $$c$$ của một đường thẳng, giao điểm dịch chuyển nhanh hay chậm? Điều này gợi ý gì về sai số khi đo đạc dữ liệu thực tế?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Trong các cặp số $$(2; 1)$$ và $$(1; 3)$$, cặp nào là nghiệm của hệ $$\begin{cases} 2x + y = 5 \\ x - y = 1 \end{cases}$$?

<details markdown="1">
<summary>Đáp án</summary>

Thay $$(2; 1)$$: $$2(2) + 1 = 5$$ (đúng) và $$2 - 1 = 1$$ (đúng) $$\implies$$ **$$(2; 1)$$ là nghiệm của hệ**.
Thay $$(1; 3)$$: $$2(1) + 3 = 5$$, nhưng $$1 - 3 = -2 \neq 1$$ $$\implies$$ không phải nghiệm.

</details>

**Bài tập 2 (Thông hiểu).** Viết công thức nghiệm tổng quát của phương trình $$2x - y = 4$$ và cho $$2$$ nghiệm cụ thể.

<details markdown="1">
<summary>Đáp án</summary>

Từ $$2x - y = 4 \implies y = 2x - 4$$. Công thức nghiệm tổng quát: $$(x; 2x - 4)$$ với $$x \in \mathbb{R}$$.
Hai nghiệm cụ thể: $$(0; -4)$$ và $$(2; 0)$$.

</details>

**Bài tập 3 (Vận dụng).** Dựa vào vị trí tương đối của hai đường thẳng, dự đoán số nghiệm của hệ $$\begin{cases} x + y = 3 \\ 2x + 2y = 5 \end{cases}$$.

<details markdown="1">
<summary>Đáp án</summary>

Hai đường thẳng lần lượt là $$y = -x + 3$$ và $$y = -x + 2{,}5$$. Chúng có cùng hệ số góc $$a = -1$$ nhưng khác tung độ gốc ($$3 \neq 2{,}5$$), nên **song song**. Vậy hệ **vô nghiệm**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Phương trình bậc nhất hai ẩn:** $$ax + by = c$$ ($$a \neq 0$$ hoặc $$b \neq 0$$) có tập nghiệm là một đường thẳng trên mặt phẳng $$Oxy$$.
- **Hệ hai phương trình bậc nhất hai ẩn:** Nghiệm là giao điểm của hai đường thẳng:
  - Hai đường thẳng **cắt nhau** $$\iff$$ hệ có **nghiệm duy nhất**.
  - Hai đường thẳng **song song** $$\iff$$ hệ **vô nghiệm**.
  - Hai đường thẳng **trùng nhau** $$\iff$$ hệ có **vô số nghiệm**.
</div>
