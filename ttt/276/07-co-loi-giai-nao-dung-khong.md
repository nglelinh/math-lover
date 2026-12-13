---
layout: ttt_article
title: "Có lời giải nào đúng không?"
issue: "276"
section: "Sai ở đâu? Sửa cho đúng"
author: "Nguyễn Tấn Ngọc (Trường THCS Bình Định, Gia Lai); Vi Mạnh Tường"
pages: "7"
permalink: /ttt/276/07-co-loi-giai-nao-dung-khong/
---

### Kì này: Có lời giải nào đúng không?

*NGUYỄN TẤN NGỌC (Trường THCS Bình Định, Gia Lai)*

**Bài toán.** Tìm giá trị nhỏ nhất (nếu có) của biểu thức $$S = \lvert x + 2026 \rvert + \lvert 2x - 1 \rvert$$.

**Lời giải 1.** Dễ thấy $$S \ge 0$$. Tuy nhiên không tồn tại giá trị của $$x$$ để dấu đẳng thức xảy ra. Do đó $$S > 0$$, suy ra $$S$$ không có giá trị nhỏ nhất.

**Lời giải 2.** Vì $$\lvert x + 2026 \rvert \ge x + 2026$$, $$\lvert 2x - 1 \rvert \ge 2x - 1$$.

Suy ra $$S \ge 3x + 2025$$.

Do $$3x + 2025$$ là đa thức bậc nhất một biến nên không có giá trị nhỏ nhất, suy ra $$S$$ cũng không có giá trị nhỏ nhất.

*Theo bạn, có lời giải nào đúng không? Lời giải của bạn thế nào?*

### Kết quả (TTT2 số 274): Lời giải đã đúng chưa?

**Phân tích.** Lời giải đưa ra sai ở chỗ giá trị nhỏ nhất của $$T$$ là $$-7$$ khi $$m = -\frac{1}{2}$$. Tuy nhiên với $$m = -\frac{1}{2}$$ thì $$\Delta' < 0$$, tức là phương trình đã cho vô nghiệm. Ngoài ra, cũng cần lưu ý thêm, sau khi nhận thấy $$m = -\frac{1}{2}$$ không thỏa mãn điều kiện có nghiệm của phương trình, từ đó kết luận biểu thức $$T = x_1^2 + x_2^2$$ không có giá trị nhỏ nhất. Kết luận này cũng không đúng.

**Lời giải đúng.** Điều kiện để phương trình có nghiệm là $$\Delta' = m^2 + 2m - 3 \ge 0$$, suy ra $$m \le -3$$ hoặc $$m \ge 1$$.

Theo định lí Vi-ét ta có $$x_1 + x_2 = 2m$$, $$x_1 x_2 = -2m + 3$$.

Do đó

$$T = x_1^2 + x_2^2 = (x_1 + x_2)^2 - 2x_1 x_2 = 4m^2 + 4m - 6.$$

Nếu $$m \ge 1$$ thì $$T \ge 4 \cdot 1^2 + 4 \cdot 1 - 6 = 2$$. Đẳng thức xảy ra khi $$m = 1$$.

Nếu $$m \le -3$$ thì $$2m + 1 \le -5$$, lúc này

$$T = (2m + 1)^2 - 7 \ge 5^2 - 7 = 18.$$

Đẳng thức xảy ra khi $$m = -3$$.

Vậy giá trị nhỏ nhất của $$T$$ là 2 khi $$m = 1$$.

**Nhận xét.** Các bạn sau có lời giải đúng: *Quan Kỳ Gia Huy*, 9A1, THCS Nguyễn Đăng Đạo, Kinh Bắc; *Nguyễn Phước Sang*, *Vũ Bá Toản*, 9A1, THCS Lê Văn Thịnh, Gia Bình, **Bắc Ninh**; *Lê Quang Huy*, 9A1, THCS Nguyễn Hiền, Nam Ninh, **Ninh Bình**; *Thái Hữu Đạt*, 8A, *Vương Thị Hải Châu*, 9C, THCS Bạch Liêu, Yên Thành, **Nghệ An**.

*VI MẠNH TƯỜNG*
