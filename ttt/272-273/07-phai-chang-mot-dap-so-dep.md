---
layout: ttt_article
title: "Phải chăng một đáp số đẹp?"
issue: "272-273"
section: "Sai ở đâu? Sửa cho đúng"
author: "Huỳnh Thanh Tâm (Phường Bình Định, Gia Lai); Vi Mạnh Tường"
pages: "7"
permalink: /ttt/272-273/07-phai-chang-mot-dap-so-dep/
---

### Kì này: Phải chăng một đáp số đẹp?

*HUỲNH THANH TÂM (Phường Bình Định, Gia Lai)*

**Bài toán.** Tìm giá trị nhỏ nhất của biểu thức $$A = x^2 + y^2 - xy - x + y + 2026$$.

**Lời giải.** Ta có

$$A = \frac{1}{2}(2x^2 + 2y^2 - 2xy - 2x + 2y + 2) + 2025$$

$$A = \frac{1}{2}\left[(x - y)^2 + (x - 1)^2 + (y + 1)^2\right] + 2025 \ge 2025.$$

Vậy giá trị nhỏ nhất của biểu thức $$A$$ là 2025.

*Nếu lời giải trên là đúng thì quả thật đây là một bài toán cho đáp số đẹp! Bạn có nghĩ như vậy không?*

### Kết quả (TTT2 số 269+279): Đã là giá trị lớn nhất chưa?

**Phân tích.** Lời giải đã mắc sai lầm khi so sánh biểu thức $$HF \cdot HC$$ với đại lượng biến thiên $$\frac{DE^2}{4}$$ mà không phải với một hằng số. Sai lầm này thường hay mắc phải khi giải toán cực trị.

**Lời giải hoàn chỉnh.** Dễ thấy $$\triangle EDB = \triangle CDH$$ (g.c.g) nên $$DB = DH$$.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/07-phai-chang-mot-dap-so-dep-fig1.svg" alt="Nửa đường tròn đường kính BC với các điểm O, D, E, F, H, A">
  <figcaption>Hình vẽ minh họa cho lời giải hoàn chỉnh</figcaption>
</figure>

Đặt $$BC = x$$, $$DB = DH = y$$, ta có

$$HE = DE - DH = DC - DH = (x - y) - y = x - 2y.$$

Các tam giác $$EFH$$ và $$CDH$$ đồng dạng nên

$$HF \cdot HC = HD \cdot HE = y(x - 2y) = \frac{2y(x - 2y)}{2} \le \frac{(2y + x - 2y)^2}{8} = \frac{x^2}{8} = \frac{BC^2}{8}.$$

Dấu đẳng thức xảy ra khi $$2y = x - 2y$$ hay $$y = \frac{x}{4}$$, suy ra $$BD = \frac{BC}{4}$$.

Vậy giá trị lớn nhất của biểu thức $$HF \cdot HC$$ là $$\frac{BC^2}{8}$$ khi điểm $$D$$ cách điểm $$B$$ một đoạn bằng $$\frac{BC}{4}$$.

**Nhận xét.** Các bạn sau có lời giải đúng, được thưởng kì này: *Lê Quang Huy*, 9A1, THCS Nguyễn Hiền, Nam Ninh, **Ninh Bình**; *Hoàng Lê Anh Tuấn*, 9A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**.

*VI MẠNH TƯỜNG*
