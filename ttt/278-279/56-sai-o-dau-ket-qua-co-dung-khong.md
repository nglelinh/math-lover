---
layout: ttt_article
title: "Sai ở đâu? Sửa cho đúng: Kết quả có đúng không? — Kết quả (TTT2 số 276): Có lời giải nào đúng không?"
issue: "278-279"
section: "Sai ở đâu? Sửa cho đúng"
author: "Nguyễn Thanh Giang (Trường THPT chuyên Hưng Yên); Vi Mạnh Tường"
pages: "56"
order: 56
permalink: /ttt/278-279/56-sai-o-dau-ket-qua-co-dung-khong/
---

## Kì này: Kết quả có đúng không?

**Bài toán.** Cho hai hộp kín, hộp thứ nhất có chứa $$8$$ chiếc thẻ được đánh số từ $$1$$ đến $$8$$, hộp thứ hai có chứa $$12$$ chiếc thẻ được đánh số từ $$1$$ đến $$12$$. Các thẻ có kích thước như nhau. Chọn ngẫu nhiên từ mỗi hộp một thẻ. Tính xác suất chọn được hai thẻ mà tích của hai số trên thẻ là một số chia hết cho $$7$$.

**Lời giải.** Phép thử có số phần tử không gian mẫu là $$n(\Omega) = 8 \cdot 12 = 96$$.

Gọi biến cố $$A$$: “Chọn ngẫu nhiên mỗi hộp một thẻ được hai thẻ có tích hai số trên thẻ là số chia hết cho $$7$$”.

Để tích hai số trên thẻ là một số chia hết cho $$7$$ thì ít nhất trong hai thẻ phải có một số chia hết cho $$7$$.

Trong mỗi hộp chỉ có một số $$7$$ chia hết cho $$7$$. Chọn thẻ số $$7$$ từ hộp thứ nhất, có $$12$$ cách chọn một thẻ bất kì từ hộp thứ hai. Chọn thẻ số $$7$$ từ hộp thứ $$2$$, có $$8$$ cách chọn một thẻ bất kì từ hộp thứ nhất.

Do đó số kết quả thuận lợi cho biến cố $$A$$ là $$n(A) = 12 + 8 = 20$$.

Vậy xác suất cần tìm là

$$
P(A) = \frac{n(A)}{n(\Omega)} = \frac{20}{96} = \frac{5}{24}.
$$

*Theo bạn, kết quả trên có đúng không?*

**Nguyễn Thanh Giang** *(Trường THPT chuyên Hưng Yên)*

## Kết quả (TTT2 số 276): Có lời giải nào đúng không?

**Phân tích.** Với bài toán đã cho, khi ta suy ra được $$S > 0$$ hoặc $$S \ge 3x + 2025$$ vẫn chưa đủ căn cứ để khẳng định $$S$$ không có giá trị nhỏ nhất. Nhiệm vụ của chúng ta là chỉ ra các giá trị của biến $$x$$ mà ở đó $$S$$ không nhỏ hơn một hằng số. Lời giải sau đây sẽ làm sáng tỏ điều này.

**Lời giải đúng.** Ta có

$$
S = \lvert x + 2026 \rvert + 2\left\lvert x - \frac{1}{2} \right\rvert = \lvert x + 2026 \rvert + \left\lvert \frac{1}{2} - x \right\rvert + \left\lvert x - \frac{1}{2} \right\rvert \ge x + 2026 + \frac{1}{2} - x + 0 = \frac{4053}{2}.
$$

$$S = \dfrac{4053}{2}$$ khi $$x = \dfrac{1}{2}$$.

Vậy giá trị nhỏ nhất của $$S$$ là $$\dfrac{4053}{2}$$.

**Nhận xét.** Các bạn sau có lời giải đúng: *Nguyễn Thế Minh*, *Nguyễn Tuấn Thành*, 8A1, THCS Nguyễn Đăng Đạo, Kinh Bắc, **Bắc Ninh**; *Chu Ngọc Ánh*, *Nguyễn Thanh Mai*, 9A, THCS Lý Nam Đế, Vạn Xuân, **Phú Thọ**; *Phùng Quang Minh*, 8K, THCS Trần Mai Ninh, Hạc Thành; *Mai Thiện Ân*, 9B, THCS Chu Văn An, Nga Sơn, **Thanh Hóa**.

**Vi Mạnh Tường**
