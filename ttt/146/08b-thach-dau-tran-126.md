---
layout: ttt_article
title: "Trận đấu thứ một trăm hai mươi sáu"
slug: "08b-thach-dau-tran-126"
section: "Thách đấu! Thách đấu đây!"
author: "Lại Quang Thọ (THCS Tam Dương, Vĩnh Phúc)"
issue: 146
month: 4
year: 2015
magazine_pages: "21"
lang: vi
permalink: /ttt/146/08b-thach-dau-tran-126/
---

- **Người thách đấu:** Lại Quang Thọ, GV. THCS Tam Dương, Tam Dương, Vĩnh Phúc.
- **Bài toán thách đấu:** Cho $$a, b, c$$ là các số thực dương thỏa mãn $$abc = 1$$. Tìm giá trị nhỏ nhất của biểu thức

$$P = \frac{ab}{c + 1} + \frac{bc}{a + 1} + \frac{ca}{b + 1} + \frac{a^2 + b^2 + c^2 + a + b + c + 1}{(a + 1)(b + 1)(c + 1)}.$$

- **Xuất xứ:** Sáng tác.
- **Thời hạn:** Trước ngày 08.5.2015 theo dấu bưu điện.

## Kết quả Trận đấu thứ một trăm hai mươi tư (TTT2 số 144)

**Lời giải.** Vì $$2^{2^n} + 1 \vdots p \ (*)$$ nên

$$2^{2^n} \equiv -1 \pmod{p} \Rightarrow 2^{2^{n+1}} \equiv 1 \pmod{p}. \tag{1}$$

Vì $$p$$ lẻ nên theo định lí Fermat ta có

$$2^{p-1} \equiv 1 \pmod{p}. \tag{2}$$

Gọi $$h$$ là số nguyên dương bé nhất thỏa mãn $$2^h \equiv 1 \pmod{p}$$.

Từ $$(1)$$ và $$(2)$$ ta suy ra $$2^{n+1} \vdots h$$ và $$p - 1 \vdots h \Rightarrow h = 2^m \ (0 \le m \le n + 1)$$.

Nếu $$m \le n$$ thì từ $$2^{2^m} \equiv 1 \pmod{p}$$ suy ra $$2^{2^n} \equiv 1 \pmod{p}$$. Kết hợp với $$(*)$$ suy ra $$2 \vdots p$$: vô lí vì $$p$$ là số nguyên tố lẻ.

Vậy $$h = 2^{n+1} \Rightarrow p - 1 \vdots 2^{n+1} \Rightarrow p - 1 \vdots 8$$ (vì $$n \ge 2$$). $$\quad (3)$$

Giả sử $$r_1, r_2, \ldots, r_{n(p)}$$ là các số chẵn trong khoảng $$\left(\dfrac{p}{2}, p\right)$$. Khi đó $$p - r_1, p - r_2, \ldots, p - r_{n(p)}$$ là các số lẻ trong khoảng $$\left(0, \dfrac{p}{2}\right)$$.

Giả sử $$s_1, s_2, \ldots, s_{m(p)}$$ là các số chẵn trong khoảng $$\left(0, \dfrac{p}{2}\right)$$. Ta có $$m(p) + n(p) = \dfrac{p - 1}{2}$$, là số những số chẵn trong khoảng $$(0, p)$$ và tập hợp $$\{s_1, s_2, \ldots, s_{m(p)}, p - r_1, p - r_2, \ldots, p - r_{n(p)}\}$$ chính là tập hợp $$\left\{1, 2, \ldots, \dfrac{p - 1}{2}\right\}$$. Do đó

$$\begin{aligned}
\left(\frac{p - 1}{2}\right)! &= s_1 s_2 \cdots s_{m(p)}(p - r_1)(p - r_2) \cdots (p - r_{n(p)}) \\
&\equiv (-1)^{n(p)} s_1 s_2 \cdots s_{m(p)} r_1 r_2 \cdots r_{n(p)} \\
&= (-1)^{n(p)} \cdot 2^{\frac{p - 1}{2}} \cdot \left(\frac{p - 1}{2}\right)! \pmod{p}.
\end{aligned}$$

Suy ra

$$2^{\frac{p - 1}{2}} \equiv (-1)^{n(p)} \pmod{p}.$$

Mặt khác, từ $$(3)$$ suy ra $$p = 8k + 1 \ (k \in \mathbb{N}^*)$$.

Do đó $$n(p) = 2k \Rightarrow 2^{\frac{p - 1}{2}} \equiv 1 \pmod{p}$$.

Từ việc định nghĩa số $$h$$, ta suy ra

$$\frac{p - 1}{2} \vdots h \Rightarrow \frac{p - 1}{2} \vdots 2^{n+1} \Rightarrow p - 1 \vdots 2^{n+2} \quad (\text{đpcm}).$$

**Nhận xét.** Đây là bài toán khó nên không có võ sĩ nào có lời giải trọn vẹn với lập luận chặt chẽ. Do đó không có võ sĩ nào đăng quang trong trận đấu này. Phần thưởng kì này gác lại kì sau.

*Hoàng Trọng Hảo*
