---
layout: ttt_article
title: "Từ một bài toán lớp 7"
slug: tu-mot-bai-toan-lop-7
section: "Dành cho học sinh lớp 6 & 7"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh)"
issue: 167
month: 1
year: 2017
order: 30
pages: "3"
magazine_pages: "3"
lang: vi
permalink: /ttt/167/tu-mot-bai-toan-lop-7/
---

*Để học giỏi toán, công việc thường xuyên của học sinh là đứng trước một bài toán cần phải:*

- *Tìm lời giải của bài toán;*
- *Tìm thêm lời giải khác của bài toán;*
- *Tìm bài toán tương tự, bài toán mới;*
- *Tìm bài toán tổng quát.*

*Bài viết này sẽ giúp các bạn học sinh rèn luyện từ một bài toán lớp 7 trong đề kiểm tra học kì I môn Toán, quận 1, TP. Hồ Chí Minh, năm học 2016 – 2017.*

**Bài toán 1.** Cho

$$A = 1 - \frac{3}{4} + \left(\frac{3}{4}\right)^2 - \left(\frac{3}{4}\right)^3 + \left(\frac{3}{4}\right)^4 - \dots + \left(\frac{3}{4}\right)^{2010}.$$

Chứng tỏ rằng $$A$$ không phải là số nguyên.

**Lời giải.** Ta có:

$$\frac{7}{4}A = \frac{3}{4}A + A = \left[\frac{3}{4} - \left(\frac{3}{4}\right)^2 + \left(\frac{3}{4}\right)^3 - \dots + \left(\frac{3}{4}\right)^{2011}\right] + \left[1 - \frac{3}{4} + \left(\frac{3}{4}\right)^2 - \left(\frac{3}{4}\right)^3 + \dots + \left(\frac{3}{4}\right)^{2010}\right]$$

$$= 1 + \left(\frac{3}{4}\right)^{2011} = \frac{4^{2011} + 3^{2011}}{4^{2011}}.$$

Do đó:

$$A = \frac{4^{2011} + 3^{2011}}{7 \cdot 4^{2010}} \qquad (*)$$

Ta có:

$$4^{2011} + 3^{2011} = 4 \cdot 4^{2010} + 3 \cdot 3^{2010} < 4 \cdot 4^{2010} + 3 \cdot 4^{2010} = 7 \cdot 4^{2010}.$$

Do đó $$A < 1$$. Mặt khác $$A > 0$$. Vậy $$A$$ không phải là số nguyên.

*Chú ý:* Từ $$(*)$$ ta còn có thể giải cách khác: Vì $$4^{2011} + 3^{2011}$$ không chia hết cho $$2$$ và $$7 \cdot 4^{2010}$$ chia hết cho $$2$$ nên $$A$$ không phải là số nguyên.

Chú ý rằng $$0 < A < 1$$ thì $$[A] = 0$$, từ đó giúp ta có bài toán mới:

**Bài toán 2.** Cho

$$A = 1 - \frac{3}{4} + \left(\frac{3}{4}\right)^2 - \left(\frac{3}{4}\right)^3 + \left(\frac{3}{4}\right)^4 - \dots + \left(\frac{3}{4}\right)^{2010}.$$

Tính $$[A]$$.

Tiếp tục thay số ta có bài toán tương tự:

**Bài toán 3.** Cho

$$B = 1 - \frac{2015}{2017} + \left(\frac{2015}{2017}\right)^2 - \dots + \left(\frac{2015}{2017}\right)^{2016}.$$

Chứng tỏ rằng $$B$$ không phải là số nguyên.

Tổng quát hóa bài toán ta có:

**Bài toán 4.** Cho $$0 < x < 1$$; $$n \in \mathbb{N}^*$$;

$$M = 1 - x + x^2 - x^3 + x^4 - \dots - x^{2n-1} + x^{2n}.$$

a) Chứng tỏ rằng $$M$$ không phải là số nguyên.

b) Tìm $$[M]$$.

**Lời giải.** Ta trình bày một lời giải khác mà không cần tính $$M$$.

Từ $$0 < x < 1$$, $$m \in \mathbb{N}^*$$ ta có $$x^m > 0$$, $$1 - x > 0$$.

Suy ra $$x^m(1 - x) > 0$$. Do đó $$x^m - x^{m+1} > 0$$.

Ta có:

$$M = 1 - (x - x^2) - (x^3 - x^4) - \dots - (x^{2n-1} - x^{2n}) < 1.$$

Ta lại có:

$$M = (1 - x) + (x^2 - x^3) + (x^4 - x^5) + \dots + (x^{2n-2} - x^{2n-1}) + x^{2n} > 0.$$

Do đó $$0 < M < 1$$, suy ra $$M$$ không phải là số nguyên và $$[M] = 0$$.
