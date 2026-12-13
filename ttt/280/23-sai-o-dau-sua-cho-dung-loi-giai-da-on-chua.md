---
layout: ttt_article
title: "Lời giải đã ổn chưa? & Kết quả Có sơ suất nào không? (TTT2 số 277)"
issue: "280"
section: "Sai ở đâu? Sửa cho đúng"
author: "Nguyễn Tấn Ngọc (Trường THCS Bình Định, Gia Lai), Vi Mạnh Tường"
pages: "23"
order: 23
permalink: /ttt/280/23-sai-o-dau-sua-cho-dung-loi-giai-da-on-chua/
---

## Lời giải đã ổn chưa?

*NGUYỄN TẤN NGỌC (Trường THCS Bình Định, Gia Lai)*

**Bài toán.** Tìm giá trị nhỏ nhất của biểu thức

$$
A = \frac{x^2 + 4x + 7y + 2014\sqrt{xy} + 2024\sqrt{y} + 2028}{\sqrt{xy} + \sqrt{y} + 1}.
$$

**Lời giải.** Điều kiện để biểu thức $$A$$ xác định là $$xy \ge 0$$ và $$y \ge 0$$ hay $$x \ge 0$$ và $$y \ge 0$$.

Khi đó $$\sqrt{xy} + \sqrt{y} + 1 > 0$$, biến đổi ta được

$$
A = \frac{(x - 1)^2 + 6(\sqrt{x} - \sqrt{y})^2 + (\sqrt{y} - 1)^2}{\sqrt{xy} + \sqrt{y} + 1} + 2026.
$$

Suy ra $$A \ge 2026$$. Dấu đẳng thức xảy ra khi $$x = y = 1$$.

Vậy giá trị nhỏ nhất của $$A$$ là 2026 và đạt được giá trị này khi $$x = y = 1$$.

*Theo bạn, lời giải trên đã ổn chưa?*

## Kết quả (TTT2 số 277): Có sơ suất nào không?

**Phân tích.** Ta thấy $$S_{APQ} = \frac{1}{4}AH^2$$ khi và chỉ khi $$M \equiv H$$ và $$AM = PQ$$ khi đó $$AM$$ và $$PQ$$ là hai đường kính vuông góc nhau của đường tròn ngoại tiếp tứ giác $$APMQ$$ nên tam giác $$APQ$$ vuông cân tại $$A$$, kéo theo tam giác $$ABC$$ vuông cân tại $$A$$, trái với giả thiết.

**Lời giải đúng.** Gọi $$I$$ là trung điểm của $$AM$$ thì $$PQ$$ vuông góc với $$AM$$ tại $$I$$. Kẻ $$AH$$ vuông góc với cạnh huyền $$BC$$ tại $$H$$ thì $$H$$ là điểm cố định.

<figure class="ttt-figure">
  <img src="/public/ttt/280/figures/23-sai-o-dau-sua-cho-dung-loi-giai-da-on-chua-fig1.svg" alt="Hình vẽ lời giải đúng Có sơ suất nào không">
  <figcaption>Hình vẽ minh họa lời giải đúng bài toán “Có sơ suất nào không?”.</figcaption>
</figure>

Vì các tam giác $$APQ$$ và $$ABC$$ đồng dạng nên

$$
\frac{S_{APQ}}{S_{ABC}} = \left(\frac{AI}{AH}\right)^2 = \left(\frac{AM}{2AH}\right)^2 \ge \left(\frac{AH}{2AH}\right)^2 = \frac{1}{4}.
$$

Suy ra $$S_{APQ} \ge \frac{1}{4}S_{ABC}$$ (không đổi).

Dấu đẳng thức xảy ra khi và chỉ khi $$M$$ trùng với $$H$$.

Vậy tam giác $$APQ$$ có diện tích nhỏ nhất là $$\frac{1}{4}S_{ABC}$$ và đạt được giá trị này khi $$M$$ trùng với $$H$$.

**Nhận xét.** Các bạn sau chỉ ra được lỗi sai và đưa ra lời giải đúng: *Nguyễn Thế Minh, Nguyễn Tuấn Thành*, 8A1, THCS Nguyễn Đăng Đạo, Kinh Bắc, **Bắc Ninh**; *Phùng Quang Minh*, 8K, THCS Trần Mai Ninh, Hạc Thành, **Thanh Hóa**; *Nguyễn Đức Nhân*, 8C, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**; *Hoàng Lê Anh Tuấn*, 9A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**.

*VI MẠNH TƯỜNG*
