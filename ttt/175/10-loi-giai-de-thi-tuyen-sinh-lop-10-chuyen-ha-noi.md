---
layout: ttt_article
title: "Lời giải Đề thi tuyển sinh lớp 10 THPT chuyên TP. Hà Nội (Môn Toán chuyên)"
issue: "175"
order: 100
pages: "10–11"
section: "Lời giải đề thi tuyển sinh lớp 10"
author: "THPT Chuyên TP. Hà Nội"
---

*Năm học 2017 – 2018 — Môn thi: Toán (chuyên Toán)*  
*(Đề đăng trên TTT số 173+174)*

## Bài 1

**1.** $$\sqrt{6x - x^2} + 2x^2 - 12x + 15 = 0$$.

ĐKXĐ: $$6x - x^2 \ge 0$$. Đặt $$t = \sqrt{6x - x^2}$$, $$t \ge 0$$.

Phương trình đã cho trở thành $$t - 2t^2 + 15 = 0 \Leftrightarrow t = 3$$ hoặc $$t = -\frac{5}{2}$$ (loại).

Với $$t = 3$$ ta có $$\sqrt{6x - x^2} = 3 \Leftrightarrow x = 3$$.

Vậy phương trình có nghiệm là $$x = 3$$.

**2.** ĐKXĐ: $$x \neq 0; y \neq 0$$.

Hệ phương trình đã cho tương đương với

$$\begin{cases} 4x^2y = y^2 + 3 \quad (1) \\ 4y^2x = x^2 + 3 \quad (2). \end{cases}$$

Lấy (1) trừ (2) theo vế ta được $$(x - y)(4xy + x + y) = 0$$. (3)

Từ $$4x^2 = y + \frac{3}{y}$$; $$4y^2 = x + \frac{3}{x}$$ suy ra $$x, y > 0$$.

Do đó từ (3) ta có $$x = y$$. Từ đó ta có

$$\begin{cases} 4x^2y = y^2 + 3 \\ 4y^2x = x^2 + 3 \end{cases} \Leftrightarrow \begin{cases} x = y \\ 4x^3 = x^2 + 3 \end{cases} \Leftrightarrow x = y = 1.$$

Vậy hệ đã cho có nghiệm là $$(1; 1)$$.

## Bài 2

**1.** Vì $$p$$ là số nguyên tố lớn hơn $$3$$ nên $$p$$ lẻ và $$p$$ không chia hết cho $$3$$.

- Vì $$p$$ không chia hết cho $$3$$ nên $$p$$ chia cho $$3$$ dư $$1$$ hoặc dư $$2$$.
  - Nếu $$p$$ chia cho $$3$$ dư $$1$$ thì $$(p - 1) \mathrel{\vdots} 3$$. Từ đó $$p^2 - 1 = (p - 1)(p + 1) \mathrel{\vdots} 3$$.
  - Nếu $$p$$ chia cho $$3$$ dư $$2$$ thì $$(p + 1) \mathrel{\vdots} 3$$. Từ đó $$p^2 - 1 = (p - 1)(p + 1) \mathrel{\vdots} 3$$.
  - Vậy $$(p^2 - 1) \mathrel{\vdots} 3$$.
- Ta chứng minh $$p^2 - 1 = (p - 1)(p + 1)$$ chia hết cho $$8$$.
  - Thật vậy, vì $$p$$ là số lẻ nên $$p - 1 = 2n$$; $$p + 1 = 2n + 2$$ ($$n \in \mathbb{N}^*$$).
  - Khi đó $$(p - 1)(p + 1) = 2n(2n + 2) = 4n(n + 1)$$.
  - Vì $$n(n + 1) \mathrel{\vdots} 2$$ nên $$4n(n + 1) \mathrel{\vdots} 8$$.

Vậy từ trên suy ra $$2017 - p^2 = 2016 - (p^2 - 1) \mathrel{\vdots} 24$$.

**2.** Đặt $$u = x + y$$, $$v = xy$$. Khi đó phương trình đã cho trở thành $$u^3 - 3uv - 9v = 0 \Leftrightarrow u^3 = 3v(u + 3)$$.

Vì $$x, y \in \mathbb{Z}^+$$ nên $$u, v \in \mathbb{Z}^+$$, suy ra

$$3v = \frac{u^3}{u + 3} = \frac{u^3 + 27 - 27}{u + 3} \in \mathbb{Z}^+ \Rightarrow \frac{27}{u + 3} \in \mathbb{Z}^+.$$

Từ đó suy ra $$u \in \{6; 24\}$$.

- Với $$u = 6 \Rightarrow v = 8$$, ta có nghiệm là $$(2; 4); (4; 2)$$.
- Với $$u = 24 \Rightarrow v = \frac{512}{3} \notin \mathbb{Z}$$.

Vậy hệ đã cho có $$2$$ nghiệm là $$(2; 4); (4; 2)$$.

**3.** Đặt $$p = a + b + 2\sqrt{ab + c^2}$$, giả sử $$a \ge b$$.

- Xét $$p \notin \mathbb{Z}$$ thì $$p$$ không là số nguyên tố.
- Xét $$p \in \mathbb{Z}$$: Giả sử $$p$$ là số nguyên tố suy ra $$ab + c^2$$ là số chính phương.

$$\Rightarrow (a + b)^2 - 4(ab + c^2) = p(a + b + 2\sqrt{ab + c^2}) \mathrel{\vdots} p$$

$$\Rightarrow (a - b + 2c)(a - b - 2c) \mathrel{\vdots} p.$$

  - **TH1.** $$(a - b + 2c) \mathrel{\vdots} p \Rightarrow a - b + 2c \ge p = a + b + 2\sqrt{ab + c^2} \Rightarrow c \ge b + \sqrt{ab + c^2} > c$$ (loại).
  - **TH2.** $$a - b - 2c \mathrel{\vdots} p \Rightarrow a - b - 2c = 0$$ hoặc $$p \le \lvert a - b - 2c \rvert$$.
    - Nếu $$a - b - 2c = 0 \Rightarrow c = \frac{a - b}{2} \Rightarrow p = 2(a + b) \Rightarrow a + b = 1$$ (loại).
    - Nếu $$p \le \lvert a - b - 2c \rvert \le a + b + 2c \Rightarrow \sqrt{ab + c^2} \le c$$ (vô lí).

Vậy $$p$$ không thể là số nguyên tố.

## Bài 3

Ta có

$$\frac{x}{3 - yz} = \frac{2x}{6 - 2yz} \le \frac{2x}{6 - y^2 - z^2} = \frac{2x}{3 + x^2} \le \frac{1 + x^2}{3 + x^2}.$$

Tương tự ta có $$\frac{y}{3 - zx} \le \frac{1 + y^2}{3 + y^2}$$; $$\frac{z}{3 - xy} \le \frac{1 + z^2}{3 + z^2}$$.

Do đó

$$\frac{x}{3 - yz} + \frac{y}{3 - zx} + \frac{z}{3 - xy} \le \frac{1 + x^2}{3 + x^2} + \frac{1 + y^2}{3 + y^2} + \frac{1 + z^2}{3 + z^2}$$

$$= \frac{3 + x^2 - 2}{3 + x^2} + \frac{3 + y^2 - 2}{3 + y^2} + \frac{3 + z^2 - 2}{3 + z^2} = 3 - 2\left(\frac{1}{x^2 + 3} + \frac{1}{y^2 + 3} + \frac{1}{z^2 + 3}\right).$$

Ta có

$$\frac{1}{3 + x^2} + \frac{1}{3 + y^2} + \frac{1}{3 + z^2} \ge 3\frac{1}{\sqrt[3]{(3 + x^2)(3 + y^2)(3 + z^2)}}. \quad (1)$$

$$(3 + x^2) + (3 + y^2) + (3 + z^2) \ge 3\sqrt[3]{(3 + x^2)(3 + y^2)(3 + z^2)}. \quad (2)$$

Nhân theo vế của (1) với (2) ta có

$$\frac{1}{3 + x^2} + \frac{1}{3 + y^2} + \frac{1}{3 + z^2} \ge \frac{9}{x^2 + y^2 + z^2 + 9} = \frac{3}{4}.$$

Suy ra

$$\frac{x}{3 - yz} + \frac{y}{3 - zx} + \frac{z}{3 - xy} \le 3 - 2 \cdot \frac{3}{4} = \frac{3}{2}.$$

## Bài 4

<figure class="ttt-figure">
  <img src="/public/ttt/175/figures/loi-giai-de-thi-tuyen-sinh-lop-10-chuyen-ha-noi-fig1.svg" alt="Hình vẽ Bài 4 đề thi tuyển sinh lớp 10 chuyên Toán Hà Nội">
  <figcaption>Hình vẽ minh họa Bài 4.</figcaption>
</figure>

**1.** Gọi $$K$$ là giao điểm thứ hai của $$AI$$ với $$(O)$$. Suy ra $$F, O, K$$ thẳng hàng.

Vì $$F$$ là điểm chính giữa cung $$BC$$ nên $$FK \perp BC$$.

Lại có $$ID \perp BC$$ nên $$FK \parallel ID$$.

Ta có $$\widehat{DIK} = \widehat{FKI}$$; $$\widehat{FKI} = \widehat{FGA}$$ suy ra $$\widehat{DIK} = \widehat{FGA}$$.

Do đó $$\widehat{AIH} = \widehat{AGH}$$ (cùng bù với 2 góc bằng nhau).

Mà 2 góc này cùng chắn cung $$AH$$ nên tứ giác $$AIGH$$ nội tiếp $$\Rightarrow DI \cdot DH = DA \cdot DG$$.

Vì $$ACGB$$ là tứ giác nội tiếp $$\Rightarrow DA \cdot DG = DB \cdot DC$$.

Từ đó $$DI \cdot DH = DB \cdot DC$$.

Vậy $$IBHC$$ là tứ giác nội tiếp.

**2.** Ta chứng minh được $$K$$ là tâm đường tròn ngoại tiếp $$\triangle BIC$$.

Vì $$H$$ thuộc $$(K)$$ nên $$JH \perp ID \Rightarrow JH \parallel BC$$.

Do đó tứ giác $$BCJH$$ là hình thang.

Ta có hình thang $$BCJH$$ nội tiếp đường tròn $$(K)$$ nên hình thang $$BCJH$$ là hình thang cân.

Do đó $$BH = CJ$$.

**3.** Gọi $$M$$ là trung điểm của $$BC$$.

Ta có $$FK$$ là đường kính của $$(O)$$ nên $$FC^2 = FM \cdot FK$$.

Lại có $$FN \cdot FH = FC^2$$.

Suy ra $$FN \cdot FH = FM \cdot FK$$. Do đó tứ giác $$NMKH$$ nội tiếp.

Suy ra $$\widehat{NMF} = \widehat{NHK} = \widehat{HNK} = \widehat{HMK}$$. (1)

Mặt khác $$MK$$ là trục đối xứng của hình thang cân $$BCJH$$ (vì $$MK$$ vuông góc với $$BC$$ tại trung điểm $$M$$) nên $$\widehat{HMK} = \widehat{JMK}$$. (2)

Từ (1) và (2) suy ra $$\widehat{NMF} = \widehat{KMJ}$$.

Vậy $$N, M, J$$ thẳng hàng.

## Bài 5

Xét $$a_1, a_2, a_3, \dots, a_n$$ là $$n$$ số nguyên dương của tập $$S$$ thỏa mãn đề bài.

Giả sử $$a_1 < a_2 < \dots < a_n$$.

Ta có $$30(a_{i + 1} - a_i) \ge a_i a_{i + 1}$$ ($$\forall i = \overline{1, n - 1}$$).

Suy ra $$\frac{1}{a_i} - \frac{1}{a_{i + 1}} \ge \frac{1}{30}$$ ($$\forall i = \overline{1, n - 1}$$). (*)

Ta chứng minh (*) đúng với $$n \le 10$$.

Thật vậy giả sử ngược lại $$n \ge 11$$.

Từ (*) ta có $$\frac{1}{a_i} - \frac{1}{a_{i + 1}} \ge \frac{1}{30}$$ ($$\forall i = \overline{6, n - 1}$$).

$$\sum_{i = 6}^{n - 1}\left(\frac{1}{a_i} - \frac{1}{a_{i + 1}}\right) \ge \frac{n - 6}{30} \Rightarrow \frac{1}{a_6} - \frac{1}{a_n} \ge \frac{n - 6}{30}$$

$$\Rightarrow \frac{1}{6} \ge \frac{1}{a_6} \ge \frac{n - 6}{30} + \frac{1}{a_n} > \frac{n - 6}{30} \quad (\text{vì } a_6 \ge 6).$$

Suy ra $$n < 11$$ (vô lí). Vậy $$n \le 10$$.

Mặt khác, ta chỉ ra được tập $$S$$ có $$10$$ phần tử là $$S = \{1; 2; 3; 4; 5; 6; 8; 11; 18; 45\}$$. Từ đó, tập $$S$$ có thể có nhiều nhất là $$10$$ phần tử.
