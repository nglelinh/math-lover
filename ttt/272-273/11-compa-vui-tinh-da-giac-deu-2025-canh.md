---
layout: ttt_article
title: "Compa vui... tính — Đa giác đều 2025 cạnh"
issue: "272-273"
section: "Compa vui... tính"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh) & Quang Anh"
pages: "11"
order: 110
month: 11
year: 2025
lang: vi
permalink: /ttt/272-273/11-compa-vui-tinh-da-giac-deu-2025-canh/
---

## Kì này: ĐA GIÁC ĐỀU 2025 CẠNH

**Bài toán.** Trong đa giác đều $$2025$$ cạnh ta chọn ra $$811$$ đỉnh. Hãy chứng tỏ rằng có ba đỉnh trong các đỉnh đã chọn là ba đỉnh của một tam giác cân.

**NGUYỄN ĐỨC TẤN** *(TP. Hồ Chí Minh)*

## Kết quả (TTT2 số 269+270): CÓ LÀ SỐ NGUYÊN KHÔNG?

**Lời giải.** Từ $$x^n = 2025^n + 2026^n$$ suy ra $$x^n > 2026^n$$.

Ta cũng có $$n > 2025$$ và $$2026^{n-1} > 2025^{n-1}$$ nên $$n \cdot 2026^{n-1} > 2025^n$$.

Từ đó ta có

$$
\begin{aligned}
2027^n &= (2026 + 1)^n \\
&= 2026^n + n \cdot 2026^{n-1} + \dots + n \cdot 2026 + 1 \\
&> 2026^n + 2025^n = x^n.
\end{aligned}
$$

Vậy $$2026^n < x^n < 2027^n$$, suy ra $$2026 < \lvert x \rvert < 2027$$ nên $$x$$ không là số nguyên.

**Nhận xét.** Một số bạn mắc sai lầm là từ $$x^n > 2026^n$$ suy ra $$x > 2026$$. Điều này là không hoàn toàn đúng vì khi $$n$$ là số nguyên dương chẵn thì $$x$$ cũng có thể là số âm. Các bạn sau có lời giải tốt: *Đặng Văn Hoàng*, 7A1, THCS Quán Hành, Nghi Lộc; *Lưu Khánh Nhật*, *Nguyễn Khánh Ngọc*, 8E, THCS Đặng Thai Mai, phường Trường Vinh, **Nghệ An**.

*QUANG ANH*
