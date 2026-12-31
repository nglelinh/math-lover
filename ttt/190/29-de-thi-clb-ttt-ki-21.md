---
layout: ttt_article
title: "Đề thi Câu lạc bộ TTT — Kì 21 & Kết quả Kì 19 (TTT2 số 187)"
slug: "29-de-thi-clb-ttt-ki-21"
section: "Câu lạc bộ Toán Tuổi Thơ"
author: "Nguyễn Đức Tấn, Dương Thu Trang (dịch), Thiều Quang Tùng"
issue: 190
month: 12
year: 2018
magazine_pages: "29"
lang: vi
permalink: /ttt/190/29-de-thi-clb-ttt-ki-21/
---

## Đề thi Câu lạc bộ TTT — Kì 21

*NGUYỄN ĐỨC TẤN · DƯƠNG THU TRANG (dịch)*

**CLB1.** Calculate

$$
M = \left(1 + \frac{7}{9}\right)\left(1 + \frac{7}{20}\right)\left(1 + \frac{7}{33}\right)\dots\left(1 + \frac{7}{10800}\right).
$$

**CLB2.** Given $$a, b$$ such that $$a^2 + b^2 = 13$$ and $$a^3 - 3ab^2 = -9$$. Find the value of $$\lvert b^3 - 3a^2b \rvert$$.

**CLB3.** Find $$x$$ such that $$38x^3 = x^2 + 3x + 3$$.

**CLB4.** Find three positive integers such that the product of these numbers is 9 units greater than the sum of these numbers.

**CLB5.** Let $$ABCD$$ be a square of side length of $$16\text{ cm}$$. $$E$$ is the midpoint of $$CD$$. Let $$M$$ be a point equidistant from three vertices $$A, B, E$$ of triangle $$ABE$$. Find the length of $$MA$$.

## Kết quả Kì 19 *(TTT2 số 187)*

**CLB1.** Gọi số cần tìm là $$x$$.

Theo đề bài ta có $$x : 2018 = 2018 : x$$ ($$x \neq 0$$).

Do đó $$x^2 = 2018^2 \Leftrightarrow x = \pm 2018$$.

**CLB2.** Điều kiện $$x \neq 0$$.

Ta có

$$
\begin{aligned}
x^3 - 3x^2 + 2x + \frac{4}{x} - \frac{12}{x^2} + \frac{8}{x^3} &= 0 \\
\Leftrightarrow \left(x^3 + \frac{8}{x^3}\right) - 3\left(x^2 + \frac{4}{x^2}\right) + 2\left(x + \frac{2}{x}\right) &= 0.
\end{aligned}
$$

Đặt $$x + \frac{2}{x} = y \Rightarrow y^2 = \left(x - \frac{2}{x}\right)^2 + 8 \ge 8$$.

Ta có $$x^2 + \frac{4}{x^2} = \left(x + \frac{2}{x}\right)^2 - 4 = y^2 - 4$$ và

$$
x^3 + \frac{8}{x^3} = \left(x + \frac{2}{x}\right)^3 - 3x \cdot \frac{2}{x}\left(x + \frac{2}{x}\right) = y^3 - 6y.
$$

Phương trình trở thành

$$
(y^3 - 6y) - 3(y^2 - 4) + 2y = 0 \Leftrightarrow (y - 3)(y^2 - 4) = 0.
$$

Mà $$y^2 \ge 8 \Rightarrow y = 3 \Leftrightarrow x + \frac{2}{x} = 3 \Leftrightarrow \left[\begin{array}{l} x = 1 \\ x = 2. \end{array}\right.
$$

**CLB3.** $$\triangle ABC$$ cân tại $$A$$ $$\Leftrightarrow AC = AB \Leftrightarrow \lvert 2x + 3 \rvert = 4 - x$$.

$$
\Leftrightarrow \begin{cases} 4 - x \ge 0 \\ \left[\begin{array}{l} 2x + 3 = 4 - x \\ 2x + 3 = x - 4 \end{array}\right. \end{cases} \Leftrightarrow \begin{cases} x \le 4 \\ \left[\begin{array}{l} x = \dfrac{1}{3} \\ x = -7 \end{array}\right. \end{cases} \Leftrightarrow \left[\begin{array}{l} x = \dfrac{1}{3} \\ x = -7. \end{array}\right.
$$

- $$x = \frac{1}{3}$$ thì $$AB = AC = 3\frac{2}{3} \Rightarrow AB + AC < BC$$ (loại).
- $$x = -7$$ thì $$AB = AC = 11 = BC$$.

Suy ra tam giác $$ABC$$ đều. Vậy $$\widehat{ABC} = 60^\circ$$.

**CLB4.**

- Với $$x \le 0$$ thì $$A = \frac{2018x}{(x + 2019)^2} \le 0$$.
- Với $$x > 0$$ thì $$(x + 2019)^2 = (x - 2019)^2 + 4 \cdot x \cdot 2019 \ge 4 \cdot x \cdot 2019 > 0$$.

$$
\Rightarrow A = \frac{2018x}{(x + 2019)^2} \le \frac{2018}{4 \cdot 2019} = \frac{1009}{4038}.
$$

Vậy $$\max A = \frac{1009}{4038}$$ khi $$x = 2019$$.

**CLB5.** Có $$\widehat{DBE} = 40^\circ \Rightarrow \widehat{DEB} = 90^\circ - \widehat{DBE} = 50^\circ$$.

<figure class="ttt-figure"><img src="/public/ttt/190/figures/p29-fig1.svg" alt="Hình vẽ CLB5: Tam giác BDE vuông tại D có góc DBE bằng 40 độ, A trên BD, C trên DE, tia Ay tạo với AB góc 100 độ cắt Bx tại F"><figcaption>Hình vẽ minh họa CLB5 (Kì 19): tia \(Ay\) cắt tia \(Bx\) tại \(F\).</figcaption></figure>

Trên nửa mặt phẳng bờ $$BD$$ có chứa $$C$$ vẽ tia $$Ay$$ sao cho $$\widehat{BAy} = 100^\circ$$.

Gọi $$F$$ là giao điểm của hai tia $$Bx$$ và $$Ay$$.

Tam giác $$ABF$$ cân tại $$A$$ nên $$AF = AB = AC$$.

Mà $$\widehat{CAF} = \widehat{BAC} - \widehat{BAF} = 160^\circ - 100^\circ = 60^\circ \Rightarrow \triangle ACF$$ đều.

Ta có $$\widehat{ACE} = \widehat{ADC} + \widehat{DAC} = 90^\circ + 180^\circ - 160^\circ = 110^\circ$$.

Ta có $$\widehat{ECF} = \widehat{DEB}$$ ($$= 50^\circ$$) $$\Rightarrow \triangle FCE$$ cân tại $$F \Rightarrow EF = CF \Rightarrow AF = EF$$ ($$= CF$$) $$\Rightarrow \triangle FAE$$ cân tại $$F$$

$$
\Rightarrow \widehat{AEF} = \widehat{EAF} \Rightarrow \widehat{AEF} = \frac{\widehat{AFB}}{2} = 20^\circ.
$$

Vậy $$\widehat{AED} = \widehat{DEB} - \widehat{AEF} = 50^\circ - 20^\circ = 30^\circ$$.

**Nhận xét.** *(Tài trợ bởi Văn phòng phẩm Hồng Hà)* Các bạn có lời giải tốt và được thưởng kì này là: *Nguyễn Minh Vương*, 8A5, THCS Cầu Giấy, Cầu Giấy, **Hà Nội**; *Nguyễn Công Hùng*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**.

*THIỀU QUANG TÙNG*
