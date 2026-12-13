---
layout: ttt_article
title: "Kì thi Toán và Khoa học Quốc tế 2018 (IMSO) — Lời giải đề thi môn Toán (Phần thi Trả lời ngắn)"
issue: "192-193"
section: "Nhìn ra thế giới"
author: "TS. Đỗ Đức Thành (GV. Trường liên cấp Tiểu học và THCS Ngôi Sao Hà Nội)"
pages: "11-14"
order: 110
---

*Sưu tầm và dịch: TS. Đỗ Đức Thành (GV. Trường liên cấp Tiểu học và THCS Ngôi Sao Hà Nội).*

*(Tiếp theo TTT2 số 191)*

**Câu 11.**

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/loi-giai-de-thi-imso-2018-tra-loi-ngan-fig1.svg" alt="Hình vẽ Câu 11 — Hai tam giác đều ABC và DEF giao nhau tạo thành lục giác có các cạnh a, b, c, d, e, f">
  <figcaption>Hình vẽ Câu 11: Hai tam giác đều \(ABC\) và \(DEF\) với các góc \(60^\circ\).</figcaption>
</figure>

Vì có 3 cặp các đoạn thẳng song song nên ta có các góc bằng $$60^\circ$$ như hình vẽ.

Từ hình vẽ ta có 6 tam giác đều và các hệ thức giữa các cạnh $$a, b, c, d, e, f$$ như sau:

$$a + b + c = AB = \frac{1}{3}P_{ABC}.$$

$$b + c + d = DE = \frac{1}{3}P_{DEF}.$$

$$c + d + e = BC = \frac{1}{3}P_{ABC}.$$

$$d + e + f = EF = \frac{1}{3}P_{DEF}.$$

$$e + f + a = AC = \frac{1}{3}P_{ABC}.$$

$$f + a + b = DF = \frac{1}{3}P_{DEF}.$$

$$\Rightarrow 3(a + b + c + d + e + f) = P_{ABC} + P_{DEF}$$

$$\Rightarrow (a + b + c + d + e + f) = \frac{P_{ABC} + P_{DEF}}{3} = \frac{930 + 744}{3} = \frac{1674}{3} = 558\text{ (cm)}.$$

**Câu 12.** Gọi $$x,\ x + 1,\ x + 2$$ lần lượt là số bi trong 3 hộp với $$x$$ chia hết cho 5, $$x + 1$$ chia hết cho 7 và $$x + 2$$ chia hết cho 9. Ta có

$$\begin{cases} x = 5a \\ x + 1 = 7b \\ x + 2 = 9c \end{cases} \Leftrightarrow x = 5a = -1 + 7b = -2 + 9c.$$

Từ đó ta có $$5a = -1 + 7b$$.

Áp dụng lí thuyết đồng dư ta có

$$5a \equiv -1 \pmod{7} \Leftrightarrow 5a \equiv 20 \pmod{7}$$

$$\Leftrightarrow a \equiv 4 \pmod{7} \Rightarrow a = 4 + 7m. \quad (1)$$

Với $$m$$ là một số nguyên bất kì.

Ta có $$5a = -2 + 9c$$.

Áp dụng lí thuyết đồng dư ta có

$$5a \equiv -2 \pmod{9} \Leftrightarrow 20 + 35m \equiv -2 \pmod{9}$$

$$\Leftrightarrow 35m \equiv -22 \pmod{9}$$

$$\Leftrightarrow m \equiv 22 \pmod{9}$$

$$\Leftrightarrow m \equiv 4 \pmod{9} \Rightarrow m = 4 + 9k. \quad (2)$$

Với $$k$$ là một số nguyên bất kì.

Thay $$m$$ từ (2) vào (1) ta được

$$a = 4 + 7(4 + 9k) \Leftrightarrow a = 32 + 63k$$

$$\Rightarrow x = 5a = 160 + 315k.$$

Vì $$x$$ là số tự nhiên nhỏ nhất nên $$k = 0$$.

Suy ra $$x = 160$$.

Do đó số bi trong 3 hộp lần lượt là 160, 161, 162.

Vậy tổng số viên bi nhỏ nhất trong 3 hộp là $$160 + 161 + 162 = 483$$.

**Câu 13.** Liệt kê một số số hạng đầu và số dư của chúng khi chia cho 8, ta có

| Số hạng | 1 | 1 | 1 | 3 | 5 | 9 | 17 | 31 |
|---|---|---|---|---|---|---|---|---|
| **Số dư** | 1 | 1 | 1 | 3 | 5 | 1 | 1 | 7 |
| **Số hạng** | 57 | 105 | 193 | 355 | 653 | 1201 | 2209 | 4063 |
| **Số dư** | 1 | 1 | 1 | 3 | 5 | 1 | 1 | 7 |

Ta thấy rằng số dư theo một quy luật đó là cứ sau 8 số hạng thì các số dư được lặp lại.

Ta có $$2018 = 252 \times 8 + 2$$.

Vậy số dư khi lấy số hạng thứ 2018 chia cho 8 là 1.

**Câu 14.** Gọi $$a$$ là số có 8 chữ số cần tìm.

Theo đề bài ta có $$a + 2$$ chia hết cho 7 và 11.

Mặt khác, $$\operatorname{BCNN}(7; 11) = 77$$ nên $$a + 2 = 77 \times k$$.

Ta thấy rằng giá trị lớn nhất của số có 8 chữ số có tính chất trên mà chia hết cho 77 là:

$$262207 \times 77 = 20189939.$$

Giờ ta đi tìm số có 8 chữ số chia hết cho 77 mà gần số 20189939 nhất sao cho

$$9939 - 77 \times m = \overline{MN30},$$

với $$m$$ có giá trị nhỏ nhất có thể và số bên vế phải có hai chữ số tận cùng là 30.

Thử $$m = 17$$ ta được $$9939 - 77 \times 17 = 8630$$.

Vậy giá trị lớn nhất của $$\overline{MN}$$ là 86.

**Câu 15.** Theo đề bài ta có thể kết luận rằng

$$2204 \times (I + O) + 2240 \times (M + S) = 60012.$$

Số 2240 kết thúc bằng một số 0 nên tích thứ hai của biểu thức trên có chữ số tận cùng là 0.

Do đó $$(I + O)$$ khi nhân với 2204 phải cho một số có chữ số tận cùng là 2 do kết quả bên vế phải có chữ số tận cùng là 2.

Vậy có 4 khả năng sau của $$(I + O)$$:

$$(I + O) \in \{3,\ 8,\ 13,\ 18\}.$$

Ta có bảng giá trị sau

| $$(I + O)$$ | 3 | 8 | 13 | 18 |
|---|---|---|---|---|
| $$(M + S)$$ | vô nghiệm | vô nghiệm | 14 | vô nghiệm |

Vậy tổng cần tìm là: $$I + M + S + O = 27$$.

**Câu 16.**

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/loi-giai-de-thi-imso-2018-tra-loi-ngan-fig2.svg" alt="Hình vẽ Câu 16 — Hình sao 7 đỉnh A, B, C, D, E, F, N với các điểm cắt P và M">
  <figcaption>Hình vẽ Câu 16: Các đỉnh \(A, B, C, D, E, F, N\) và các góc tại \(P, M\).</figcaption>
</figure>

Từ hình vẽ, ta có các hệ thức sau:

$$\widehat{D} + \widehat{E} = 180^\circ - \widehat{P_1} - \widehat{M_2};$$

$$\widehat{C} + \widehat{F} = 180^\circ - \widehat{M_1};$$

$$\widehat{A} + \widehat{B} + \widehat{N} = 180^\circ - \widehat{P_2}$$

$$\Rightarrow \widehat{D} + \widehat{E} + \widehat{C} + \widehat{F} + \widehat{A} + \widehat{B} + \widehat{N} = 3 \times 180^\circ - (\widehat{P_1} + \widehat{P_2}) - (\widehat{M_1} + \widehat{M_2}) = 3 \times 180^\circ - 180^\circ - 180^\circ = 180^\circ.$$

Vậy tổng số đo của các góc trên là $$180^\circ$$.

**Câu 17.** Ta điền các số như sau:

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/loi-giai-de-thi-imso-2018-tra-loi-ngan-fig3.svg" alt="Bảng 5x5 Câu 17 với ô tô đậm chứa số 1">
  <figcaption>Hình vẽ Câu 17: Bảng \(5 \times 5\) điền đầy đủ với ô tô đậm chứa số 1.</figcaption>
</figure>

Vậy số được điền vào ô được tô đậm là số 1.

**Câu 18.** Gọi $$n$$ là số điểm bên trong hình vuông. Bằng cách vẽ một số hình đầu tiên với $$n = 1, 2, 3, 4$$ ta được

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/loi-giai-de-thi-imso-2018-tra-loi-ngan-fig4.svg" alt="Chia hình vuông thành tam giác với n = 1, 2, 3, 4 điểm bên trong">
  <figcaption>Hình vẽ Câu 18: Số tam giác thu được khi \(n = 1, 2, 3, 4\).</figcaption>
</figure>

Từ trên ta có quy luật: Tổng các tam giác trong hình thứ $$n$$ tuân theo công thức $$2 \times (n + 1)$$.

Do đó tổng số tam giác ở hình thứ 2018 là $$2 \times (2018 + 1) = 4038$$ (tam giác).

**Câu 19.** Đầu tiên ta kí hiệu các số ở một số vị trí trong bảng như trong hình dưới đây.

Để ý thấy rằng trong các số từ 1 đến 9, chỉ có hai khả năng cho tích của $$a, b$$ và kết quả của phép tính trên $$c$$ như sau: $$2 \times 3 = 6$$; $$2 \times 4 = 8$$.

Hàng ngang ở giữa và cột dọc ngoài cùng bên phải có chung số $$b$$ nên $$b = 2$$. Giờ ta có hai khả năng như sau:

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/loi-giai-de-thi-imso-2018-tra-loi-ngan-fig5.svg" alt="Ba bảng ô chữ phép tính 5x5: Kí hiệu, Khả năng 1 và Khả năng 2">
  <figcaption>Hình vẽ Câu 19: Bảng kí hiệu và hai khả năng điền số.</figcaption>
</figure>

Với khả năng thứ nhất, ta không thể tìm được hai số có hiệu bằng 3 để điền vào hai dấu hỏi chấm trong hàng ngang đầu tiên. Vậy đáp án là khả năng 2.

**Câu 20.** Tổng các số trên các hàng, các cột phải lớn hơn 7 do có số 7 xuất hiện trong một ô trống.

Để thỏa mãn điều kiện trên, mỗi nghiệm chỉ chứa hai tổng cùng tính chẵn lẻ và hơn nhau 2 đơn vị. Ví dụ: 8 và 10, 9 và 11, 10 và 12, ...

- Với $$a = 1$$, $$a = 2$$ vô nghiệm.
- Với $$a = 3$$, ta có một nghiệm như hình dưới đây.
- Với $$a = 4$$, $$a = 5$$ vô nghiệm.
- Với $$a = 6$$, ta có một nghiệm như *Hình a*; $$a = 7$$, ta có nghiệm như *Hình b*.

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/loi-giai-de-thi-imso-2018-tra-loi-ngan-fig6.svg" alt="Ba bảng 3x3 nghiệm của Câu 20 ứng với a = 3, a = 6 (Hình a) và a = 7 (Hình b)">
  <figcaption>Hình vẽ Câu 20: Các nghiệm ứng với \(a = 3\), \(a = 6\) (Hình a) và \(a = 7\) (Hình b).</figcaption>
</figure>

Vậy tổng của các giá trị có thể của $$a$$ là $$7 + 3 + 6 = 16$$.

**Câu 21.** Ta có nghiệm như sau:

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/loi-giai-de-thi-imso-2018-tra-loi-ngan-fig7.svg" alt="Bảng 5x5 Câu 21 điền số kèm điều kiện 7+, 2-, 2-, lẻ">
  <figcaption>Hình vẽ Câu 21: Bảng số thỏa mãn các điều kiện đã cho.</figcaption>
</figure>

Vậy tổng $$I + M + S + O = 3 + 4 + 3 + 3 = 13$$.

**Câu 22.** Theo đầu bài, ta có phương trình sau

$$\frac{\overline{AMMM}}{\overline{MMMB}} = \frac{2}{5} \Leftrightarrow \frac{1000A + 111M}{1110M + B} = \frac{2}{5}$$

$$\Leftrightarrow 5000A + 555M = 2220M + 2B$$

$$\Leftrightarrow 5000A = 1665M + 2B.$$

Giờ ta thử các giá trị của $$A$$ để tìm giá trị của $$B$$ và $$M$$ (với $$A, B, M \le 9$$), ta có

| $$A$$ | 1 | 2 | 3 |
|---|---|---|---|
| $$M$$ | X | 6 | X |
| $$B$$ | X | 5 | X |

Tổng $$A + B + M = 2 + 5 + 6 = 13$$.

**Câu 23.** Ta có

$$-1 \times 2018 + 2 \times (2018 - 1) - 3 \times 2016 + 4 \times (2016 - 1) + \dots - 1003 \times 1016 + 1004 \times (1016 - 1)$$

$$= 2018 - 2 + 2016 - 4 + 2014 - 6 + \dots + 1016 - 1004$$

$$= 2016 + 2012 + 2008 + \dots + 12$$

$$= \frac{2016 + 12}{2} \times 502 = 509028.$$

Vậy chữ số tận cùng của biểu thức trên là 8.

**Câu 24.**

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/loi-giai-de-thi-imso-2018-tra-loi-ngan-fig8.svg" alt="Sơ đồ 8 ô lục giác A, B, C, D, E, F, G, H">
  <figcaption>Hình vẽ Câu 24: Sơ đồ 8 ô lục giác \(A, B, C, D, E, F, G, H\).</figcaption>
</figure>

**Khả năng 1.** Ô $$C$$ và ô $$D$$ có cùng màu.

Ta có 3 cách tô $$C$$ và $$D$$, các ô còn lại mỗi ô có 2 cách tô. Tổng cộng ta có $$3 \times 2 \times 2 \times 2 \times 2 \times 2 \times 2 = 192$$ cách.

**Khả năng 2.** Ô $$C$$ và $$D$$ khác màu.

Có 3 cách để tô $$C$$ và $$D$$, 1 cách tô $$B$$ và $$E$$, 4 ô còn lại mỗi ô có 2 cách tô.

Tổng cộng ta có $$3 \times 1 \times 2 \times 2 \times 2 \times 2 \times 2 = 96$$ cách tô. Vậy ta có tổng cộng 288 cách tô.

**Câu 25.** Kí hiệu tên của các hình tam giác như ở hình dưới.

Có 4 cách tô tam giác $$A$$, 3 cách tô tam giác $$B$$, 2 cách tô tam giác $$C$$ và 1 cách tô tam giác $$D$$. Vậy có tổng cộng 24 cách tô các tam giác $$A, B, C, D$$.

Tuy nhiên với mỗi cách tô như vậy ta luôn tìm được một cách trong số các cách còn lại một cách mà có thể thu được bằng cách quay toàn bộ hình lại $$180^\circ$$.

Ví dụ cách tô $$(R, B, G, Y)$$ có thể thu được bằng cách quay hình $$180^\circ$$ từ $$(Y, G, B, R)$$.

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/loi-giai-de-thi-imso-2018-tra-loi-ngan-fig9.svg" alt="Dải 4 tam giác A, B, C, D và hai cách tô màu đối xứng quay 180 độ">
  <figcaption>Hình vẽ Câu 25: Kí hiệu 4 tam giác \(A, B, C, D\) và ví dụ hai cách tô quay \(180^\circ\).</figcaption>
</figure>

Cuối cùng ta có tổng cộng $$24 : 2 = 12$$ cách để tô 4 tam giác trên.
