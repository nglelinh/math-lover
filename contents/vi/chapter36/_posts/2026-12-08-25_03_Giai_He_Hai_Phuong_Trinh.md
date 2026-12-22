---
layout: post
title: "Giải hệ hai phương trình bậc nhất hai ẩn"
chapter: '36'
order: 3
lang: vi
categories:
- chapter36
lesson_type: required
excerpt: "Hai phương pháp giải đại số hệ hai phương trình bậc nhất hai ẩn: phương pháp thế và phương pháp cộng đại số."
---

Vẽ đồ thị giúp ta nhìn thấy giao điểm bằng mắt, nhưng khi nghiệm là phân số như $$\left(\dfrac{7}{11}; -\dfrac{3}{11}\right)$$ hoặc giao điểm nằm ngoài khung giấy vẽ thì việc đo đạc không thể chính xác tuyệt đối. Hai kĩ thuật đại số — **phương pháp thế** và **phương pháp cộng đại số** — sẽ khử bớt một ẩn để giải chính xác mọi hệ phương trình.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- giải hệ hai phương trình bậc nhất hai ẩn bằng **phương pháp thế**;
- giải hệ bằng **phương pháp cộng đại số** (cân bằng hệ số rồi cộng hoặc trừ từng vế);
- nhận biết nhanh trường hợp **vô nghiệm** ($$0x = c \neq 0$$) hoặc **vô số nghiệm** ($$0x = 0$$) trong quá trình giải, cũng như vận dụng đặt ẩn phụ cho một số hệ đơn giản.

</div>

## Bài toán mở đầu

Trong sách toán học cổ đại phương Đông *Cửu chương toán thuật* (biên soạn khoảng thế kỉ I), người xưa đã biết giải các bài toán có nhiều ẩn số bằng cách sắp xếp các hệ số thành bảng số trên bàn tính thẻ tre, rồi nhân thêm và trừ bớt các hàng cho nhau để làm biến mất dần từng ẩn một. Hàng nghìn năm sau, ý tưởng đó vẫn là nền tảng của đại số hiện đại — từ việc giải một hệ hai phương trình đơn giản trên giấy đến các thuật toán giải hàng triệu phương trình trong mô phỏng thời tiết hay đồ họa máy tính.

**Câu hỏi:** Bằng cách nào ta có thể "loại bỏ" một ẩn ra khỏi hệ hai phương trình để quy về phương trình bậc nhất một ẩn mà không làm thay đổi tập nghiệm của hệ?

## Trực giác và Khám phá

Mọi khó khăn của hệ hai phương trình nằm ở chỗ có tới **hai ẩn cùng lúc**. Cả hai phương pháp giải đại số đều dùng chung một chiến lược: **khử bớt một ẩn** theo hai cách tiếp cận tự nhiên:

- **Ý tưởng của phương pháp thế (Dùng phương trình này làm công thức cho phương trình kia):** Nếu một trong hai phương trình cho phép biểu diễn gọn một ẩn theo ẩn còn lại (chẳng hạn $$x = 2y + 1$$), ta có thể coi đó là "giấy ủy quyền" để thay thế toàn bộ $$x$$ ở phương trình còn lại bằng $$2y + 1$$. Ngay lập tức, phương trình thứ hai chỉ còn duy nhất ẩn $$y$$!
- **Ý tưởng của phương pháp cộng đại số (Cân bằng rồi triệt tiêu):** Hãy tưởng tượng hai phương trình như hai chiếc cân thăng bằng. Nếu nhân cả hai đĩa của một chiếc cân với cùng một số khác $$0$$, cân vẫn thăng bằng. Và nếu cộng (hoặc trừ) hai chiếc cân thăng bằng theo từng vế, ta vẫn được một đẳng thức đúng. Bằng cách nhân khéo léo để hệ số của một ẩn ở hai phương trình **đối nhau** (như $$+6y$$ và $$-6y$$) hoặc **bằng nhau** (như $$+6y$$ và $$+6y$$), khi cộng hoặc trừ hai vế, ẩn đó sẽ tự động triệt tiêu!

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">
**Quy trình 1 (Giải hệ bằng phương pháp thế).** Để giải hệ hai phương trình bậc nhất hai ẩn bằng phương pháp thế, ta thực hiện $$3$$ bước:

1. **Bước 1:** Từ một phương trình của hệ, biểu diễn một ẩn theo ẩn kia (ưu tiên chọn ẩn có hệ số bằng $$1$$ hoặc $$-1$$), rồi **thế** vào phương trình thứ hai để được một phương trình mới chỉ còn $$1$$ ẩn.
2. **Bước 2:** Giải phương trình $$1$$ ẩn vừa thu được.
3. **Bước 3:** Thay giá trị vừa tìm được vào biểu thức ở Bước 1 để tìm ẩn còn lại và kết luận nghiệm $$(x; y)$$.
</div>

<div class="textbook-statement" markdown="1">
**Quy trình 2 (Giải hệ bằng phương pháp cộng đại số).** Để giải hệ bằng phương pháp cộng đại số, ta thực hiện $$3$$ bước:

1. **Bước 1:** Nhân hai vế của mỗi phương trình với một số thích hợp (khác $$0$$, nếu cần) sao cho các hệ số của một ẩn nào đó trong hai phương trình **bằng nhau** hoặc **đối nhau**.
2. **Bước 2:** **Cộng** từng vế (nếu hệ số đối nhau) hoặc **trừ** từng vế (nếu hệ số bằng nhau) hai phương trình của hệ mới để khử mất ẩn đó, thu được phương trình $$1$$ ẩn.
3. **Bước 3:** Giải phương trình $$1$$ ẩn vừa nhận được rồi thay ngược vào một trong hai phương trình ban đầu để tìm ẩn còn lại.
</div>

<div class="textbook-theorem" markdown="1">
**Nhận biết số nghiệm trong quá trình giải đại số.** Khi biến đổi đưa hệ về phương trình $$1$$ ẩn dạng $$0x = c$$ (hoặc $$0y = c$$):

- Nếu $$c \neq 0$$ (ví dụ $$0x = 5$$, vô lí): hệ phương trình **vô nghiệm**.
- Nếu $$c = 0$$ (tức $$0x = 0$$, luôn đúng với mọi $$x \in \mathbb{R}$$): hệ phương trình có **vô số nghiệm**. Khi đó, tập nghiệm được viết dưới dạng tổng quát $$(x; y(x))$$ hoặc $$(x(y); y)$$ dựa vào một phương trình của hệ.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý về lỗi sai thường gặp.**

- **Thế ngược vào chính phương trình vừa rút:** Nếu bạn rút $$x = 2y + 1$$ từ phương trình (1) rồi lại thế vào chính phương trình (1), bạn sẽ nhận được $$0 = 0$$ và kết luận nhầm là hệ có vô số nghiệm! Bắt buộc phải thế vào **phương trình còn lại**.
- **Sai dấu khi trừ từng vế:** Khi trừ phương trình (1) cho phương trình (2), phải đổi dấu **tất cả** các hạng tử ở phương trình (2), kể cả vế phải (đặc biệt dễ sai với dấu trừ phía trước).
- **Nhân thiếu vế phải:** Khi nhân hai vế của một phương trình với một số $$k \neq 0$$ để cân bằng hệ số, đừng quên nhân $$k$$ vào cả hằng số ở vế phải.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Phương pháp thế).** Giải hệ phương trình: $$\begin{cases} x - 2y = 1 \\ 3x + y = 10. \end{cases}$$

- Từ phương trình (1), vì $$x$$ có hệ số $$1$$, ta rút $$x = 2y + 1$$.
- Thế $$x = 2y + 1$$ vào phương trình (2):
  $$3(2y + 1) + y = 10 \iff 6y + 3 + y = 10 \iff 7y = 7 \iff y = 1.$$
- Thay $$y = 1$$ vào $$x = 2y + 1$$: $$x = 2(1) + 1 = 3$$.
- Vậy hệ phương trình có nghiệm duy nhất $$(3; 1)$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Phương pháp cộng đại số).** Giải hệ phương trình: $$\begin{cases} 2x + 3y = 13 \\ 3x - 2y = 0. \end{cases}$$

- Ta chọn khử ẩn $$y$$. Bội chung nhỏ nhất của $$3$$ và $$2$$ là $$6$$. Nhân phương trình (1) với $$2$$ và phương trình (2) với $$3$$ để hệ số của $$y$$ là $$6$$ và $$-6$$ (đối nhau):
  $$\begin{cases} 4x + 6y = 26 \\ 9x - 6y = 0. \end{cases}$$
- Cộng từng vế hai phương trình:
  $$(4x + 9x) + (6y - 6y) = 26 + 0 \iff 13x = 26 \iff x = 2.$$
- Thay $$x = 2$$ vào phương trình (2) ban đầu: $$3(2) - 2y = 0 \iff 2y = 6 \iff y = 3$$.
- Vậy hệ phương trình có nghiệm duy nhất $$(2; 3)$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Hệ có nghiệm phân số và hệ vô nghiệm).** Giải các hệ phương trình sau:

a) $$\begin{cases} 3x + 4y = 5 \\ 2x - 3y = -2 \end{cases}$$ \qquad b) $$\begin{cases} 4x - 2y = 6 \\ -2x + y = 5. \end{cases}$$

- **Câu a:** Nhân phương trình (1) với $$3$$ và phương trình (2) với $$4$$ để hệ số của $$y$$ là $$12$$ và $$-12$$:
  $$\begin{cases} 9x + 12y = 15 \\ 8x - 12y = -8. \end{cases}$$
  Cộng từng vế: $$17x = 7 \implies x = \dfrac{7}{17}$$.
  Thay $$x = \dfrac{7}{17}$$ vào phương trình (1): $$3 \cdot \dfrac{7}{17} + 4y = 5 \implies 4y = 5 - \dfrac{21}{17} = \dfrac{64}{17} \implies y = \dfrac{16}{17}$$.
  Vậy hệ có nghiệm duy nhất $$\left(\dfrac{7}{17}; \dfrac{16}{17}\right)$$.
- **Câu b:** Nhân phương trình (2) với $$2$$:
  $$\begin{cases} 4x - 2y = 6 \\ -4x + 2y = 10. \end{cases}$$
  Cộng từng vế hai phương trình: $$0x + 0y = 16 \iff 0 = 16$$ (vô lí).
  Vậy hệ phương trình **vô nghiệm**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Đặt ẩn phụ đưa về hệ bậc nhất hai ẩn).** Giải hệ phương trình:

$$\begin{cases} \dfrac{2}{x - 1} + \dfrac{1}{y + 2} = 3 \\[4pt] \dfrac{4}{x - 1} - \dfrac{3}{y + 2} = 1. \end{cases}$$

- **ĐKXĐ:** $$x \neq 1$$ và $$y \neq -2$$.
- Đặt $$u = \dfrac{1}{x - 1}$$ và $$v = \dfrac{1}{y + 2}$$, hệ trở thành:
  $$\begin{cases} 2u + v = 3 \\ 4u - 3v = 1. \end{cases}$$
- Nhân phương trình thứ nhất với $$3$$ rồi cộng với phương trình thứ hai:
  $$\begin{cases} 6u + 3v = 9 \\ 4u - 3v = 1 \end{cases} \implies 10u = 10 \implies u = 1.$$
- Thay $$u = 1$$ vào $$2u + v = 3 \implies v = 1$$.
- Trả lại biến ban đầu:
  - $$\dfrac{1}{x - 1} = 1 \implies x - 1 = 1 \implies x = 2$$ (thỏa mãn $$x \neq 1$$).
  - $$\dfrac{1}{y + 2} = 1 \implies y + 2 = 1 \implies y = -1$$ (thỏa mãn $$y \neq -2$$).
- Vậy hệ phương trình có nghiệm duy nhất $$(2; -1)$$.
</div>

## Ứng dụng

Trong vật lí và kĩ thuật đo lường, chúng ta thường cần tìm mối liên hệ tuyến tính $$y = ax + b$$ đi qua hai mốc chuẩn đã biết:

**Quy đổi nhiệt độ giữa độ C và độ F:** Ở áp suất tiêu chuẩn, nước đóng băng ở $$0^\circ\text{C}$$ (tương ứng $$32^\circ\text{F}$$) và sôi ở $$100^\circ\text{C}$$ (tương ứng $$212^\circ\text{F}$$). Biết mối quan hệ giữa nhiệt độ độ F ($$y$$) và nhiệt độ độ C ($$x$$) là hàm số bậc nhất $$y = ax + b$$. Hãy xác định các hệ số $$a, b$$.

- Thay hai cặp giá trị $$(0; 32)$$ và $$(100; 212)$$ vào $$y = ax + b$$, ta được hệ:
  $$\begin{cases} 0 \cdot a + b = 32 \\ 100a + b = 212. \end{cases}$$
- Từ phương trình (1) có ngay $$b = 32$$. Thế vào phương trình (2): $$100a + 32 = 212 \iff 100a = 180 \iff a = 1{,}8$$ (tức $$\dfrac{9}{5}$$).
- Vậy công thức quy đổi chính xác là $$y = 1{,}8x + 32$$ (hay $$^\circ\text{F} = \dfrac{9}{5} \cdot {}^\circ\text{C} + 32$$).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa nghiệm hệ hai phương trình là giao điểm M(3; 1)]({{ site.baseurl }}/public/images/chapter36/ex_25_03_sys_intersect.svg)

**Câu 1.** Giải hệ phương trình sau bằng phương pháp thế: $$\begin{cases} 2x - y = 5 \\ 3x + 2y = 11. \end{cases}$$

<details markdown="1">
<summary>Đáp án</summary>

Từ phương trình (1): $$y = 2x - 5$$.
Thế vào (2): $$3x + 2(2x - 5) = 11 \iff 7x - 10 = 11 \iff 7x = 21 \iff x = 3$$.
Suy ra $$y = 2(3) - 5 = 1$$. Nghiệm duy nhất của hệ là $$(3; 1)$$.

</details>

**Câu 2.** Giải hệ phương trình sau bằng phương pháp cộng đại số: $$\begin{cases} 5x + 2y = 16 \\ 3x - 4y = -6. \end{cases}$$

<details markdown="1">
<summary>Đáp án</summary>

Nhân phương trình (1) với $$2$$: $$\begin{cases} 10x + 4y = 32 \\ 3x - 4y = -6. \end{cases}$$
Cộng từng vế: $$13x = 26 \implies x = 2$$.
Thay vào (1): $$5(2) + 2y = 16 \implies 2y = 6 \implies y = 3$$. Nghiệm của hệ là $$(2; 3)$$.

</details>

### Bậc 2: Hiểu khái niệm

**Câu 3.** Khi giải một hệ phương trình, bạn Minh biến đổi được hệ mới tương đương là $$\begin{cases} 2x - y = 4 \\ 0x + 0y = 0. \end{cases}$$ Hệ phương trình này có bao nhiêu nghiệm? Hãy viết công thức nghiệm tổng quát của hệ.

<details markdown="1">
<summary>Đáp án</summary>

Phương trình $$0x + 0y = 0$$ luôn đúng với mọi cặp số $$(x; y)$$, nên nghiệm của hệ chính là nghiệm của phương trình $$2x - y = 4$$. Vậy hệ có **vô số nghiệm**, công thức nghiệm tổng quát là $$(x; 2x - 4)$$ với $$x \in \mathbb{R}$$.

</details>

**Câu 4.** Với hệ phương trình $$\begin{cases} 7x - y = 12 \\ 4x + 5y = 29 \end{cases}$$, em chọn phương pháp thế hay phương pháp cộng đại số sẽ nhanh hơn? Giải thích lí do và tìm nghiệm của hệ.

<details markdown="1">
<summary>Đáp án</summary>

Phương pháp thế rất thuận tiện vì ẩn $$y$$ ở phương trình (1) có hệ số là $$-1$$, rút ngay được $$y = 7x - 12$$ mà không xuất hiện phân số.
Thế vào (2): $$4x + 5(7x - 12) = 29 \iff 39x = 89 \iff x = \dfrac{89}{39}$$, và $$y = 7 \cdot \dfrac{89}{39} - 12 = \dfrac{155}{39}$$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Câu 5.** Giải hệ phương trình bằng cách đặt ẩn phụ: $$\begin{cases} \dfrac{3}{x} + \dfrac{2}{y} = 4 \\[4pt] \dfrac{6}{x} - \dfrac{1}{y} = 3. \end{cases}$$

<details markdown="1">
<summary>Đáp án</summary>

ĐKXĐ: $$x \neq 0, y \neq 0$$. Đặt $$u = \dfrac{1}{x}, v = \dfrac{1}{y}$$, ta có: $$\begin{cases} 3u + 2v = 4 \\ 6u - v = 3. \end{cases}$$
Nhân phương trình (2) với $$2$$ rồi cộng với (1): $$15u = 10 \implies u = \dfrac{2}{3}$$.
Suy ra $$v = 6 \cdot \dfrac{2}{3} - 3 = 1$$.
Trả lại biến: $$x = \dfrac{1}{u} = \dfrac{3}{2}$$ và $$y = \dfrac{1}{v} = 1$$ (đều thỏa mãn ĐKXĐ). Nghiệm là $$\left(\dfrac{3}{2}; 1\right)$$.

</details>

**Câu 6.** Cho hệ phương trình $$\begin{cases} ax + by = c \\ a'x + b'y = c'. \end{cases}$$ Chứng minh rằng nếu $$ab' - a'b \neq 0$$ thì hệ luôn có nghiệm duy nhất được tính bởi công thức $$x = \dfrac{cb' - c'b}{ab' - a'b}$$ và $$y = \dfrac{ac' - a'c}{ab' - a'b}$$.

<details markdown="1">
<summary>Đáp án</summary>

Nhân phương trình (1) với $$b'$$ và phương trình (2) với $$b$$:
$$\begin{cases} ab'x + bb'y = cb' \\ a'bx + bb'y = c'b. \end{cases}$$
Trừ từng vế (1) cho (2): $$(ab' - a'b)x = cb' - c'b$$. Vì $$ab' - a'b \neq 0$$, ta chia hai vế được $$x = \dfrac{cb' - c'b}{ab' - a'b}$$.
Tương tự, nhân (1) với $$a'$$ và (2) với $$a$$ rồi trừ từng vế: $$(ab' - a'b)y = ac' - a'c \implies y = \dfrac{ac' - a'c}{ab' - a'b}$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Câu 7.** Bạn Lan giải hệ $$\begin{cases} 2x - y = 3 \\ 4x - 2y = 6 \end{cases}$$ như sau: *"Từ phương trình (1) rút $$y = 2x - 3$$. Thế vào phương trình (1) được $$2x - (2x - 3) = 3 \iff 3 = 3$$. Vậy hệ vô số nghiệm."* Dù kết quả cuối cùng ("vô số nghiệm") tình cờ đúng, lập luận của bạn Lan sai ở đâu? Hãy lấy một ví dụ cho thấy cách làm của bạn Lan sẽ dẫn đến kết quả sai.

<details markdown="1">
<summary>Đáp án</summary>

Bạn Lan đã thế biểu thức rút từ phương trình (1) vào **chính phương trình (1)** thay vì phương trình (2). Phép thế vào chính nó luôn cho ra $$3 = 3$$ bất kể phương trình (2) nói gì!
Ví dụ phản chứng: Với hệ vô nghiệm $$\begin{cases} 2x - y = 3 \\ 4x - 2y = 5 \end{cases}$$, nếu thế $$y = 2x - 3$$ vào chính (1) vẫn ra $$3 = 3$$, trong khi thế đúng vào phương trình (2) là $$4x - 2(2x - 3) = 5$$ sẽ ra $$6 = 5$$ (vô nghiệm).

</details>

**Câu 8.** So sánh phương pháp giải bằng **đồ thị** (ở bài trước) với phương pháp **cộng đại số**: trong tình huống nào thì đồ thị hữu ích hơn, và trong tình huống nào thì giải đại số là bắt buộc?

<details markdown="1">
<summary>Đáp án</summary>

- **Đồ thị** hữu ích khi cần cái nhìn trực quan nhanh về vị trí tương đối (cắt, song song, trùng) hoặc ước lượng khoảng nghiệm trên màn hình.
- **Giải đại số** (thế, cộng đại số) là bắt buộc khi cần giá trị nghiệm **chính xác tuyệt đối** (đặc biệt là nghiệm phân số, số thập phân dài) hoặc khi giải hệ có chứa tham số $$m$$.

</details>

### Bậc 5: Khám phá mở rộng

**Câu 9.** Ở Câu 6, biểu thức $$D = ab' - a'b$$ được gọi là **định thức** (determinant) cấp $$2$$ của hệ phương trình. Hãy thử tìm điều kiện của $$D$$ và các tử số $$D_x = cb' - c'b$$, $$D_y = ac' - a'c$$ để phân biệt nhanh trường hợp hệ vô nghiệm và hệ vô số nghiệm!

**Câu 10.** Hãy thử tự giải một hệ $$3$$ phương trình bậc nhất $$3$$ ẩn đơn giản bằng cách mở rộng phương pháp cộng đại số (khử $$z$$ trước để còn hệ $$2$$ ẩn $$x, y$$):
$$\begin{cases} x + y + z = 6 \\ x - y + z = 2 \\ 2x + y - z = 1. \end{cases}$$

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Giải hệ bằng phương pháp cộng đại số: $$\begin{cases} x + y = 7 \\ x - y = 3. \end{cases}$$

<details markdown="1">
<summary>Đáp án</summary>

Cộng từng vế: $$2x = 10 \implies x = 5$$. Suy ra $$y = 7 - 5 = 2$$. Nghiệm là $$(5; 2)$$.

</details>

**Bài tập 2 (Thông hiểu).** Giải hệ bằng phương pháp thế hoặc cộng: $$\begin{cases} 3x + 2y = 12 \\ 5x - 3y = 1. \end{cases}$$

<details markdown="1">
<summary>Đáp án</summary>

Nhân (1) với $$3$$, (2) với $$2$$: $$\begin{cases} 9x + 6y = 36 \\ 10x - 6y = 2 \end{cases} \implies 19x = 38 \implies x = 2$$.
Thay vào (1): $$6 + 2y = 12 \implies y = 3$$. Nghiệm của hệ là $$(2; 3)$$.

</details>

**Bài tập 3 (Vận dụng).** Tìm giá trị của $$a, b$$ để đường thẳng $$y = ax + b$$ đi qua hai điểm $$A(1; 4)$$ và $$B(-2; -5)$$.

<details markdown="1">
<summary>Đáp án</summary>

Thay toạ độ $$A$$ và $$B$$ vào $$y = ax + b$$: $$\begin{cases} a + b = 4 \\ -2a + b = -5. \end{cases}$$
Trừ từng vế (1) cho (2): $$3a = 9 \implies a = 3$$. Suy ra $$b = 4 - 3 = 1$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Phương pháp thế:** Rút một ẩn từ phương trình này thế vào phương trình **còn lại**; rất nhanh khi có ẩn mang hệ số $$1$$ hoặc $$-1$$.
- **Phương pháp cộng đại số:** Nhân cân bằng hệ số rồi cộng hoặc trừ từng vế để khử một ẩn.
- Khi khử ẩn thu được $$0x = c \neq 0 \implies$$ **vô nghiệm**; thu được $$0x = 0 \implies$$ **vô số nghiệm**.
- Trong khoá **Đại số tuyến tính**, phương pháp cộng đại số được tổng quát hoá thành phép khử Gauss cho hệ $$n$$ ẩn!
</div>
