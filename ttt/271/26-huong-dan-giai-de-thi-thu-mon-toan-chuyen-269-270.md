---
layout: ttt_article
title: "Hướng dẫn giải Đề thi thử môn Toán chuyên (TTT2 số 269+270)"
issue: "271"
section: "Ôn thi vào lớp 10"
author: "Tòa soạn"
pages: "26"
order: 260
month: 10
year: 2025
lang: vi
permalink: /ttt/271/26-huong-dan-giai-de-thi-thu-mon-toan-chuyen-269-270/
---

*(Đề đăng trên TTT2 số 269+270)*

**Bài 1.**

1) Dễ chứng minh được từ $$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} = 0$$ ta có $$\frac{1}{a^3} + \frac{1}{b^3} + \frac{1}{c^3} = \frac{3}{abc}$$. Do đó

$$A = abc\left(\frac{1}{a^3} + \frac{1}{b^3} + \frac{1}{c^3}\right) = abc \cdot \frac{3}{abc} = 3.$$

2) Giả sử tồn tại ba số nguyên phân biệt $$a, b, c$$ sao cho $$P(a) = b$$, $$P(b) = c$$, $$P(c) = a$$. Khi đó ta có

$$
\begin{cases}
P(a) - P(b) \vdots a - b \\
P(b) - P(c) \vdots b - c \\
P(c) - P(a) \vdots c - a
\end{cases}
\quad \text{hay} \quad
\begin{cases}
b - c \vdots a - b \\
c - a \vdots b - c \\
a - b \vdots c - a
\end{cases}
$$

$$
\Rightarrow
\begin{cases}
\lvert b - c \rvert \ge \lvert a - b \rvert \\
\lvert c - a \rvert \ge \lvert b - c \rvert \\
\lvert a - b \rvert \ge \lvert c - a \rvert
\end{cases}
$$

$$\Rightarrow \lvert a - b \rvert \ge \lvert c - a \rvert \ge \lvert b - c \rvert \ge \lvert a - b \rvert$$

$$\Rightarrow \lvert a - b \rvert = \lvert c - a \rvert = \lvert b - c \rvert.$$

Không mất tính tổng quát, giả sử $$b$$ là số lớn nhất, thì từ $$\lvert a - b \rvert = \lvert b - c \rvert$$, suy ra $$b - a = b - c$$, dẫn đến $$a = c$$ (mâu thuẫn).

Vậy không tồn tại ba số nguyên phân biệt $$a, b, c$$ thỏa mãn đề bài.

**Bài 2.**

1) Dễ thấy nếu $$(x_0, y_0)$$ là một nghiệm của hệ thì $$(y_0, x_0)$$ cũng là một nghiệm của hệ. Nếu hệ có nghiệm duy nhất thì $$x_0 = y_0$$. Do đó ta có phương trình $$x^2 - 2x - m = 0$$, nên hệ có nghiệm duy nhất khi phương trình trên có nghiệm duy nhất hay $$\Delta' = 1 + m = 0 \Leftrightarrow m = -1$$.

Khi đó hệ có nghiệm duy nhất $$(x, y) = (1, 1)$$.

Vậy $$m = -1$$ thỏa mãn yêu cầu bài toán.

2) Số cách xếp $$10$$ bạn xếp thành một hàng dọc là $$10!$$.

Xem An và Bảo là “một bạn” thì số cách xếp $$9$$ “bạn” thành một hàng dọc là $$9!$$.

Đổi chỗ An và Bảo cho nhau được cách xếp $$10$$ bạn mà trong đó An và Bảo đứng cạnh nhau là $$2 \cdot 9!$$.

Vậy xác suất để trong đó nhất thiết hai bạn An và Bảo phải đứng cạnh nhau là

$$\frac{2 \cdot 9!}{10!} = \frac{1}{5}.$$

**Bài 3.**

a) Ta chứng minh nếu $$2^n + 1 \vdots n$$ thì $$2^{2^n + 1} + 1 \vdots 2^n + 1$$.

Thật vậy, do $$2^n + 1 \vdots n$$ và $$2^n + 1$$ lẻ nên $$n$$ lẻ, đặt $$2^n + 1 = nk$$ ($$k$$ là số nguyên lẻ). Khi đó ta có

$$2^{2^n + 1} + 1 = (2^n)^k + 1 \vdots 2^n + 1.$$

Với $$n = 1$$, $$n = 3$$ thỏa mãn tính chất trên nên $$n = 2^3 + 1 = 9$$, $$n = 2^9 + 1, \dots$$ cũng thỏa mãn. Từ đó ta có điều phải chứng minh.

2) Phương trình đã cho tương đương với $$x(x + 1) = y(y + 1)p^4$$, suy ra $$x(x + 1) \vdots p^4$$, dẫn đến $$x \vdots p^4$$ hoặc $$x + 1 \vdots p^4$$ do $$(x, x + 1) = 1$$.

TH1. $$x \vdots p^4$$, ta đặt $$x = p^4 k$$ ($$k$$ là số nguyên dương) thay vào phương trình ta được

$$p^4 k(p^4 k + 1) = p^4 y(y + 1)$$

$$\Leftrightarrow k(p^4 k + 1) = y(y + 1)$$

$$\Leftrightarrow (kp^2 - y)(kp^2 + y) = y - k.$$

- Nếu $$y = k$$ thì $$p = 1$$ không là số nguyên tố.
- Nếu $$y > k$$ thì $$y - k \ge kp^2 + y \Leftrightarrow k(1 + p^2) \le 0$$, vô lí.
- Nếu $$y < k$$ thì $$(kp^2 - y)(kp^2 + y) > 0 > y - k$$, vô lí.

TH2. $$x + 1 \vdots p^4$$ xét tương tự ta cũng suy ra điều vô lí.

Vậy phương trình đã cho không có nghiệm nguyên dương.

**Bài 4.**

<figure class="ttt-figure">
  <img src="/public/ttt/271/figures/cont-29-fig1.svg" alt="Hình vẽ minh họa Bài 4" />
  <figcaption>Hình vẽ Bài 4: Tam giác \(ABC\) nội tiếp đường tròn, tâm nội tiếp \(I\), tiếp tuyến \(TI\), các điểm \(D, P, Q, M, E, F, G, H, N, K\).</figcaption>
</figure>

a) Ta có

$$
\widehat{DIB} = \widehat{IAB} + \widehat{IBA} = \widehat{DBC} + \widehat{IBC} = \widehat{DBI}.
$$

Do đó tam giác $$DBI$$ cân tại $$D$$ nên $$DI = DB$$.

Kết hợp với $$DB = DC$$ ta được $$DI = DB = DC$$.

Suy ra $$D$$ là tâm đường tròn ngoại tiếp tam giác $$BCI$$, mà $$TI$$ vuông góc với $$ID$$ nên $$TI$$ là tiếp tuyến của đường tròn ngoại tiếp tam giác $$BCI$$.

b) Dễ thấy các tam giác $$DBP$$ và $$DQB$$ đồng dạng nên $$\dfrac{DB}{DP} = \dfrac{DQ}{DB}$$, dẫn đến $$\dfrac{DI}{DP} = \dfrac{DQ}{DI}$$, suy ra các tam giác $$DIP$$ và $$DQI$$ đồng dạng nên $$\widehat{DPI} = \widehat{DIQ} = 90^\circ$$. Do đó $$IP^2 = PD \cdot PQ$$.

Tứ giác $$BDCQ$$ nội tiếp có $$PD \cdot PQ = PB \cdot PC$$.

Từ đó suy ra $$IP^2 = PB \cdot PC$$.

c) Gọi $$G, H$$ theo thứ tự là giao điểm của $$EF$$ với $$BI, CI$$ và $$M$$ là tiếp điểm của $$(I)$$ với $$BC$$.

Ta có

$$
\widehat{BIC} = 90^\circ + \frac{\widehat{BAC}}{2} = \widehat{ANF} + \widehat{FAN} = \widehat{BFG},
$$

suy ra các tam giác $$BIC$$ và $$BFG$$ đồng dạng nên $$\dfrac{BC}{BG} = \dfrac{BI}{BF} = \dfrac{BI}{BM}$$, dẫn đến các tam giác $$BGC$$ và $$BMI$$ đồng dạng nên $$\widehat{BGC} = \widehat{BMI} = 90^\circ$$.

Chứng minh tương tự, ta có $$\widehat{BHC} = 90^\circ$$.

Từ đó suy ra tứ giác $$BCGH$$ nội tiếp đường tròn đường kính $$BC$$.

Gọi $$K$$ là giao điểm của tia $$BN$$ với đường tròn trên thì $$\widehat{BKC} = 90^\circ$$.

Ta có $$\widehat{BNC} = \widehat{NKC} + \widehat{NCK} = 90^\circ + \widehat{NCK} > 90^\circ$$ nên góc $$BNC$$ là góc tù.

**Bài 5.** Giả sử ở thời điểm $$n$$, các số có mặt trên bảng là $$a_1, a_2, \ldots, a_k$$ thế thì tổng các số là $$S_n = a_1 + a_2 + \ldots + a_k$$.

Ở thời điểm $$n + 1$$ ta xóa hai số $$a_i, a_j$$ và thay bởi số $$\lvert a_i - a_j \rvert$$ thì

$$
S_{n + 1} = S_n - (a_i + a_j) + \lvert a_i - a_j \rvert.
$$

Suy ra $$S_{n + 1}$$ và $$S_n$$ cùng tính chẵn lẻ vì $$a_i + a_j$$ và $$\lvert a_i - a_j \rvert$$ cùng tính chẵn lẻ.

Do đó mỗi lần thao tác thì tính chẵn lẻ của tổng các số có mặt trên bảng không đổi.

Lúc đầu tổng các số là $$1 + 2 + \ldots + 2025$$ là số lẻ nên cuối cùng $$m$$ lẻ, do đó $$m \ge 1$$.

Tiếp theo ta sẽ chứng minh rằng có thể thực hiện được các thao tác để $$m = 1$$.

Lượt thứ nhất xóa cặp số $$(2,\; 3)$$, lượt thứ hai xóa cặp số $$(4,\; 5)$$, ..., lượt thứ $$1012$$ xóa cặp số $$(2024,\; 2025)$$. Thế thì sau lượt thứ $$1012$$ trên bảng còn $$1013$$ số $$1$$. Bắt đầu từ đây chọn hai số $$1$$ từ trái qua phải rồi xóa ta sẽ thu được dãy số $$0, 0, \ldots, 0, 1$$. Cuối cùng cứ chọn $$2$$ số $$0$$ bất kì để xóa thì trên bảng còn lại hai số $$0, 1$$. Xóa bước cuối thì còn lại số $$1$$.

Vậy giá trị nhỏ nhất có thể của $$m$$ là $$1$$.
