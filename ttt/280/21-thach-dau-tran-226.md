---
layout: ttt_article
title: "Trận đấu thứ hai trăm hai mươi sáu & Kết quả Trận đấu thứ hai trăm hai mươi tư (TTT2 số 277)"
issue: "280"
section: "Thách đấu"
author: "Võ Quốc Bá Cẩn"
pages: "21"
order: 21
permalink: /ttt/280/21-thach-dau-tran-226/
---

## Trận đấu thứ hai trăm hai mươi sáu

**Người thách đấu:** Võ Quốc Bá Cẩn (Trường Archimedes Academy, Yên Hòa, Hà Nội).

**Bài toán thách đấu:** Trên đường tròn có viết $$n \ge 2$$ số nguyên dương thỏa mãn tích của hai số liên tiếp bất kì đều nhỏ hơn 2026. Tìm giá trị lớn nhất của $$n$$.

## Kết quả Trận đấu thứ hai trăm hai mươi tư (TTT2 số 277)

**Đề bài.** Cho tập $$A$$ có các phần tử là số thực thỏa mãn:

i) $$2 \in A$$.

ii) Với mọi $$x \in A$$ mà $$x \neq 0$$ và $$x \neq 1$$ thì $$\frac{x + 1}{x} \in A$$ và $$\frac{2x - 1}{x - 1} \in A$$.

Hỏi số $$\frac{2026}{2025}$$ có thuộc tập $$A$$ hay không?

**Lời giải.** Ta sẽ chứng minh mọi số hữu tỉ lớn hơn 1 đều thuộc tập $$A$$. Thật vậy, giả sử khẳng định này không đúng. Khi đó, gọi $$\frac{p}{q}$$ (với $$p, q$$ là các số nguyên dương, $$p > q$$) là số có tử số nhỏ nhất không thuộc tập $$A$$. Rõ ràng $$\frac{p}{q} \neq 2$$, tức $$p \neq 2q$$.

Ta thấy: Nếu $$\frac{q}{p - q} \in A$$ thì theo tính chất của tập $$A$$, ta có

$$
\frac{p}{q} = \frac{\frac{q}{p - q} + 1}{\frac{q}{p - q}} \in A,
$$

mâu thuẫn.

Nếu $$\frac{p - q}{p - 2q} \in A$$ thì theo tính chất của tập $$A$$, ta có

$$
\frac{p}{q} = \frac{2 \cdot \frac{p - q}{p - 2q} - 1}{\frac{p - q}{p - 2q} - 1} \in A,
$$

mâu thuẫn.

Do đó, cả hai số $$\frac{q}{p - q}$$, $$\frac{p - q}{p - 2q}$$ đều không thuộc tập $$A$$.

Nếu $$q < p < 2q$$, thì $$\frac{q}{p - q}$$ là số hữu tỉ lớn hơn 1, có tử số nhỏ hơn $$p$$ và không thuộc tập $$A$$, mâu thuẫn với cách chọn số $$\frac{p}{q}$$.

Như vậy $$p > 2q$$. Tuy nhiên, điều này sẽ dẫn đến $$\frac{p - q}{p - 2q}$$ là số hữu tỉ lớn hơn 1, có tử số nhỏ hơn $$p$$ và không thuộc tập $$A$$, mâu thuẫn với cách chọn số $$\frac{p}{q}$$.

Như vậy, tất cả các số hữu tỉ lớn hơn 1 đều thuộc tập $$A$$. Điều này chứng tỏ $$\frac{2026}{2025} \in A$$.

**Nhận xét.** Đăng quang trong trận đấu này là bạn: *Phùng Quang Minh*, 8K, THCS Trần Mai Ninh, Hạc Thành, **Thanh Hóa**. Các bạn sau cũng có lời giải tốt rất đáng khen: *Lê Quang Huy*, 9A1, THCS Nguyễn Hiền, Nam Ninh, **Ninh Bình**; *Nguyễn Bách Huy, Nguyễn Hải Dương*, 9C, THCS Phan Bội Châu, Tứ Kỳ, **Hải Phòng**; *Nguyễn Thế Minh, Nguyễn Tuấn Thành*, 8A1, THCS Nguyễn Đăng Đạo, Kinh Bắc, **Bắc Ninh**.

*VÕ QUỐC BÁ CẨN*
