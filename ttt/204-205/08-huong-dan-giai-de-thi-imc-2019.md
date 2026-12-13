---
layout: ttt_article
title: "Hướng dẫn giải đề thi IMC 2019"
issue: "204-205"
order: 80
pages: "8–10"
section: "Nhìn ra thế giới"
author: "Võ Quốc Bá Cẩn (Trường Archimedes Academy, Q. Cầu Giấy, Hà Nội)"
---

*(Đề đăng trên TTT2 số 203)*

*Trong bài này, chúng tôi chỉ trình bày lời giải chi tiết cho phần II (điền đáp số) và phần III (tự luận).*

*Dưới đây là đáp án của phần I (trắc nghiệm).*

**1.** D; **2.** B; **3.** B; **4.** D; **5.** D; **6.** B; **7.** A; **8.** C.

*Dưới đây là lời giải chi tiết của phần II và phần III.*

## Câu 9

$$
\begin{aligned}
\sqrt{(n + 2)(n + 1)n(n - 1) + 1} &= \sqrt{(n^2 + n - 2)(n^2 + n) + 1} \\
&= \sqrt{(n^2 + n)^2 - 2(n^2 + n) + 1} = \sqrt{(n^2 + n - 1)^2} \\
&= \lvert n^2 + n - 1 \rvert.
\end{aligned}
$$

## Câu 10

Điều kiện: $$x \ne 1$$. Đặt $$a = \frac{2x + 5}{3}$$ và $$b = \frac{1 - x}{2}$$, phương trình đã cho trở thành

$$
a + \frac{1}{a} = b + \frac{1}{b} \Leftrightarrow a - b = \frac{1}{b} - \frac{1}{a} \Leftrightarrow a - b = \frac{a - b}{ab}.
$$

Từ đó ta có $$a = b$$ hoặc $$ab = 1$$.

- Nếu $$a = b$$, ta có

$$
\frac{2x + 5}{3} = \frac{1 - x}{2} \Leftrightarrow x = -1.
$$

- Nếu $$ab = 1$$, ta có

$$
\left(\frac{2x + 5}{3}\right)\left(\frac{1 - x}{2}\right) = 1 \Leftrightarrow (x + 1)(2x + 1) = 0 \Leftrightarrow x = -1;\ x = -\frac{1}{2}.
$$

Vậy phương trình đã cho có tập nghiệm là

$$
S = \left\{-1,\ -\frac{1}{2}\right\}.
$$

## Câu 11

Rõ ràng đường thẳng $$AB$$ không song song với trục hoành nên phương trình đường thẳng $$AB$$ có dạng $$y = ax + b$$. Do đường thẳng $$AB$$ đi qua hai điểm $$A(-1, 1)$$ và $$B(2, -3)$$ nên

$$
\begin{cases} -a + b = 1 \\ 2a + b = -3 \end{cases} \Rightarrow a = -\frac{4}{3},\ b = -\frac{1}{3}.
$$

Do đó đường thẳng $$AB$$ có phương trình là

$$
y = -\frac{4}{3}x - \frac{1}{3}.
$$

Gọi $$d$$ là đường thẳng cần tìm. Dựng tam giác đều $$ABC$$ sao cho $$C$$ nằm ở phía trên đường thẳng $$AB$$ (tức ta phải có $$y_C > -\frac{4}{3}x_C - \frac{1}{3}$$) thì $$C$$ thuộc $$d$$.

<figure class="ttt-figure"><img src="{{ '/public/ttt/204-205/figures/08-huong-dan-giai-de-thi-imc-2019-fig1.svg' | relative_url }}" alt="Tam giác đều ABC trên hệ trục tọa độ Oxy với A(-1,1), B(2,-3)" loading="lazy"><figcaption>Hình vẽ minh họa Câu 11: Tam giác đều \(ABC\) trên hệ trục tọa độ \(Oxy\).</figcaption></figure>

Do tam giác $$ABC$$ đều nên $$BC^2 = CA^2 = AB^2$$. Từ đó, ta có

$$
(x_C - 2)^2 + (y_C + 3)^2 = (x_C + 1)^2 + (y_C - 1)^2 = (2 + 1)^2 + (-3 - 1)^2 = 25.
$$

Vì $$(x_C - 2)^2 + (y_C + 3)^2 = (x_C + 1)^2 + (y_C - 1)^2$$ nên $$6x_C - 8y_C - 11 = 0$$, hay $$x_C = \frac{8y_C + 11}{6}$$.

Lại có $$(x_C + 1)^2 + (y_C - 1)^2 = 25$$ nên

$$
\left(\frac{8y_C + 11}{6} + 1\right)^2 + (y_C - 1)^2 = 25 \Leftrightarrow 100y_C^2 + 200y_C - 575 = 0.
$$

Giải phương trình này, ta được

$$
y_C = \frac{-2 + 3\sqrt{3}}{2} \quad \left(\text{tương ứng, } x_C = \frac{1 + 4\sqrt{3}}{2}\right)
$$

hoặc

$$
y_C = \frac{-2 - 3\sqrt{3}}{2} \quad \left(\text{tương ứng, } x_C = \frac{1 - 4\sqrt{3}}{2}\right).
$$

Đối chiếu với điều kiện $$y_C > -\frac{4}{3}x_C - \frac{1}{3}$$, ta tìm được tọa độ điểm $$C$$ là $$\left(\frac{1 + 4\sqrt{3}}{2},\ \frac{-2 + 3\sqrt{3}}{2}\right)$$.

Do $$B(2, -3)$$ và $$C\left(\frac{1 + 4\sqrt{3}}{2},\ \frac{-2 + 3\sqrt{3}}{2}\right)$$ thuộc $$d$$ nên $$d$$ không song song với trục tung. Từ đó, phương trình của $$d$$ có dạng $$y = mx + n$$ với $$(m, n)$$ là nghiệm của hệ phương trình

$$
\begin{cases} 2m + n = -3 \\ \dfrac{1 + 4\sqrt{3}}{2}m + n = \dfrac{-2 + 3\sqrt{3}}{2} \end{cases} \Leftrightarrow \begin{cases} m = \dfrac{48 + 25\sqrt{3}}{39} \\ n = -\dfrac{213 + 50\sqrt{3}}{39}. \end{cases}
$$

Vậy phương trình của đường thẳng $$d$$ cần tìm là

$$
y = \frac{48 + 25\sqrt{3}}{39}x - \frac{213 + 50\sqrt{3}}{39}.
$$

## Câu 12

Do phương trình đã cho luôn có nghiệm thực với mọi $$a$$ nên biệt thức $$\Delta'$$ của phương trình phải luôn không âm với mọi $$a$$, tức ta phải có $$a^2 + a - 2b \ge 0$$ với mọi $$a$$, hay

$$
\frac{a^2 + a}{2} \ge b,\ \forall a.
$$

Điều này xảy ra khi và chỉ khi $$b$$ nhỏ hơn hoặc bằng giá trị nhỏ nhất của biểu thức $$T = \frac{a^2 + a}{2}$$. Ta thấy

$$
T = \frac{a^2 + a}{2} = \frac{\left(a + \frac{1}{2}\right)^2 - \frac{1}{4}}{2} \ge \frac{-\frac{1}{4}}{2} = -\frac{1}{8}.
$$

Đẳng thức xảy ra khi $$a = -\frac{1}{2}$$ nên $$T_{\min} = -\frac{1}{8}$$.

Từ đó suy ra $$b \le -\frac{1}{8}$$.

## Câu 13

Giải thiết của bài toán có thể được viết lại thành $$(a - 5)^2 + (b - 12)^2 + (c - 13)^2 = 0$$.

Từ đó suy ra $$a = 5, b = 12, c = 13$$.

Vì $$5^2 + 12^2 = 13^2$$ nên tam giác $$ABC$$ vuông tại $$C$$, suy ra đường cao ứng với cạnh lớn nhất của tam giác $$ABC$$ chính là đường cao kẻ từ $$C$$. Gọi $$h_c$$ chính là độ dài đường cao đó.

Ta có $$S_{ABC} = \frac{1}{2}ch_c = \frac{1}{2}ab$$.

Suy ra $$h_c = \frac{ab}{c} = \frac{5 \cdot 12}{13} = \frac{60}{13}$$.

## Câu 14

Từ đồ thị, ta suy ra $$k < 0$$ và điểm $$A(2, 0)$$ thuộc đồ thị hàm số đã cho, nên $$2k + b = 0 \Leftrightarrow b = -2k$$.

Ta có $$k(x - 3) + b > 0 \Leftrightarrow k(x - 3) - 2k > 0 \Leftrightarrow k(x - 5) > 0 \Leftrightarrow x < 5$$ (do $$k < 0$$).

Vậy tập tất cả các số thực $$x$$ thỏa mãn yêu cầu đề bài là $$S = \{x \in \mathbb{R} \mid x < 5\}$$.

## Câu 15

Gọi $$O$$ là tâm của đường tròn đã cho. Kí hiệu các đỉnh của các hình vuông như hình vẽ bên dưới.

Gọi $$B$$ là trung điểm của $$AE$$ và $$C$$ là trung điểm của $$DF$$ thì $$O$$ thuộc đường thẳng $$BC$$.

<figure class="ttt-figure"><img src="{{ '/public/ttt/204-205/figures/08-huong-dan-giai-de-thi-imc-2019-fig2.svg' | relative_url }}" alt="Ba hình vuông bằng nhau nội tiếp trong đường tròn tâm O với các điểm A, B, C, D, E, F" loading="lazy"><figcaption>Hình vẽ minh họa Câu 15: Ba hình vuông nhỏ nội tiếp trong đường tròn tâm \(O\).</figcaption></figure>

Gọi $$x$$ là độ dài mỗi cạnh của các hình vuông nhỏ thì ta có $$AB = \frac{x}{2}$$ và $$CD = x$$. Áp dụng định lý Pythagoras trong các tam giác $$OAB$$ (vuông tại $$B$$) và $$OCD$$ (vuông tại $$C$$), ta có

$$
1 = OA^2 = AB^2 + BO^2 = \frac{x^2}{4} + BO^2,
$$

$$
1 = OD^2 = CD^2 + CO^2 = x^2 + CO^2.
$$

Nếu $$O$$ thuộc tia đối của tia $$CB$$ thì $$OB = 2x + OC$$ nên

$$
1 = \frac{x^2}{4} + OB^2 = \frac{x^2}{4} + (2x + OC)^2 \ge \frac{x^2}{4} + (2x)^2 + OC^2 > x^2 + OC^2 = 1 \text{ (mâu thuẫn)}.
$$

Nếu $$O$$ thuộc tia đối của tia $$BC$$ thì $$OC = 2x + OB$$ nên

$$
1 = x^2 + OC^2 = x^2 + (2x + OB)^2 > x^2 + OB^2 > \frac{x^2}{4} + OB^2 = 1 \text{ (mâu thuẫn)}.
$$

Do đó $$O$$ phải nằm giữa hai đầu đoạn thẳng $$BC$$. Đặt $$y = OC$$ ($$0 < y < 2x$$) thì $$OB = 2x - y$$. Ta thu được hệ phương trình

$$
\begin{cases} \dfrac{x^2}{4} + (2x - y)^2 = 1 \\ x^2 + y^2 = 1. \end{cases}
$$

Trừ hai phương trình theo vế, ta được

$$
\frac{1}{4}x(13x - 16y) = 0.
$$

Suy ra $$y = \frac{13}{16}x$$.

Thay vào phương trình $$x^2 + y^2 = 1$$, ta được

$$
x^2 + \left(\frac{13}{16}x\right)^2 = 1 \Leftrightarrow x = \frac{16\sqrt{17}}{85} \text{ (do } x > 0\text{)}.
$$

Vậy độ dài cạnh của mỗi hình vuông là $$\frac{16\sqrt{17}}{85}$$.

## Câu 16

Vì $$A$$ và $$C$$ đối xứng với nhau qua đường thẳng $$BD$$ nên $$PA = PC$$.

Suy ra $$PE + PC = PE + PA \ge AE$$.

<figure class="ttt-figure"><img src="{{ '/public/ttt/204-205/figures/08-huong-dan-giai-de-thi-imc-2019-fig3.svg' | relative_url }}" alt="Hình vuông ABCD, đường chéo BD, điểm E trên BC, điểm F trên tia AB sao cho EF song song BD" loading="lazy"><figcaption>Hình vẽ minh họa Câu 16: Điểm \(P_0\) là giao điểm của \(AE\) và \(BD\).</figcaption></figure>

Đẳng thức xảy ra khi và chỉ khi $$P$$ trùng với $$P_0$$ là giao điểm của $$AE$$ và $$BD$$.

Do đó tổng $$PE + PC$$ đạt giá trị nhỏ nhất khi và chỉ khi $$P$$ trùng với $$P_0$$.

Qua $$E$$ kẻ đường thẳng song song với $$BD$$ cắt $$AB$$ tại $$F$$ khi đó tam giác $$BEF$$ vuông cân tại $$B$$. Từ đó suy ra $$BE = BF = 2$$, $$AF = 7$$ và $$EF = 2\sqrt{2}$$. Áp dụng định lí Thales trong tam giác $$AEF$$ với $$P_0B \parallel EF$$, ta được

$$
\frac{P_0B}{EF} = \frac{AB}{AF} \Rightarrow P_0B = \frac{AB \cdot EF}{AF} = \frac{5 \cdot 2\sqrt{2}}{7} = \frac{10\sqrt{2}}{7}.
$$

Vậy khi $$PE + PC$$ nhỏ nhất thì $$PB = P_0B = \frac{10\sqrt{2}}{7}$$.

## Câu 17

**Trường hợp 1:** $$b < a$$.

<figure class="ttt-figure"><img src="{{ '/public/ttt/204-205/figures/08-huong-dan-giai-de-thi-imc-2019-fig4.svg' | relative_url }}" alt="Hình vuông ABCD và các điểm E, F, G, H trong trường hợp b nhỏ hơn a" loading="lazy"><figcaption>Hình vẽ minh họa Câu 17, Trường hợp 1: \(b &lt; a\).</figcaption></figure>

Đặt $$BG = x$$ thì $$AG = a - x$$. Do hai tam giác $$FAG$$ và $$FEH$$ bằng nhau nên $$EH = AG = a - x$$.

Mặt khác, do hai tam giác $$GBC$$ và $$HDC$$ bằng nhau nên $$DH = x$$.

Từ đó suy ra $$ED = a - 2x$$.

Vì $$AE + DE = AD$$ nên $$b + (a - 2x) = a$$, hay $$b = 2x$$. Như vậy, trong trường hợp này, ta có

$$
\frac{BG}{AE} = \frac{x}{b} = \frac{1}{2}.
$$

**Trường hợp 2:** $$a < b < 2a$$.

<figure class="ttt-figure"><img src="{{ '/public/ttt/204-205/figures/08-huong-dan-giai-de-thi-imc-2019-fig5.svg' | relative_url }}" alt="Hình vuông ABCD và các điểm E, F, G, H trong trường hợp a nhỏ hơn b nhỏ hơn 2a" loading="lazy"><figcaption>Hình vẽ minh họa Câu 17, Trường hợp 2: \(a &lt; b &lt; 2a\).</figcaption></figure>

Đặt $$BG = x$$ thì $$AG = a - x$$. Do hai tam giác $$FAG$$ và $$FEH$$ bằng nhau nên $$EH = AG = a - x$$.

Mặt khác, do hai tam giác $$GBC$$ và $$HDC$$ bằng nhau nên $$DH = x$$. Từ đó suy ra $$ED = 2x - a$$.

Vì $$AD + DE = AE$$ nên $$a + (2x - a) = b$$. Suy ra $$b = 2x$$. Như vậy, trong trường hợp này, ta cũng có $$\frac{BG}{AE} = \frac{x}{b} = \frac{1}{2}$$.

Tóm lại, trong cả hai trường hợp ta đều có

$$
\frac{BG}{AE} = \frac{1}{2}.
$$

## Câu 18

Ta có

$$
y = \frac{x + 1}{x^2 + 3} = \frac{1}{2} - \frac{(x - 1)^2}{2(x^2 + 3)} \le \frac{1}{2}.
$$

Đẳng thức xảy ra khi $$x = 1$$ nên $$a = \max y = \frac{1}{2}$$. Tương tự, ta cũng có

$$
y = \frac{x + 1}{x^2 + 3} = -\frac{1}{6} + \frac{(x + 3)^2}{6(x^2 + 3)} \ge -\frac{1}{6}.
$$

Đẳng thức xảy ra khi $$x = -3$$ nên $$b = \min y = -\frac{1}{6}$$.

Vậy $$a + b = \frac{1}{2} - \frac{1}{6} = \frac{1}{3}$$.
