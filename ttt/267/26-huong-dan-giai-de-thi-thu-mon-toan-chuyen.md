---
layout: ttt_article
title: "Hướng dẫn giải Đề thi thử môn Toán chuyên"
issue: "267"
section: "Hướng dẫn giải"
author: "Trần Thanh Tra (Trường THCS Chu Văn An, Ngô Quyền, Hải Phòng)"
pages: "26-28"
order: 260
permalink: /ttt/267/26-huong-dan-giai-de-thi-thu-mon-toan-chuyen/
---

*(Đề đăng trên TTT2 số 266)*

*TRẦN THANH TRA (Trường THCS Chu Văn An, Ngô Quyền, Hải Phòng)*

**Bài 1.**

1) Gọi 4 lá thư lần lượt là $$A, B, C, D$$ và 4 phong bì thư có địa chỉ đúng với các lá thư trên lần lượt là $$1, 2, 3, 4$$.

Số phần tử không gian mẫu là $$n(\Omega) = 4! = 24$$.

Gọi $$X$$ là biến cố “có ít nhất một lá thư bỏ đúng địa chỉ”.

- Có 1 khả năng cả 4 lá thư đều bỏ đúng địa chỉ, đó là: A1–B2–C3–D4.
- Có 6 khả năng chỉ 2 lá thư bỏ đúng địa chỉ, đó là: A1–B2–C4–D3; A1–B4–C3–D2; A1–B3–C2–D4; A2–B1–C3–D4; A3–B2–C1–D4; A4–B2–C3–D1.
- Có 8 khả năng chỉ 1 lá thư bỏ đúng địa chỉ, đó là: A1–B3–C4–D2; A1–B4–C2–D3; A3–B2–C4–D1; A4–B2–C1–D3; A2–B4–C3–D1; A4–B1–C3–D2; A2–B3–C1–D4; A3–B1–C2–D4.

Vậy số phần tử của biến cố $$X$$ là $$n(X) = 1 + 6 + 8 = 15$$.

Xác suất cần tìm là $$P(X) = \dfrac{n(X)}{n(\Omega)} = \dfrac{15}{24} \approx 0{,}63$$.

2) Do $$BH = 1{,}5\text{ (m)}$$ nên điểm $$B(1{,}5;\; y_B)$$ thuộc Parabol $$y = -\dfrac{3}{2}x^2$$, suy ra

$$
y_B = -\frac{3}{2} \cdot 1{,}5^2 = -3{,}375.
$$

Chiều cao từ $$O$$ đến mặt đất là $$\lvert y_B \rvert = \lvert -3{,}375 \rvert \approx 3{,}38$$.

**Bài 2.**

1) Điều kiện xác định: $$\dfrac{1}{2} \le xy \le \sqrt{2}$$.

Từ $$x(y + 1) + y = 3$$ ta có $$x + y = 3 - xy$$.

Thế vào phương trình thứ hai của hệ ta được

$$
\begin{aligned}
&\sqrt{2xy - 1} + \sqrt{2 - x^2 y^2} = 2 \\
&\Leftrightarrow 4 - 2\sqrt{2xy - 1} - 2\sqrt{2 - x^2 y^2} = 0 \\
&\Leftrightarrow 2xy - 1 - 2\sqrt{2xy - 1} + 1 + 2 - x^2 y^2 \\
&\quad - 2\sqrt{2 - x^2 y^2} + 1 + x^2 y^2 - 2xy + 1 = 0 \\
&\Leftrightarrow (\sqrt{2xy - 1} - 1)^2 + (\sqrt{2 - x^2 y^2} - 1)^2 + (xy - 1)^2 = 0 \\
&\Leftrightarrow \sqrt{2xy - 1} = \sqrt{2 - x^2 y^2} = xy = 1.
\end{aligned}
$$

Từ đó ta có

$$
\left\{
\begin{aligned}
&x + y = 2 \\
&xy = 1
\end{aligned}
\right. \Leftrightarrow x = y = 1 \quad (\text{thoả mãn điều kiện}).
$$

Vậy hệ phương trình có nghiệm duy nhất $$(x,\; y) = (1,\; 1)$$.

2) Điều kiện xác định: $$x \ge 1$$.

Phương trình đã cho được viết lại thành

$$
\begin{aligned}
&x^2 + 2x\sqrt{x - 1} + x - 1 - 2(x + \sqrt{x - 1}) - 3 = 0 \\
&\Leftrightarrow (x + \sqrt{x - 1})^2 - 2(x + \sqrt{x - 1}) - 3 = 0 \\
&\Leftrightarrow (x + \sqrt{x - 1} + 1)(x + \sqrt{x - 1} - 3) = 0 \\
&\Leftrightarrow x + \sqrt{x - 1} = 3 \Leftrightarrow \sqrt{x - 1} = 3 - x \\
&\Leftrightarrow \left\{
\begin{aligned}
&1 \le x \le 3 \\
&x - 1 = 9 - 6x + x^2
\end{aligned}
\right. \Leftrightarrow x = 2.
\end{aligned}
$$

Vậy phương trình có nghiệm $$x = 2$$.

**Bài 3.**

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/26-huong-dan-giai-de-thi-thu-mon-toan-chuyen-fig1.svg" alt="Hình vẽ minh họa Bài 3 Đề thi thử môn Toán chuyên" />
  <figcaption>Hình vẽ Bài 3: Đường tròn \((O)\) ngoại tiếp tam giác \(ABC\) cùng các đường cao, trực tâm \(H\) và các đường kính \(AN, BQ, CG\).</figcaption>
</figure>

a) Tứ giác $$BCDE$$ nội tiếp nên $$\widehat{ADE} = \widehat{ABC}$$, suy ra các tam giác $$ADE$$ và $$ABC$$ đồng dạng.

b) Tứ giác $$BCDE$$ nội tiếp nên $$\widehat{CED} = \widehat{CBD}$$ (cùng chắn cung $$CD$$).

Các điểm $$B, C, R, S$$ cùng thuộc đường tròn $$(O)$$ nên $$\widehat{CBD} = \widehat{CSR}$$ (cùng chắn cung $$CR$$).

Do đó $$\widehat{CED} = \widehat{CSR}$$, suy ra $$DE$$ song song với $$SR$$.

Cũng do tứ giác $$BCDE$$ nội tiếp nên $$\widehat{DBE} = \widehat{DCE}$$ hay $$\widehat{ABR} = \widehat{ACS}$$, suy ra $$AR = AS$$. Kết hợp với $$OR = OS$$, suy ra $$AO$$ là trung trực của $$SR$$. Từ đó $$AN$$ là tia phân giác của góc $$SAR$$.

c) Gọi $$Q, G$$ theo thứ tự là giao điểm của $$BO, CO$$ với đường tròn $$(O)$$.

Các tam giác $$MCN$$ và $$MAB$$ đồng dạng nên ta có

$$
\frac{MN}{MB} = \frac{MC}{MA} \Rightarrow \frac{MN}{MA} = \frac{MB \cdot MC}{MA^2}.
$$

Các tam giác $$PQC$$ và $$PAB$$ đồng dạng nên ta có

$$
\frac{PQ}{PA} = \frac{PC}{PB} \Rightarrow \frac{PQ}{PB} = \frac{PC \cdot PA}{PB^2}.
$$

Các tam giác $$FGB$$ và $$FAC$$ đồng dạng nên ta có

$$
\frac{FG}{FA} = \frac{FB}{FC} \Rightarrow \frac{FG}{FC} = \frac{FA \cdot FB}{FC^2}.
$$

Do đó

$$
\frac{MB \cdot MC}{MA^2} + \frac{PC \cdot PA}{PB^2} + \frac{FA \cdot FB}{FC^2} = \frac{MN}{MA} + \frac{PQ}{PB} + \frac{FG}{FC}. \quad (1)
$$

Gọi $$H$$ là trực tâm của tam giác $$ABC$$ thì tứ giác $$BHCN$$ là hình bình hành nên $$\triangle BNC = \triangle BHC$$.

Từ đó ta có $$\dfrac{MN}{MA} = \dfrac{S_{BNC}}{S_{ABC}} = \dfrac{S_{BHC}}{S_{ABC}}$$.

Với các kết quả tương tự, ta có

$$
\frac{MN}{MA} + \frac{PQ}{PB} + \frac{FG}{FC} = \frac{S_{BHC} + S_{CHA} + S_{AHB}}{S_{ABC}} = 1. \quad (2)
$$

Từ $$(1)$$ và $$(2)$$ ta có điều phải chứng minh.

**Bài 4.** Ta viết lại bất đẳng thức dưới dạng

$$
\frac{(a + b - 1)^2}{(a + b)^2 + 1} + \frac{\left(\dfrac{a + 1}{b} - 1\right)^2}{\left(\dfrac{a + 1}{b}\right)^2 + 1} + \frac{\left(\dfrac{b + 1}{a} - 1\right)^2}{\left(\dfrac{b + 1}{a}\right)^2 + 1} \ge \frac{3}{5}.
$$

Đặt $$x = \dfrac{a}{a + b + 1}$$, $$y = \dfrac{b}{a + b + 1}$$, $$z = \dfrac{1}{a + b + 1}$$ thì $$\dfrac{b + 1}{a} = \dfrac{1}{x} - 1$$, $$\dfrac{a + 1}{b} = \dfrac{1}{y} - 1$$, $$a + b = \dfrac{1}{z} - 1$$, $$x + y + z = 1$$, $$0 < x, y, z < 1$$.

Ta cần chứng minh

$$
\begin{aligned}
&\frac{(1 - 2z)^2}{z^2 + (1 - z)^2} + \frac{(1 - 2y)^2}{y^2 + (1 - y)^2} + \frac{(1 - 2x)^2}{x^2 + (1 - x)^2} \ge \frac{3}{5} \\
&\Leftrightarrow \frac{4z^2 - 4z + 1}{2z^2 - 2z + 1} + \frac{4y^2 - 4y + 1}{2y^2 - 2y + 1} + \frac{4x^2 - 4x + 1}{2x^2 - 2x + 1} \ge \frac{3}{5} \\
&\Leftrightarrow \frac{1}{2z^2 - 2z + 1} + \frac{1}{2y^2 - 2y + 1} + \frac{1}{2x^2 - 2x + 1} \le \frac{27}{5}.
\end{aligned}
$$

Ta có $$\dfrac{1}{2x^2 - 2x + 1} \le \dfrac{9}{5} + \dfrac{54}{25}\left(x - \dfrac{1}{3}\right)$$ với mọi $$0 < x < 1$$. Thật vậy, bất đẳng thức này tương đương với

$$
\begin{aligned}
&\frac{18(3x - 1)}{25} + \frac{9}{5} - \frac{1}{2x^2 - 2x + 1} \ge 0 \\
&\Leftrightarrow \frac{18(3x - 1)}{25} + \frac{18x^2 - 18x + 4}{5(2x^2 - 2x + 1)} \ge 0 \\
&\Leftrightarrow \frac{9(3x - 1)}{5} + \frac{(3x - 1)(3x - 2)}{2x^2 - 2x + 1} \ge 0 \\
&\Leftrightarrow (3x - 1)\left[\frac{9}{5} + \frac{3x - 2}{2x^2 - 2x + 1}\right] \ge 0 \\
&\Leftrightarrow \frac{(3x - 1)^2(6x + 1)}{5(2x^2 - 2x + 1)} \ge 0 \quad \text{luôn đúng với } 0 < x < 1.
\end{aligned}
$$

Cộng theo vế bất đẳng thức trên với các bất đẳng thức tương tự ta được

$$
\frac{1}{2z^2 - 2z + 1} + \frac{1}{2y^2 - 2y + 1} + \frac{1}{2x^2 - 2x + 1} \le \frac{27}{5}.
$$

Dấu đẳng thức xảy ra khi $$x = y = z = \dfrac{1}{3}$$, tức $$a = b = 1$$.

**Bài 5.**

1) Vì $$m > 0$$ và $$p$$ là số nguyên tố nên $$2^m p^2 + 1$$ là số lẻ, dẫn đến $$q$$ là số lẻ.

Ta viết phương trình đã cho dưới dạng

$$
2^m p^2 = (q - 1)(q^4 + q^3 + q^2 + q + 1).
$$

Vì $$q$$ là số lẻ nên $$q^4 + q^3 + q^2 + q + 1$$ là số lẻ lớn hơn $$1$$, dẫn đến $$2^m p^2$$ có ước lẻ lớn hơn $$1$$ nên $$p$$ là số nguyên tố lẻ.

Từ đó ta có $$q^4 + q^3 + q^2 + q + 1 = p$$ hoặc $$q^4 + q^3 + q^2 + q + 1 = p^2$$.

- Với $$q^4 + q^3 + q^2 + q + 1 = p$$ ta có $$q - 1 = 2^m p > p = q^4 + q^3 + q^2 + q + 1$$ (vô lí).
- Với $$q^4 + q^3 + q^2 + q + 1 = p^2$$ ta có

$$
4q^4 + 4q^3 + q^2 < 4p^2 = 4q^4 + 4q^3 + 4q^2 + 4q + 4 < 4q^4 + 4q^3 + 9q^2 + 4q + 4
$$

hay $$(2q^2 + q)^2 < 4p^2 < (2q^2 + q + 2)^2$$.

Suy ra $$4(q^4 + q^3 + q^2 + q + 1) = (2q^2 + q + 1)^2$$ hay $$q^2 - 2q - 3 = 0$$, suy ra $$q = 3$$ (do $$q$$ là số nguyên tố). Từ đó tìm được $$p = 11,\; m = 1$$.

2) Chia mảnh đất hình chữ nhật kích thước $$100\text{ m} \times 120\text{ m}$$ thành $$10$$ hình chữ nhật có kích thước $$30\text{ m} \times 40\text{ m}$$ như hình vẽ sau:

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/26-huong-dan-giai-de-thi-thu-mon-toan-chuyen-fig2.svg" alt="Chia mảnh đất 100m x 120m thành 10 hình chữ nhật 30m x 40m" />
  <figcaption>Hình vẽ Bài 5.2: Chia mảnh đất \(100\text{ m} \times 120\text{ m}\) thành \(10\) hình chữ nhật \(30\text{ m} \times 40\text{ m}\) và hình chữ nhật \(ABCD\).</figcaption>
</figure>

Theo nguyên lí Dirichlet, tồn tại ít nhất một hình chữ nhật không chứa tâm hình tròn nào trong $$9$$ hình tròn có đường kính $$5\text{ m}$$, giả sử đó là hình chữ nhật $$ABCD$$. Rõ ràng hoàn toàn có thể xây sân bóng với kích thước $$25\text{ m} \times 35\text{ m}$$ bên trong hình chữ nhật $$ABCD$$ ở trên.
