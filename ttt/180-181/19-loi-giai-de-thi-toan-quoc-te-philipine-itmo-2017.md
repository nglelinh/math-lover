---
layout: ttt_article
title: "Lời giải Đề thi Toán Quốc tế Philipine ITMO 2017"
issue: "180-181"
section: "Nhìn ra thế giới"
author: "Phùng Kim Dung, Cai Việt Long"
pages: "19–21"
order: 190
---

**ThS. PHÙNG KIM DUNG** *(GV. THPT Hà Nội - Amsterdam, Q. Cầu Giấy, Hà Nội)*  
**ThS. CAI VIỆT LONG** *(GV. THCS Ngô Sĩ Liên, Q. Hoàn Kiếm, Hà Nội)*  
*Sưu tầm, dịch và giới thiệu*  
*(Đề đăng trên TTT2 số 179)*

**1.** Nhìn vào cột hàng nghìn, dễ thấy $$A$$ chỉ có thể bằng $$0$$ hoặc $$9$$. Ta xét 2 trường hợp:

- **TH1.** $$A = 0$$. Từ phép cộng các số hàng chục, ta thấy $$H = 1$$ (vì $$H < 2$$ và $$H$$ khác $$0$$).

Do đó

$$O + O = \overline{HS} > 10 \Rightarrow O \ge 6 \text{ và } S \text{ là số chẵn}.$$

$$V + V = T < 10 \Rightarrow 2 \le V \le 4 \text{ và } T \text{ là số chẵn}.$$

$$D + D = M < 10 \Rightarrow 2 \le D \le 4 \text{ và } M \text{ là số chẵn}.$$

  - Nếu $$D = 2$$ thì $$M = 4$$, vì vậy $$V = 3$$. Từ đó ta có $$T = 6$$. Do $$S$$ chẵn nên $$S = 8$$. Từ đó $$O = 9$$. Ta có đáp án:

$$\begin{array}{cccccc} & 2 & 0 & 3 & 0 & 9 \\ \phantom{0}+ & 2 & 0 & 3 & 0 & 9 \\ \hline & 4 & 0 & 6 & 1 & 8 \end{array}$$

  - Nếu $$D = 3$$ thì $$M = 6$$.
    - Nếu $$V = 2$$ thì $$T = 4$$, vì vậy $$S = 8$$ (do $$S$$ chẵn). Từ đó $$O = 9$$. Ta có đáp án:

$$\begin{array}{cccccc} & 3 & 0 & 2 & 0 & 9 \\ \phantom{0}+ & 3 & 0 & 2 & 0 & 9 \\ \hline & 6 & 0 & 4 & 1 & 8 \end{array}$$

    - Nếu $$V = 4$$ thì $$T = 8$$, vì vậy $$S = 2$$ (do $$S$$ chẵn). Từ đó $$O = 1$$ hoặc $$O = 6 = M$$ (loại).
  - Nếu $$D = 4$$ thì $$M = 8$$, vì vậy $$V = 3$$ (nếu $$V = 2$$ thì $$T = 4$$). Từ đó, $$T = 6$$. Do $$S$$ chẵn nên $$S = 2$$, suy ra $$O = 1$$ hoặc $$O = 6 = T$$ (loại).

- **TH2.** $$A = 9$$. Từ phép cộng các số hàng chục, ta thấy $$H = 8$$.

Do đó

$$O + O = S < 8 \Rightarrow 1 \le O \le 3 \text{ và } S \text{ là số chẵn}.$$

$$V + V + 1 = \overline{1T} \ge 10 \Rightarrow 5 \le V \le 7,\ T \text{ là số lẻ}.$$

$$D + D + 1 = M < 9 \Rightarrow 1 \le D \le 3,\ M \text{ là số lẻ}.$$

  - Với $$V = 5$$ thì $$T = 1$$.
    - Nếu $$M = 3$$ thì $$D = 1 = T$$ (loại).
    - Nếu $$M = 7$$ thì $$D = 3$$, vì vậy $$O = 2$$. Từ đó $$S = 4$$. Ta có đáp án:

$$\begin{array}{cccccc} & 3 & 9 & 5 & 9 & 2 \\ \phantom{0}+ & 3 & 9 & 5 & 9 & 2 \\ \hline & 7 & 9 & 1 & 8 & 4 \end{array}$$

  - Với $$V = 6$$ thì $$T = 3$$.
    - Nếu $$O = 1$$ thì $$S = 2$$, do $$1 \le D \le 3$$ (loại).
    - Nếu $$O = 2$$ thì $$S = 4$$, vì vậy $$D = 1$$. Từ đó $$M = 3 = T$$ (loại).
  - Với $$V = 7$$ thì $$T = 5$$. Do $$M$$ lẻ nên $$M = 3$$. Từ đó $$D = 1,\ O = 2,\ S = 4$$. Ta có đáp án:

$$\begin{array}{cccccc} & 1 & 9 & 7 & 9 & 2 \\ \phantom{0}+ & 1 & 9 & 7 & 9 & 2 \\ \hline & 3 & 9 & 5 & 8 & 4 \end{array}$$

Tóm lại, có bốn giá trị có thể của $$T$$ là $$6, 4, 1$$ và $$5$$. Tổng của chúng là $$16$$.

**2.**

<figure class="ttt-figure">
  <img src="/public/ttt/180-181/figures/loi-giai-de-thi-toan-quoc-te-philipine-itmo-2017-fig1.svg" alt="Tứ giác ABCD với DE vuông góc AB và DF vuông góc BC tạo thành hình vuông BEDF">
  <figcaption>Hình vẽ minh họa Bài 2.</figcaption>
</figure>

Từ $$D$$ hạ $$DE \perp AB,\ DF \perp BC$$. Dễ thấy $$BEDF$$ là hình chữ nhật.

Do đó $$\widehat{ADE} = \widehat{CDF}$$ (hai góc có cạnh tương ứng vuông góc).

Ta có $$\triangle ADE = \triangle CDF$$ (cạnh huyền - góc nhọn).

Do đó $$DE = DF$$, từ đó $$BEDF$$ là hình vuông.

Suy ra $$S_{ABCD} = S_{BEDF} = DE^2 = 196\text{ (cm}^2\text{)}$$.

Vì vậy $$DE = 14\text{ (cm)}$$.

**3.** Có nhiều cách để nối các hộp thỏa mãn điều kiện bài toán. Ví dụ một cách như sau:

<figure class="ttt-figure">
  <img src="/public/ttt/180-181/figures/loi-giai-de-thi-toan-quoc-te-philipine-itmo-2017-fig2.svg" alt="Cách nối không cắt nhau giữa các ô I, T, M, O ở hàng trên với O, M, T, I ở hàng dưới">
  <figcaption>Một cách nối các hộp \(I, T, M, O\) không cắt nhau.</figcaption>
</figure>

**4.** Ta có

$$\frac{M}{N} = \frac{1}{a} + \frac{1}{b + \dfrac{1}{c}} + \frac{1}{d + \dfrac{1}{e + \dfrac{1}{f}}} = \frac{1}{a} + \frac{c}{bc + 1} + \frac{ef + 1}{def + d + f}.$$

Từ đẳng thức trên ta thấy phân số thứ hai và phân số thứ ba của vế phải nhỏ hơn $$1$$ nên ta chọn $$a = 1$$. Để phân số $$\dfrac{c}{bc + 1}$$ lớn nhất thì ta chọn $$c = 9$$ và $$b = 2$$. Để phân số $$\dfrac{ef + 1}{def + d + f}$$ lớn nhất thì ta chọn $$d = 3,\ e = 7$$ và $$f = 8$$.

Do đó ta có

$$\frac{1}{a} + \frac{c}{bc + 1} + \frac{ef + 1}{def + d + f} = 1 + \frac{9}{2 \cdot 9 + 1} + \frac{7 \cdot 8 + 1}{3 \cdot 7 \cdot 8 + 3 + 8}$$

$$= 1 + \frac{9}{19} + \frac{57}{179} = \frac{3401 + 1611 + 1083}{3401} = \frac{6095}{3401}.$$

Vậy $$M - N = 6095 - 3401 = 2694$$.

**5.** Ta chia như sau:

<figure class="ttt-figure">
  <img src="/public/ttt/180-181/figures/loi-giai-de-thi-toan-quoc-te-philipine-itmo-2017-fig3.svg" alt="Ba cách chia bảng 7x7 thành các miền đối xứng tâm qua các chấm đen">
  <figcaption>Ba cách chia bảng \(7 \times 7\) ở Bài 5.</figcaption>
</figure>

**6.**

$$\begin{array}{ccccc} & & \text{A} & \text{B} & \text{C} \\ \phantom{0}+ & & \text{B} & \text{C} & \text{D} \\ & & \text{C} & \text{D} & \text{E} \\ \hline & 2 & 0 & 1 & 7 \end{array}$$

- Để $$\overline{ABCDE}$$ lớn nhất thì $$A = 9 > B = 8$$.
  - Nếu $$C = 1$$ thì $$A + B + C = 18$$, do đó phép cộng ở cột hàng chục có nhớ $$2$$: (loại vì $$D \le 7 \Rightarrow B + C + D \le 16$$).
  - Nếu $$C \ge 3$$ thì phép cộng ở cột hàng chục có nhớ sang hàng trăm, mà $$A + B + C \ge 20$$ (loại).

Vậy $$C = 2$$. Từ đó $$D + \overline{DE} = 15$$. Vì vậy, $$D = 1 < E = 4$$.

Vậy số $$\overline{ABCDE}$$ lớn nhất là $$98214$$.

- Để $$\overline{ABCDE}$$ bé nhất thì $$A = 1$$.

Ta lại có $$A + B + C + 2 \ge 20$$ (do phép cộng ở cột hàng chục nhớ tối đa là $$2$$).

Suy ra $$B + C \ge 17$$.

Để $$\overline{ABCDE}$$ bé nhất thì $$B = 8 < C = 9$$.

Rút gọn phép cộng ta được $$D + \overline{DE} = 38$$.

Từ đây ta có $$D = 3,\ E = 5$$.

Vậy số $$\overline{ABCDE}$$ bé nhất là $$18935$$.

Hiệu giữa 2 giá trị lớn nhất và bé nhất của $$\overline{ABCDE}$$ là $$98214 - 18935 = 79279$$.

**7.** Có tổng cộng $$4$$ bảng con $$2 \times 2$$ khác nhau. Tổng số đồng xu trên mỗi bảng con này là các số nguyên tố khác nhau. Vì dãy các số nguyên tố là $$2, 3, 5, 7, \dots$$ số đồng xu trên bảng con $$2 \times 2$$ có nhiều đồng xu nhất lớn hơn hoặc bằng $$7$$. Do đó số đồng xu trên bảng $$3 \times 3$$ lớn hơn hoặc bằng $$7$$. Có cách thả $$7$$ đồng xu thỏa mãn như sau:

| 0 | 0 | 0 |
| :---: | :---: | :---: |
| 0 | 2 | 1 |
| 0 | 3 | 1 |

**8.**

<figure class="ttt-figure">
  <img src="/public/ttt/180-181/figures/loi-giai-de-thi-toan-quoc-te-philipine-itmo-2017-fig4.svg" alt="Tam giác ABC với các điểm D trên BC, E trên AC và F trên AB">
  <figcaption>Hình vẽ minh họa Bài 8.</figcaption>
</figure>

Đặt $$\dfrac{AF}{AB} = x$$ thì $$\dfrac{BF}{AB} = 1 - x$$, do đó ta có

$$\frac{S_{CDE}}{S_{ABC}} = \frac{CD}{CB} \cdot \frac{CE}{CA} = \frac{1}{5};$$

$$\frac{S_{AEF}}{S_{ABC}} = \frac{AF}{AB} \cdot \frac{AE}{AC} = \frac{3x}{5};$$

$$\frac{S_{BDF}}{S_{ABC}} = \frac{BF}{BA} \cdot \frac{BD}{BC} = \frac{1 - x}{2}.$$

Từ giả thiết, ta có

$$S_{DEF} = 3S_{BFD} \Rightarrow \frac{S_{DEF}}{S_{ABC}} = \frac{3(1 - x)}{2}.$$

Vì $$S_{ABC} = S_{CDE} + S_{AEF} + S_{BDF} + S_{DEF}$$ nên ta có phương trình

$$\frac{1}{5} + \frac{3x}{5} + \frac{1 - x}{2} + \frac{3(1 - x)}{2} = 1.$$

Giải phương trình trên ta được $$x = \dfrac{6}{7}$$.

Từ đây suy ra $$\dfrac{AF}{FB} = 6$$.

**9.** Ngoài ví dụ của đề bài còn có một số bộ số thỏa mãn như sau:

$$18 \times 297 = 5346;\qquad 27 \times 198 = 5346;\qquad 28 \times 157 = 4396;$$

$$39 \times 186 = 7254;\qquad 48 \times 159 = 7632;\qquad 42 \times 138 = 5796.$$

**10.**

<figure class="ttt-figure">
  <img src="/public/ttt/180-181/figures/loi-giai-de-thi-toan-quoc-te-philipine-itmo-2017-fig5.svg" alt="Bản đồ 7 miền RU, SRB, MK, BG, BS, GR, TR trong Bài 10">
  <figcaption>Bản đồ 7 miền trong Bài 10.</figcaption>
</figure>

Do SRB, RU, BG là 3 miền kề nhau đôi một, nên mỗi miền được tô bởi một màu khác nhau, ta có $$4 \times 3 \times 2 = 24$$ cách để tô màu 3 miền này. Giả sử BG tô màu $$a$$, RU tô màu $$b$$, SRB tô màu $$c$$ (có 4 màu là $$a, b, c, d$$). Suy ra MK chỉ được tô bởi 2 màu $$b$$ hoặc $$d$$. Ta có bảng sau:

| MK | GR | TR | BS |
| :---: | :---: | :---: | :---: |
| $$b$$ | $$c$$ | $$b$$ | $$c$$ |
| $$b$$ | $$c$$ | $$b$$ | $$d$$ |
| $$b$$ | $$c$$ | $$d$$ | $$c$$ |
| $$b$$ | $$d$$ | $$b$$ | $$c$$ |
| $$b$$ | $$d$$ | $$b$$ | $$d$$ |
| $$b$$ | $$d$$ | $$c$$ | $$d$$ |
| $$d$$ | $$b$$ | $$c$$ | $$d$$ |
| $$d$$ | $$b$$ | $$d$$ | $$c$$ |
| $$d$$ | $$c$$ | $$b$$ | $$c$$ |
| $$d$$ | $$c$$ | $$b$$ | $$d$$ |
| $$d$$ | $$c$$ | $$d$$ | $$c$$ |

Có $$11$$ cách để tô các miền MK, GR, TR, BS như trên. Do đó, có tổng cộng $$24 \times 11 = 264$$ cách.
