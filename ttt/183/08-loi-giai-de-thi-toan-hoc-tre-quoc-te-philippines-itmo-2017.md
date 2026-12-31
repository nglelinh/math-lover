---
layout: ttt_article
title: "Lời giải Đề thi Toán học trẻ Quốc tế Philippines (ITMO) 2017"
issue: "183"
section: "Nhìn ra thế giới"
author: "ThS. Phùng Kim Dung; ThS. Cai Việt Long (Sưu tầm dịch và giới thiệu)"
pages: "8"
order: 80
---

*(Đề đăng trên TTT2 số 182)*

**1.** Ta có

$$
f(a) + f(1 - a) = \frac{9^a}{9^a + 3} + \frac{9^{1-a}}{9^{1-a} + 3} = \frac{9^a}{9^a + 3} + \frac{9 \cdot 9^{-a}}{9 \cdot 9^{-a} + 3}
$$

$$
= \frac{9^a}{9^a + 3} + \frac{3 \cdot 9^{-a}}{3 \cdot 9^{-a} + 1} = \frac{9^a}{9^a + 3} + \frac{3}{9^a + 3} = 1.
$$

Từ đó ta có

$$
f\left(\frac{1}{2017}\right) + f\left(\frac{2016}{2017}\right) = f\left(\frac{1}{2017}\right) + f\left(1 - \frac{1}{2017}\right) = 1;
$$

$$
f\left(\frac{2}{2017}\right) + f\left(\frac{2015}{2017}\right) = f\left(\frac{2}{2017}\right) + f\left(1 - \frac{2}{2017}\right) = 1;
$$

$$\ldots$$

$$
f\left(\frac{1008}{2017}\right) + f\left(\frac{1009}{2017}\right) = f\left(\frac{1008}{2017}\right) + f\left(1 - \frac{1008}{2017}\right) = 1.
$$

Do đó

$$
f\left(\frac{1}{2017}\right) + f\left(\frac{2}{2017}\right) + \ldots + f\left(\frac{2016}{2017}\right) = 1008.
$$

**2.**

<figure class="ttt-figure">
  <img src="/public/ttt/183/figures/08-loi-giai-de-thi-toan-hoc-tre-quoc-te-philippines-itmo-2017-fig1.svg" alt="Hình vẽ bài 2 ITMO 2017">
  <figcaption>Hình vẽ minh họa bài 2</figcaption>
</figure>

Từ đề bài ta có $$CP : PN : NM = 5 : 13 : 12$$ và $$BM = 2AM$$. $$(1)$$

Áp dụng định lí Menelaus cho tam giác $$MBC$$ và đường thẳng $$AN$$; tam giác $$ABQ$$ và đường thẳng $$CM$$; tam giác $$ANC$$ và đường thẳng $$PQ$$ ta được

$$
\frac{BQ}{CQ} \cdot \frac{CN}{MN} \cdot \frac{AM}{AB} = 1; \quad (2)
$$

$$
\frac{AM}{BM} \cdot \frac{BC}{QC} \cdot \frac{QN}{AN} = 1; \quad (3)
$$

$$
\frac{AQ}{NQ} \cdot \frac{NP}{CP} \cdot \frac{CL}{LA} = 1. \quad (4)
$$

Từ $$(1)$$, $$(2)$$ có $$\dfrac{BQ}{CQ} = 2$$. $$(5)$$

Từ $$(1)$$, $$(3)$$ và $$(5)$$ có $$\dfrac{QN}{AN} = \dfrac{2}{3}$$. $$(6)$$

Từ $$(1)$$, $$(4)$$ và $$(6)$$ suy ra $$\dfrac{CL}{LA} = \dfrac{2}{13}$$.

**3.** Ta có $$14^{2017} + 2^{2017} = 2^{2017}(7^{2017} + 1)$$ và $$7^{2017} = 7 \cdot (7^2)^{1008} \equiv 7 \pmod{8}$$. Suy ra

$$
7^{2017} + 1 \equiv 7 \cdot (7^2)^{1008} + 1 \equiv 7 + 1 = 8 \pmod{2^4}.
$$

Do đó $$14^{2017} + 2^{2017} \equiv 0 \pmod{2^{2020}}$$.

Đáp số: $$2020$$.

*(Kì sau đăng tiếp)*
