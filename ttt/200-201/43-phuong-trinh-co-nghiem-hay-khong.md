---
layout: ttt_article
title: "Phương trình có nghiệm hay không? và Kết quả Lời giải đã đúng chưa? (TTT2 số 197+198)"
issue: "200-201"
section: "Sai ở đâu? Sửa cho đúng"
author: "Nguyễn Ngọc Hùng, Vi Mạnh Tường"
pages: "43"
order: 430
---

**NGUYỄN NGỌC HÙNG**  
*GV. THCS Hoàng Xuân Hãn, Đức Thọ, Hà Tĩnh*

**Bài toán.** Giải phương trình

$$
\sqrt{-x^3 - 2015x^2 + 4033x - 2017} + \sqrt{x + 2016} = \sqrt{2017}.
$$

*Một học sinh đã giải như sau:*

ĐKXĐ

$$
\begin{aligned}
\begin{cases}
-x^3 - 2015x^2 + 4033x - 2017 \ge 0 \\
x + 2016 \ge 0
\end{cases}
&\Leftrightarrow
\begin{cases}
x^3 + 2015x^2 - 4033x + 2017 \le 0 \\
x + 2016 \ge 0
\end{cases} \\
&\Leftrightarrow
\begin{cases}
(x - 1)^2(x + 2017) \le 0 \\
x + 2016 \ge 0
\end{cases}
\Leftrightarrow
\begin{cases}
x \le -2017 \\
x \ge -2016.
\end{cases}
\end{aligned}
$$

Từ ĐKXĐ ta có phương trình vô nghiệm.

*Các bạn hãy nhận xét xem lời giải trên có chỗ nào chưa ổn? Bạn hãy sửa lại cho đúng nhé!*

## Kết quả (TTT2 số 197+198): LỜI GIẢI ĐÃ ĐÚNG CHƯA?

**Lời giải sai lầm ở chỗ**

- Chưa chỉ ra được $$A$$ luôn lớn hơn $$11$$.
- $$8 \cdot (-1)^n \equiv 8 \pmod{11}$$ đồng dư thức này chỉ đúng khi $$n$$ là số chẵn mà trong lời giải chưa có lập luận nào chứng tỏ điều này.

**Sửa lại.**

- Với mọi số tự nhiên $$n \ge 1$$ ta có: $$A = 2^{3^{4n + 1}} + 3 > 2^3 + 3 = 11$$. Do đó $$A$$ luôn lớn hơn $$11$$ với mọi số tự nhiên $$n$$.
- Từ $$3^{4n + 1} = 5k + 3$$ ($$k \in \mathbb{N}^*$$) suy ra $$k$$ là số chẵn. Do đó $$8 \cdot (-1)^k \equiv 8 \pmod{11}$$.

**Nhận xét.** Đây là bài toán cần lập luận rất chặt chẽ, chính xác. Đã có nhiều học sinh tham gia sửa và hầu hết đều phát hiện điểm sai cơ bản, nhưng một số bạn không đưa ra được cách sửa đúng hoặc không phát hiện hết lỗi sai, thiếu, không chỉ ra điều kiện số $$A$$ luôn lớn hơn $$11$$ với mọi $$n$$ là số nguyên dương, mới dừng ở việc chỉ ra $$A$$ chia hết cho $$11$$ và đưa ra kết luận nên không đủ chặt chẽ.

Các bạn sau có lời giải tốt, đầy đủ và chặt chẽ được thưởng kì này: *Nguyễn Thanh Tuấn*, 8G, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Nguyễn Minh Vương*, 9A5, THCS Cầu Giấy, Q. Cầu Giấy, **Hà Nội**; *Nguyễn Phạm Thanh Nga*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**.

Các bạn sau phát hiện và sửa đúng, tuy nhiên còn thiếu việc chỉ ra $$A$$ lớn hơn hoặc bằng $$11$$: *Hoàng Đình Đức*, 8C; *Nguyễn Kim Mạnh*, 7D, THCS Lý Nhật Quang, Đô Lương; *Trần Chí Đạt*, 8G; *Bùi Hà Linh*, 9D; *Nguyễn Lê Hưng*, 9D; *Ngô Thị An Bình*, 8E; *Phan Hữu Cường*, 7B; *Đinh Xuân Linh*, 8A; *Phạm Việt Anh*, 9D; *Phan Quang Triết*, 7B, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Đỗ Ngọc Tiến*, 7A3; *Lê Công Nam*, 9A, THCS Lê Văn Thịnh, Gia Bình, **Bắc Ninh**; *Trần Như Quỳnh*, 9A3, THCS Lâm Thao, Lâm Thao; *Hoàng Minh Vũ*, 7D, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**.

Các bạn sau chỉ nêu được phần sai của lời giải mà chưa đưa ra lời giải đúng: *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**; *Đặng Quang Huy*, 8G, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Nguyễn Thế Sơn*, 9A1, THCS Vĩnh Yên, Vĩnh Yên; *Nguyễn Lê Đức Anh*, 9E, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**.

**VI MẠNH TƯỜNG**
