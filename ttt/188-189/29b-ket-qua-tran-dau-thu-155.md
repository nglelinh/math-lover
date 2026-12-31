---
layout: ttt_article
title: "Kết quả Trận đấu thứ một trăm năm mươi lăm (TTT2 số 185+186)"
issue: "188-189"
slug: "ket-qua-tran-dau-thu-155"
section: "Kết quả Thách đấu"
author: "Nguyễn Minh Đức"
pages: "29"
magazine_pages: "29"
order: 295
month: 11
year: 2018
lang: vi
permalink: /ttt/188-189/ket-qua-tran-dau-thu-155/
---

*(TTT2 số 185+186)*

**Đề bài.** Cho các số thực dương $$x, y$$ thỏa mãn $$(x + 1)(y + 1) = 4xy$$. Chứng minh rằng

$$
\frac{1}{\sqrt{3x^2 + 1}} + \frac{1}{\sqrt{3y^2 + 1}} \le 1.
$$

**Lời giải.** Kí hiệu $$a = \frac{1}{x}, b = \frac{1}{y}$$. Từ giả thiết ta có

$$
4 = \frac{x + 1}{x} \cdot \frac{y + 1}{y} = \left(1 + \frac{1}{x}\right)\left(1 + \frac{1}{y}\right) = (1 + a)(1 + b) = 1 + a + b + ab.
$$

Suy ra $$3 = a + b + ab = (\sqrt{a} - \sqrt{b})^2 + 2\sqrt{ab} + ab \ge 2\sqrt{ab} + ab$$.

Từ đó $$ab \le 1$$.

Do vậy áp dụng bất đẳng thức AM-GM cho hai số thực dương ta có

$$
\begin{aligned}
\frac{1}{\sqrt{3x^2 + 1}} &= \frac{\frac{1}{x}}{\sqrt{3 + \frac{1}{x^2}}} = \frac{a}{\sqrt{a + b + ab + a^2}} \\
&= \frac{a}{\sqrt{(a + 1)(a + b)}} = \sqrt{\frac{a}{a + b} \cdot \frac{a}{a + 1}} \\
&\le \frac{1}{2}\left(\frac{a}{a + b} + \frac{a}{a + 1}\right).
\end{aligned}
$$

Tương tự ta có

$$
\frac{1}{\sqrt{3y^2 + 1}} \le \frac{1}{2}\left(\frac{b}{a + b} + \frac{b}{b + 1}\right).
$$

Do đó

$$
\begin{aligned}
\frac{1}{\sqrt{3x^2 + 1}} + \frac{1}{\sqrt{3y^2 + 1}} &\le \frac{1}{2}\left(\frac{a}{a + b} + \frac{a}{a + 1}\right) + \frac{1}{2}\left(\frac{b}{a + b} + \frac{b}{b + 1}\right) \\
&= \frac{1}{2} + \frac{1}{2}\left(\frac{a}{a + 1} + \frac{b}{b + 1}\right) = \frac{1}{2} + \frac{1}{2} \cdot \frac{2ab + a + b}{(a + 1)(b + 1)} \\
&= \frac{1}{2} + \frac{1}{2} \cdot \frac{ab + 3}{4} \le \frac{1}{2} + \frac{1}{2} \cdot \frac{1 + 3}{4} = 1.
\end{aligned}
$$

Bất đẳng thức đã cho được chứng minh.

Đẳng thức xảy ra khi và chỉ khi $$a = b = 1 \Leftrightarrow x = y = 1$$.

**Nhận xét.** Đây không phải là bài toán bất đẳng thức quá khó. Ngoài việc cần có kinh nghiệm để đặt $$a = \frac{1}{x}, b = \frac{1}{y}$$ các kĩ năng còn lại là các kĩ năng cơ bản, không phức tạp. Rất tiếc trong các lời giải của độc giả gửi đến tòa soạn không có lời giải nào đúng. Không có võ sĩ nào đăng quang trong trận đấu này.

*NGUYỄN MINH ĐỨC*
