---
layout: ttt_article
title: "Chứng minh ba số là số đo ba cạnh của một tam giác"
issue: "149-150"
order: 360
pages: "36"
section: "Bạn đọc phát hiện"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh)"
---

Các bài toán về bất đẳng thức liên quan đến tam giác rất đa dạng và phong phú. Trong bài viết này, chúng tôi bổ sung một số bài toán chứng minh ba số là số đo ba cạnh của một tam giác.

## Bài toán 1

Cho $$a, b, c$$ là độ dài ba cạnh của một tam giác. Chứng minh rằng các bộ số sau là số đo ba cạnh của một tam giác:

a) $$\frac{1}{a + b}, \frac{1}{b + c}, \frac{1}{c + a}$$;

b) $$\sqrt[n]{a}, \sqrt[n]{b}, \sqrt[n]{c}$$ (với $$n \in \mathbb{N}$$, $$n \ge 2$$).

**Hướng dẫn giải.**

a) Ta có

$$\frac{1}{a + b} + \frac{1}{b + c} > \frac{1}{a + b + c} + \frac{1}{a + b + c} = \frac{2}{a + b + c} > \frac{2}{a + (a + c) + c} = \frac{1}{a + c}.$$

b) Không mất tổng quát, giả sử $$a \ge b$$, $$a \ge c$$. Suy ra $$\sqrt[n]{a} \ge \sqrt[n]{b}$$, $$\sqrt[n]{a} \ge \sqrt[n]{c}$$.

Ta cần chứng minh $$\sqrt[n]{b} + \sqrt[n]{c} > \sqrt[n]{a}$$.

Thật vậy, vì $$0 < \frac{b}{a} \le 1$$, $$0 < \frac{c}{a} \le 1$$ nên

$$\sqrt[n]{\frac{b}{a}} \ge \frac{b}{a}, \quad \sqrt[n]{\frac{c}{a}} \ge \frac{c}{a}.$$

Do đó

$$\sqrt[n]{\frac{b}{a}} + \sqrt[n]{\frac{c}{a}} \ge \frac{b}{a} + \frac{c}{a} = \frac{b + c}{a} > 1 \Rightarrow \sqrt[n]{b} + \sqrt[n]{c} > \sqrt[n]{a}.$$

**Nhận xét.** Từ bài toán trên, ta suy ra bộ số

$$\frac{1}{\sqrt[n]{a} + \sqrt[n]{b}}, \quad \frac{1}{\sqrt[n]{b} + \sqrt[n]{c}}, \quad \frac{1}{\sqrt[n]{c} + \sqrt[n]{a}}$$

cũng là số đo ba cạnh của một tam giác.

## Bài toán 2

Cho tam giác $$ABC$$ có ba đường trung tuyến $$AM, BN, CP$$ cắt nhau tại $$G$$. Đặt $$GA = x$$, $$GB = y$$, $$GC = z$$, $$AM = m$$, $$BN = n$$, $$CP = p$$. Chứng minh rằng các bộ số $$(x, y, z)$$ và $$(m, n, p)$$ là số đo ba cạnh của một tam giác.

**Hướng dẫn giải.** Dựng hình bình hành $$BGCD$$ (*Bạn đọc tự vẽ hình*).

Vì $$DG + GB > BD$$ nên $$x + y > z$$.

Từ đó suy ra $$\frac{3}{2}x + \frac{3}{2}y > \frac{3}{2}z$$ hay $$m + n > p$$.

## Bài toán 3

Cho tam giác $$ABC$$ nhọn. Chứng minh rằng các bộ số $$(\sin A, \sin B, \sin C)$$, $$(a\sin A, b\sin B, c\sin C)$$ và $$(a\cos A, b\cos B, c\cos C)$$ là số đo ba cạnh của một tam giác, với $$a = BC$$, $$b = CA$$ và $$c = AB$$.

**Hướng dẫn giải.** Áp dụng định lí hàm sin ta có

$$\sin A = \frac{a}{2R}, \quad \sin B = \frac{b}{2R}, \quad \sin C = \frac{c}{2R},$$

với $$R$$ là bán kính đường tròn ngoại tiếp $$\Delta ABC$$. Từ đó suy ra

$$\sin A + \sin B = \frac{a + b}{2R} > \frac{c}{2R} = \sin C$$

và

$$a\sin A + b\sin B = \frac{a^2 + b^2}{2R} > \frac{c^2}{2R} = c\sin C.$$

Gọi $$AD, BE, CF$$ là các đường cao của $$\Delta ABC$$. Ta chứng minh được $$EF = a\cos A$$, $$FD = b\cos B$$, $$DE = c\cos C$$. Từ đó $$a\cos A + b\cos B > c\cos C$$.

## Bài toán 4

Cho $$M$$ là điểm nằm trong tam giác $$ABC$$ nhọn. Chứng minh rằng bộ số $$(MA\sin A, MB\sin B, MC\sin C)$$ là số đo ba cạnh của một tam giác.

**Hướng dẫn giải.** Gọi $$D, E, F$$ là chân đường vuông góc hạ từ $$M$$ xuống $$BC, CA, AB$$ (*Bạn đọc tự vẽ hình*).

Ta chứng minh được $$EF = MA\sin A$$, $$FD = MB\sin B$$, $$DE = MC\sin C$$. Từ đó $$MA\sin A + MB\sin B > MC\sin C$$.

## Bài toán 5

Cho $$a, b, c$$ là ba số thực dương thỏa mãn $$a(b - c)^2 + b(c - a)^2 + c(a - b)^2 > a^3 + b^3 + c^3$$. Chứng minh rằng bộ số $$(a, b, c)$$ là số đo ba cạnh của một tam giác.

**Hướng dẫn giải.** Biến đổi bất đẳng thức đã cho thành $$(a + b - c)(b + c - a)(c + a - b) > 0$$.

Từ đó, nếu $$a \ge b$$, $$a \ge c$$ thì $$a + b - c > 0$$, $$c + a - b > 0$$. Suy ra $$b + c - a > 0$$.

## Bài tập

**Bài 1.** Cho $$M$$ là điểm nằm trong tam giác đều $$ABC$$. Chứng minh rằng bộ số $$(MA, MB, MC)$$ là số đo ba cạnh của một tam giác.

**Bài 2.** Cho $$a, b, c > 0$$ và thỏa mãn

$$\frac{a^2 + b^2 - c^2}{2ab} + \frac{b^2 + c^2 - a^2}{2bc} + \frac{c^2 + a^2 - b^2}{2ca} > 1.$$

Chứng minh rằng bộ số $$(a, b, c)$$ là số đo ba cạnh của một tam giác.
