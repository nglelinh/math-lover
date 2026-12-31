---
layout: ttt_article
title: "Sai ở đâu? Sửa cho đúng: Lời giải có đúng không? & Kết quả: Lời giải chính xác chưa? (TTT2 số 187)"
slug: "24-sai-o-dau-sua-cho-dung"
section: "Sai ở đâu? Sửa cho đúng"
author: "Huỳnh Thanh Tâm, Vi Mạnh Tường"
issue: 190
month: 12
year: 2018
magazine_pages: "24"
lang: vi
permalink: /ttt/190/24-sai-o-dau-sua-cho-dung/
---

## Kì này: Lời giải có đúng không?

*Huỳnh Thanh Tâm (Bưu điện An Nhơn, Bình Định)*

**Bài toán.** Cho $$x$$ và $$y$$ là hai số dương thay đổi thỏa mãn $$x + \frac{1}{y} \le 1$$. Hãy tìm giá trị nhỏ nhất của biểu thức $$M = \frac{4}{x} + y$$.

*Lời giải.* Từ giả thiết, áp dụng bất đẳng thức AM–GM cho hai số dương ta có

$$1 \ge x + \frac{1}{y} \ge 2\sqrt{x \cdot \frac{1}{y}} \Rightarrow 1 \ge 2\sqrt{\frac{x}{y}}. \quad (1)$$

$$M = \frac{4}{x} + y \ge 2\sqrt{\frac{4}{x} \cdot y} = 4\sqrt{\frac{y}{x}}. \quad (2)$$

Nhân vế theo vế của hai bất đẳng thức cùng chiều $$(1)$$ và $$(2)$$ (vì cả hai vế đều dương) ta được $$M \ge 8$$.

Vậy giá trị nhỏ nhất của $$M$$ là $$8$$.

*Theo bạn, lời giải trên đã đúng chưa?*

## Kết quả (TTT2 số 187): Lời giải chính xác chưa?

Điểm không chính xác của lời giải bài toán đã cho trong kì trước là: Xác định sai điểm $$A$$, điểm $$B$$ và chưa tìm điều kiện để ba điểm $$A, B, O$$ trở thành ba đỉnh của tam giác.

*Sau đây là lời giải chính xác của bài toán.*

- Với $$x = 0$$ thì $$y = m - 2$$.
- Với $$y = 0$$ thì $$x = (m - 2)(m - 1)^2$$.

Do đó đồ thị hàm số đã cho là đường thẳng cắt trục $$Oy$$ tại $$B(0; \, m - 2)$$ và cắt trục $$Ox$$ tại $$A((m - 2)(m - 1)^2; \, 0)$$.

Ba điểm $$O, A, B$$ tạo thành một tam giác khi và chỉ khi $$A$$ và $$B$$ không trùng với điểm $$O$$.

$$\Leftrightarrow \begin{cases} m - 2 \ne 0 \\ (m - 2)(m - 1)^2 \ne 0 \end{cases} \Leftrightarrow \begin{cases} m \ne 2 \\ m \ne 1. \end{cases}$$

Vì tam giác $$OAB$$ vuông tại $$O$$ nên tam giác $$OAB$$ là tam giác vuông cân khi và chỉ khi $$OA = OB$$.

$$OA = OB \Leftrightarrow \lvert m - 2 \rvert (m - 1)^2 = \lvert m - 2 \rvert$$

$$\Leftrightarrow \lvert m - 2 \rvert \left[1 - (m - 1)^2\right] = 0$$

$$\Leftrightarrow \left[\begin{array}{l} m - 2 = 0 \\ (m - 1)^2 = 1 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} m = 2 \\ m - 1 = 1 \\ m - 1 = -1 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} m = 2 \\ m = 0. \end{array}\right.$$

Đối chiếu với điều kiện $$m \ne 1, \, m \ne 2$$, ta được $$m = 0$$.

Vậy $$m = 0$$ thỏa mãn điều kiện đề bài.

**Nhận xét.** Đây là bài toán không khó, tuy nhiên vẫn có học sinh không để ý xét trường hợp ít nhất một trong hai điểm $$A; B$$ có thể trùng với điểm $$O$$, khi đó tam giác $$OAB$$ suy biến thành một đoạn thẳng hoặc thành một điểm, tùy theo giá trị của tham số $$m$$. Các bạn phát hiện tốt và đã sửa lỗi sai, được thưởng là: *Nguyễn Ngân Giang*, 9A, THCS Lê Văn Thịnh, Gia Bình, **Bắc Ninh**; *Nguyễn Duy Khánh*, 7G, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**.

*Vi Mạnh Tường*
