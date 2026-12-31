---
layout: ttt_article
title: "Bài toán \"Tăng, giảm giá\""
slug: "24-bai-toan-tang-giam-gia"
section: "Toán quanh ta"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh)"
issue: 187
month: 10
year: 2018
magazine_pages: "24"
lang: vi
permalink: /ttt/187/24-bai-toan-tang-giam-gia/
---

*Trong cuộc sống chúng ta hay gặp những thông báo về tăng giảm giá ở các cửa hàng bán sản phẩm. Từ đó dẫn đến những bài toán thực tế. Chúng ta nhớ lại công thức tính giá trị sau khi thay đổi:*

- *Giá một sản phẩm là $$a$$ đồng, nếu giảm giá $$b\%$$ ($$b < 100$$) thì giá tiền sản phẩm đó sau khi giảm giá là $$a - a \cdot b\% = a(1 - b\%)$$, nếu tăng giá $$c\%$$ thì giá tiền sản phẩm đó sau khi tăng giá là $$a(1 + c\%)$$.*

Sau đây là một số bài toán minh họa.

**Bài toán 1.** Một siêu thị điện máy tiến hành giảm giá chiếc ti vi, sau hai lần giảm giá, mỗi lần giảm $$20\%$$ so với giá trị thời điểm đó thì giá của chiếc ti vi còn là $$12\,800\,000$$ đồng. Tính giá tiền ban đầu của chiếc ti vi.

**Lời giải.** Gọi giá tiền ban đầu của chiếc ti vi là $$x$$ (đồng) ($$x > 0$$).

Giá tiền chiếc ti vi sau khi giảm giá lần thứ nhất là:

$$
x - x \cdot 20\% = x(1 - 20\%) = 0{,}8x \text{ (đồng)}.
$$

Giá tiền chiếc ti vi sau khi giảm giá lần thứ hai là:

$$
0{,}8x - 0{,}8x \cdot 20\% = 0{,}64x \text{ (đồng)}.
$$

Mà sau khi giảm giá $$2$$ lần thì giá của chiếc ti vi là $$12\,800\,000$$ đồng nên ta có

$$
0{,}64x = 12\,800\,000 \Leftrightarrow x = 20\,000\,000.
$$

Vậy giá ban đầu của chiếc ti vi là $$20\,000\,000$$ đồng.

**Bài toán 2.** Một cửa hàng lúc đầu bán giày đồng giá $$300\,000$$ đồng một đôi, về sau ông chủ tăng giá mỗi đôi giày. Sau hai lần tăng giá, mỗi lần tăng $$x\%$$ so với thời điểm đó thì giá mới của mỗi đôi giày là $$432\,000$$ đồng. Hãy tìm $$x$$.

**Lời giải.** Giả sử giá tiền một đôi giày lúc đầu là $$a$$ (đồng).

Sau lần tăng giá thứ nhất, giá tiền một đôi giày là $$a(1 + x\%)$$ (đồng).

Sau lần tăng giá thứ hai, giá tiền một đôi giày là

$$
a(1 + x\%) + a(1 + x\%) \cdot x\% = a(1 + x\%)^2 \text{ (đồng)}.
$$

Theo đề bài ta có $$a = 300\,000$$ và $$a(1 + x\%)^2 = 432\,000$$.

Do đó

$$
(1 + x\%)^2 = 432\,000 : 300\,000 = 1{,}44 \Leftrightarrow 1 + x\% = 1{,}2 \Leftrightarrow x\% = 0{,}2 \Leftrightarrow x = 20.
$$

Vậy $$x = 20$$.

## Bài tập vận dụng

Một cửa hàng bán quần áo, bán giá $$400\,000$$ đồng một cái áo. Chủ cửa hàng tăng giá sản phẩm lần thứ nhất là $$x\%$$, lần thứ hai giảm giá sản phẩm đi $$x\%$$ so với thời điểm đó. Sau $$2$$ lần thay đổi, giá của sản phẩm lúc này là $$396\,000$$ đồng. Hãy tìm $$x$$.
