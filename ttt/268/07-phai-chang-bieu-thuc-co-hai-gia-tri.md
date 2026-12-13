---
layout: ttt_article
title: "Phải chăng biểu thức có hai giá trị?"
issue: "268"
section: "Sai ở đâu? Sửa cho đúng"
author: "Trần Thanh Hưng (Trường THCS Võ Trứ, Tuy An, Phú Yên)"
pages: "7"
permalink: /ttt/268/07-phai-chang-bieu-thuc-co-hai-gia-tri/
---

## Kì này: Phải chăng biểu thức có hai giá trị?

**Bài toán.** Giả sử $$a, b$$ là hai số thực thỏa mãn

$$
ab + \sqrt{ab + 1} + \sqrt{a^2 + b}\sqrt{b^2 + a} = 0.
$$

Tìm giá trị của biểu thức $$S = a\sqrt{b^2 + a} + b\sqrt{a^2 + b}$$.

**Lời giải.** Điều kiện xác định: $$ab \ge -1, a^2 \ge -b, b^2 \ge -a$$.

Ta có:

$$
ab + \sqrt{ab + 1} + \sqrt{a^2 + b}\sqrt{b^2 + a} = 0 \Leftrightarrow \sqrt{ab + 1} + \sqrt{(a^2 + b)(b^2 + a)} = -ab \Rightarrow ab < 0.
$$

Hơn nữa ta cũng có:

$$
\sqrt{(a^2 + b)(b^2 + a)} = -\sqrt{ab + 1} - ab
$$

$$
\Rightarrow a^3 + b^3 + a^2 b^2 + ab = ab + 1 + 2ab\sqrt{ab + 1} + a^2 b^2
$$

$$
\Leftrightarrow a^3 + b^3 = 2ab\sqrt{ab + 1} + 1.
$$

Do đó:

$$
S^2 = \left(a\sqrt{b^2 + a} + b\sqrt{a^2 + b}\right)^2 = a^3 + b^3 + 2ab\sqrt{(a^2 + b)(b^2 + a)} + 2a^2 b^2
$$

$$
= 2ab\sqrt{ab + 1} + 1 + 2ab\left(-\sqrt{ab + 1} - ab\right) + 2a^2 b^2 = 1.
$$

Suy ra $$S = 1$$ hoặc $$S = -1$$.

*Phải chăng biểu thức $$S$$ có hai giá trị?*

*Trần Thanh Hưng (Trường THCS Võ Trứ, Tuy An, Phú Yên)*

## Kết quả (TTT2 số 266): Lời giải có đúng không?

**Phân tích.** Phép biến đổi trong lời giải đã làm mất nghiệm $$x = 1, x = 2$$.

**Lời giải đúng.**

$$
(x - 3)\sqrt{x^2 - 3x + 2} \ge 0 \Leftrightarrow \left[\begin{array}{l} (x - 3)\sqrt{x^2 - 3x + 2} = 0 \\ (x - 3)\sqrt{x^2 - 3x + 2} > 0. \end{array}\right.
$$

- Với $$(x - 3)\sqrt{x^2 - 3x + 2} = 0$$ ta được nghiệm $$x = 1, x = 2, x = 3$$.
- Với $$(x - 3)\sqrt{x^2 - 3x + 2} > 0$$ ta có:

$$
\begin{cases} x - 3 > 0 \\ x^2 - 3x + 2 > 0 \end{cases} \Leftrightarrow \begin{cases} x > 3 \\ x < 1,\ x > 2 \end{cases} \Leftrightarrow x > 3.
$$

Vậy các số thực $$x$$ thỏa mãn là $$x = 1, x = 2$$ và $$x \ge 3$$.

**Nhận xét.** Các bạn sau đưa ra lời giải đúng, được thưởng kì này: *Nguyễn Hữu An Bình*, *Nguyễn Thị Huệ Phương*, 7A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Hoàng Hiệp*, 9E, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Trần Anh Đức*, 8A3, THCS Vũ Duệ, Lâm Thao, **Phú Thọ**; *Vương Thị Hải Châu*, 8C, THCS Bạch Liêu, Yên Thành, **Nghệ An**.

*Vi Mạnh Tường*
