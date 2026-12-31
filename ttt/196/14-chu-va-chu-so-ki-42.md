---
layout: ttt_article
title: "Chữ và chữ số Kì 42 & Kết quả Kì 40 (TTT2 số 194)"
issue: "196"
order: 140
pages: "14"
section: "Chữ và chữ số"
author: "Phượng Vỹ, TTT"
---

## Kì này: Kì 42

Tìm số nhỏ nhất trong các số có ba chữ số $$\overline{ABC}$$. Biết rằng số trung bình cộng của các số $$\overline{ABC},\; \overline{ACB},\; \overline{BAC},\; \overline{BCA},\; \overline{CAB},\; \overline{CBA}$$ có chữ số hàng đơn vị là $$1$$.

*PHƯỢNG VỸ (Sưu tầm và giới thiệu)*

## Kết quả: Kì 40 (TTT2 số 194)

Ta có đẳng thức

$$
\overline{HA} \times \overline{HA} \times \overline{HA} = \overline{HANOI}.
$$

Đặt $$x = \overline{HA},\; y = \overline{NOI}$$. Theo bài ra ta có

$$
x^3 = x \times 1000 + y, \quad \text{với } x, y \in \mathbb{N},\; 10 \le x \le 99,\; 0 \le y \le 999.
$$

Vì $$y \ge 0$$ nên $$x^3 = 1000x + y \ge 1000x \Rightarrow x^2 \ge 1000 > 961 = 31^2 \Rightarrow x \ge 32$$.

Vì $$y \le 999$$ nên $$x^3 - 1000x \le 999$$. $$(1)$$

Nếu $$x \ge 33$$ thì

$$
x^3 - 1000x = x(x^2 - 1000) \ge 33 \times 89 = 2937 > 999 \quad \text{(mâu thuẫn với } (1)\text{)}.
$$

Suy ra $$32 \le x \le 32$$ hay $$x = 32$$.

Với $$x = 32$$ ta có

$$
32 \times 32 \times 32 = 32768 = 32 \times 1000 + 768.
$$

Vậy $$H = 3,\; A = 2,\; N = 7,\; O = 6,\; I = 8$$.

**Nhận xét.** *(Tài trợ bởi Văn phòng phẩm Hồng Hà)* Lời giải trên của bạn *Lê Vũ Quang*, 6D, THCS Nhữ Bá Sỹ, Thị trấn Bút Sơn, Hoằng Hóa, **Thanh Hóa**. Ngoài bạn Quang, các bạn sau đây có lời giải tốt được thưởng kì này: *Nguyễn Hữu Tuấn Anh*, 6C, THCS Nguyễn Cao, Việt Hùng, Quế Võ, **Bắc Ninh**; *Phạm Vũ Hoàng*, 8A, THCS Lý Tự Trọng, Bình Xuyên, **Vĩnh Phúc**; *Đỗ Ngọc Tiến*, 6A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Vũ Trà My*, 6A1, THCS Giấy Phong Châu, Phù Ninh, **Phú Thọ**; *Nguyễn Hoàng Nguyên*, 7A, THCS Xuân Diệu, Can Lộc, **Hà Tĩnh**.

Các bạn sau có lời giải đúng được khen kì này: *Trần Công Ninh*, 8A4, THCS Giấy Phong Châu, Phù Ninh, **Phú Thọ**; *Ngô Hữu Hoàng*, 9C, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**.

*TTT*
