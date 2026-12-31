---
layout: ttt_article
title: "Trận đấu thứ một trăm bốn mươi"
slug: tran-dau-thu-140
section: "Thách đấu! Thách đấu đây!"
author: "Nguyễn Duy Liên; Lê Đức Thuận"
issue: "164-165"
month: 11
year: 2016
magazine_pages: "10"
lang: vi
permalink: /ttt/164-165/tran-dau-thu-140/
---

## Trận đấu thứ một trăm bốn mươi

- **Người thách đấu:** *Nguyễn Duy Liên*, GV. THPT chuyên Vĩnh Phúc.
- **Bài toán thách đấu:** Tìm giá trị nhỏ nhất của biểu thức

$$P = \frac{a}{bc} + \frac{2b}{ca} + \frac{5c}{ab},$$

trong đó $$a, b, c$$ là các số thực dương thỏa mãn $$a^2 + b^2 + c^2 = 6$$.
- **Xuất xứ:** Sáng tác.
- **Thời hạn:** Trước ngày 08.12.2016 theo dấu bưu điện.

## Kết quả Trận đấu thứ một trăm ba mươi tám (TTT2 số 161+162)

Ta có

$$\begin{aligned}
P &= \frac{1 - 2x}{x^3 + 7x - (5 - x) + 1} + \frac{1 - 2y}{y^3 + 7y - (5 - y) + 1} + \frac{1 - 2z}{z^3 + 7z - (5 - z) + 1} \\
&= \frac{1 - 2x}{x^3 + 8x - 4} + \frac{1 - 2y}{y^3 + 8y - 4} + \frac{1 - 2z}{z^3 + 8z - 4}.
\end{aligned}$$

Ta sẽ chứng minh

$$\frac{1 - 2x}{x^3 + 8x - 4} \le \frac{1}{20}x - \frac{1}{4}. \quad (1)$$

Vì $$x \ge 1$$ nên

$$\begin{aligned}
(1) &\Leftrightarrow \frac{1 - 2x}{x^3 + 8x - 4} \le \frac{x - 5}{20} \\
&\Leftrightarrow 20(1 - 2x) \le (x^3 + 8x - 4)(x - 5) \\
&\Leftrightarrow 20 - 40x \le x^4 - 5x^3 + 8x^2 - 44x + 20 \\
&\Leftrightarrow x^4 - 5x^3 + 8x^2 - 4x \ge 0 \\
&\Leftrightarrow x(x^3 - 5x^2 + 8x - 4) \ge 0 \\
&\Leftrightarrow x(x - 1)(x^2 - 4x + 4) \ge 0 \\
&\Leftrightarrow x(x - 1)(x - 2)^2 \ge 0 \quad \text{(luôn đúng)}.
\end{aligned}$$

Vậy $$(1)$$ đúng. Tương tự ta có

$$\frac{1 - 2y}{y^3 + 8y - 4} \le \frac{1}{20}y - \frac{1}{4} \quad (2); \qquad \frac{1 - 2z}{z^3 + 8z - 4} \le \frac{1}{20}z - \frac{1}{4}. \quad (3)$$

Từ $$(1), (2), (3)$$ suy ra

$$P \le \left(\frac{1}{20}x - \frac{1}{4}\right) + \left(\frac{1}{20}y - \frac{1}{4}\right) + \left(\frac{1}{20}z - \frac{1}{4}\right) = \frac{1}{20}(x + y + z) - \frac{3}{4} = \frac{5}{20} - \frac{3}{4} = -\frac{1}{2}.$$

Dấu đẳng thức xảy ra khi

$$\begin{cases} (x - 1)(x - 2)^2 = 0 \\ (y - 1)(y - 2)^2 = 0 \\ (z - 1)(z - 2)^2 = 0 \\ x + y + z = 5 \end{cases} \Leftrightarrow \left[ \begin{aligned} x &= 1, y = z = 2 \\ y &= 1, x = z = 2 \\ z &= 1, x = y = 2. \end{aligned} \right.$$

Vậy $$\max P = -\frac{1}{2}$$ khi chẳng hạn $$(x, y, z) = (1, 2, 2)$$.

**Nhận xét.** Ta phát hiện bất đẳng thức $$(1)$$ nhờ dự đoán $$\frac{1 - 2x}{x^3 + 8x - 4} \le ax + b \ (*)$$ với $$\forall x \ge 1$$ và tìm $$a, b$$ bằng cách lần lượt thay $$x = 1, x = 2$$ vào hai vế của $$(*)$$ ta có

$$\begin{cases} \dfrac{1 - 2 \cdot 1}{1^3 + 8 \cdot 1 - 4} = a \cdot 1 + b \\[8pt] \dfrac{1 - 2 \cdot 2}{2^3 + 8 \cdot 2 - 4} = a \cdot 2 + b \end{cases} \Leftrightarrow \begin{cases} a + b = \dfrac{-1}{5} \\[8pt] 2a + b = \dfrac{-3}{20} \end{cases} \Leftrightarrow \begin{cases} a = \dfrac{1}{20} \\[8pt] b = -\dfrac{1}{4}. \end{cases}$$

---

**Nhận xét.** Đăng quang trong trận đấu này là võ sĩ *Tạ Nam Khánh*, 9E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**. Vì bạn Khánh đã có lời giải ngắn gọn và sớm nhất. Bạn *Phạm Thành Dũng*, 9E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc** cũng có lời giải đúng và được khen.

*Lê Đức Thuận*
