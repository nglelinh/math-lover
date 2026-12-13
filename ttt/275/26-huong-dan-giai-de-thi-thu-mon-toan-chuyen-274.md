---
layout: ttt_article
title: "Hướng dẫn giải Đề thi thử môn Toán chuyên (TTT2 số 274)"
issue: "275"
section: "Ôn thi vào lớp 10"
author: "Tòa soạn"
pages: "26"
order: 260
month: 1
year: 2026
lang: vi
permalink: /ttt/275/26-huong-dan-giai-de-thi-thu-mon-toan-chuyen-274/
---

*(Đề đăng trên TTT2 số 274)*

## Bài 1

1) Số phần tử của không gian mẫu là $$n(\Omega) = 14^3$$.

- **TH1:** Cả ba số chia hết cho 3: có $$4^3$$ cách chọn.
- **TH2:** Cả ba số chia 3 dư 1: có $$5^3$$ cách chọn.
- **TH3:** Cả ba số chia 3 dư 2: có $$5^3$$ cách chọn.
- **TH4:** Một số chia hết cho 3, một số chia 3 dư 1, một số chia 3 dư 2: $$4 \cdot 5 \cdot 5 \cdot 3!$$ cách chọn.

Xác suất cần tìm là

$$\frac{4^3 + 5^3 + 5^3 + 4 \cdot 5 \cdot 5 \cdot 3!}{14^3} = \frac{457}{1372}.$$

2) Ca nô xuôi dòng với vận tốc là $$x + y$$ (km/giờ), điều kiện: $$x > y > 0$$.

Ca nô ngược dòng với vận tốc là $$x - y$$ (km/giờ).

Theo đề ra ta có hệ phương trình

$$\begin{cases} \dfrac{60}{x + y} + \dfrac{48}{x - y} = 4 \\[6pt] \dfrac{20}{x + y} + \dfrac{8}{x - y} = 1. \end{cases}$$

Giải hệ phương trình ta được $$x = 27$$, $$y = 3$$.

Vậy tốc độ của ca nô khi nước yên lặng là 27 (km/giờ), vận tốc của dòng nước là 3 (km/giờ).

## Bài 2

1) Điều kiện xác định $$x \ge -2$$.

Phương trình đã cho có thể viết lại thành

$$(x^2 + 4)(\sqrt{2x + 4} + 1) = 2x(2x + 3).$$

Dễ thấy $$x \ne -\frac{3}{2}$$ nên ta có

$$\begin{aligned}
(x^2 + 4)(2x + 3) &= 2x(2x + 3)(\sqrt{2x + 4} - 1) \\
x^2 + 4 &= 2x(\sqrt{2x + 4} - 1) \\
x^2 - 2x\sqrt{2x + 4} + 2x + 4 &= 0 \\
(x - \sqrt{2x + 4})^2 &= 0 \\
x &= \sqrt{2x + 4}
\end{aligned}$$

$$\begin{cases} x \ge 0 \\ x^2 - 2x - 4 = 0 \end{cases} \Leftrightarrow x = 1 + \sqrt{5}.$$

Thử lại thấy thỏa mãn nên phương trình có nghiệm $$x = 1 + \sqrt{5}$$.

2) Viết lại phương trình thứ hai của hệ dưới dạng $$x^2 - 3y^2 = 4$$.

Khi đó phương trình $$x^3 - y^3 = 4x + 2y$$ của hệ trở thành $$4(x^3 - y^3) = (4x + 2y)(x^2 - 3y^2)$$.

Biến đổi ta thu được $$y(x + 5y)(x + y) = 0$$.

Từ đây xét các trường hợp ta được nghiệm $$(x, y)$$ của hệ là: $$(2, 0)$$; $$(-2, 0)$$; $$(1, -1)$$; $$(-1, 1)$$; $$\left(\frac{-5\sqrt{7}}{7},\; \frac{\sqrt{7}}{7}\right)$$; $$\left(\frac{5\sqrt{7}}{7},\; \frac{-\sqrt{7}}{7}\right)$$.

## Bài 3

<figure class="ttt-figure">
  <img src="/public/ttt/275/figures/26-huong-dan-giai-de-thi-thu-mon-toan-chuyen-274-fig1.svg" alt="Hình vẽ Bài 3: Đường tròn đi qua A, B, P, C và các điểm D, E, F, H, K, M, N, Q, S" loading="lazy">
  <figcaption>Hình vẽ lời giải Bài 3: Bốn điểm \(M\), \(N\), \(D\), \(E\) cùng thuộc một đường tròn và \(PK = PH\), \(HK \parallel MN\).</figcaption>
</figure>

a) Ta có

$$\widehat{MDE} = \widehat{MBC} = \widehat{DBP} + \widehat{PBC} = \widehat{PCN} + \widehat{NPC} = \widehat{PNE}.$$

Từ đây suy ra bốn điểm $$M$$, $$N$$, $$D$$, $$E$$ cùng thuộc một đường tròn.

b) Ta có $$\widehat{PKH} = \widehat{PBH} = \widehat{MPH} = \widehat{PCE} = \widehat{PHK}$$, suy ra $$PK = PH$$ và $$HK \parallel MN$$.

Các tam giác cân $$FBC$$ và $$PKH$$ đồng dạng nên

$$\frac{FB}{PK} = \frac{BC}{KH} = \frac{AB}{AK}.$$

Mà $$\widehat{ABF} = \widehat{ABC} + \widehat{FBC} = \widehat{AKH} + \widehat{PKH} = \widehat{AKP}$$ nên các tam giác $$ABF$$ và $$AKP$$ đồng dạng, suy ra $$\widehat{BAF} = \widehat{KAP}$$.

Từ đó các tam giác $$ADF$$ và $$ANP$$ đồng dạng nên $$\dfrac{AB}{AK} = \dfrac{AF}{AP} = \dfrac{AD}{AN}$$, suy ra $$\dfrac{AN}{AK} = \dfrac{AD}{AB} = 2$$.

Do đó $$K$$ là trung điểm của $$AN$$.

Kết hợp với $$HK \parallel MN$$, suy ra $$HK$$ là đường trung bình của tam giác $$AMN$$.

c) Ta có $$\widehat{ASB} = \widehat{ACB} = \widehat{AED} = \widehat{AMP}$$ suy ra tứ giác $$BMPS$$ nội tiếp.

$$
AS \cdot AP = AB \cdot AM = 2AB \cdot AH = 2AQ \cdot AP
$$

suy ra $$AS = 2AQ$$ dẫn đến $$QC \parallel SE$$.

Mà $$BC \parallel DE$$ nên $$\widehat{SED} = \widehat{QCB} = \widehat{QPB} = \widehat{SMD}$$ dẫn đến $$S$$ thuộc đường tròn ngoại tiếp tam giác $$MDE$$.

Kẻ tiếp tuyến $$St$$ của đường tròn ngoại tiếp tam giác $$ABC$$ trong góc $$BSD$$.

Ta có $$\widehat{BSM} = \widehat{BPM} = \widehat{BCP}$$, $$\widehat{BSt} = \widehat{BCS}$$ suy ra $$\widehat{MSt} = \widehat{PCS} = \widehat{SNP}$$.

Từ đây suy ra đường tròn ngoại tiếp tam giác $$ABC$$ tiếp xúc với đường tròn ngoại tiếp tam giác $$MDE$$ tại $$S$$.

**Bài 4.**

1) Bất đẳng thức cần chứng minh tương đương với

$$
\frac{x}{y} + \frac{y}{z} + \frac{z}{x} + \frac{y}{x} + \frac{z}{y} + \frac{x}{z} \ge \frac{2(x + y + z)}{\sqrt[3]{xyz}}.
$$

Sử dụng bất đẳng thức AM-GM cho ba số dương ta có

$$
\frac{x}{y} + \frac{x}{y} + \frac{y}{z} \ge 3\sqrt[3]{\frac{x}{y} \cdot \frac{x}{y} \cdot \frac{y}{z}} = \frac{3x}{\sqrt[3]{xyz}}.
$$

Tương tự

$$
\frac{y}{z} + \frac{y}{z} + \frac{z}{x} \ge \frac{3y}{\sqrt[3]{xyz}},\quad \frac{z}{x} + \frac{z}{x} + \frac{x}{y} \ge \frac{3z}{\sqrt[3]{xyz}}.
$$

Cộng theo vế ba bất đẳng thức trên ta được

$$
3\left(\frac{x}{y} + \frac{y}{z} + \frac{z}{x}\right) \ge \frac{3(x + y + z)}{\sqrt[3]{xyz}}
$$

hay

$$
\frac{x}{y} + \frac{y}{z} + \frac{z}{x} \ge \frac{x + y + z}{\sqrt[3]{xyz}}.
$$

Tương tự ta cũng có $$\dfrac{y}{x} + \dfrac{z}{y} + \dfrac{x}{z} \ge \dfrac{x + y + z}{\sqrt[3]{xyz}}$$.

Từ đó suy ra điều phải chứng minh.

2) Gọi $$90$$ số nguyên dương này là $$t_1, t_2, \ldots, t_{90}$$.

Cặp số $$(a, b)$$ được gọi là hoàn hảo nếu $$100 \le \lvert a - b \rvert \le 199$$.

Không mất tính tổng quát, xét $$t_1$$ là số nằm trong nhiều cặp “hoàn hảo” nhất, cụ thể là $$k$$ cặp $$(t_1, t_2);\; (t_1, t_3);\; \ldots;\; (t_1, t_{k + 1})$$. Khi đó hai số bất kì trong dãy $$t_2, t_3, \ldots, t_{k + 1}$$ không thể tạo thành cặp “hoàn hảo”.

Thật vậy, giả sử ngược lại tồn tại hai số $$i, j \in \{2;\; 3;\; \ldots;\; k + 1\}$$, $$i \ne j$$ và $$100 \le \lvert t_i - t_j \rvert \le 199$$.

Do $$100 \le \lvert t_1 - t_i \rvert \le 199$$ và $$100 \le \lvert t_1 - t_j \rvert \le 199$$ nên nếu $$t_1 > t_i > t_j$$ thì $$100 \le t_1 - t_i$$ và $$100 \le t_i - t_j$$, suy ra $$t_1 - t_j \ge 200$$ (vô lí).

Các khả năng khác xét tương tự.

Vì vậy, tất cả các cặp hoàn hảo đều chứa một trong các số $$t_1, t_{k + 2}, \ldots, t_{90}$$ (có tất cả $$90 - k$$ số). Mà mỗi số tạo tối đa $$k$$ cặp hoàn hảo nên tổng số cặp hoàn hảo không vượt quá $$k(90 - k)$$.

Ta có

$$
k(90 - k) \le \frac{(k + 90 - k)^2}{4} = 2025.
$$

Dấu đẳng thức xảy ra chẳng hạn tại $$90$$ số đó là $$1, 2, 3, \ldots, 44, 45, 155, 156, \ldots, 199$$.

Vậy bạn A đạt nhiều nhất $$2025$$ điểm.
