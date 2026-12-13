---
layout: ttt_article
title: "Xây dựng công thức tính tổng từ hằng đẳng thức"
slug: xay-dung-cong-thuc-tinh-tong-tu-hang-dang-thuc
section: "Học ra sao? Giải toán thế nào?"
author: "Phan Đình Ánh (GV. THCS Thạch Kim, Lộc Hà, Hà Tĩnh)"
issue: "171"
month: 4
year: 2017
order: 40
pages: "4"
magazine_pages: "4"
lang: vi
permalink: /ttt/171/xay-dung-cong-thuc-tinh-tong-tu-hang-dang-thuc/
---

*Trong quá trình dạy học có những bài toán tính tổng, giáo viên thường khẳng định kết quả sau đó tìm cách chứng minh rồi mới vận dụng kết quả đó vào việc giải toán. Như vậy học sinh luôn phải nhớ các công thức đó, kể cả cách chứng minh. Thực tế có những con đường giúp các em tiếp cận các công thức tính tổng rất tự nhiên, đó là việc xây dựng các công thức thông qua các hằng đẳng thức đã học. Sau đây là một vài ví dụ.*

**Ví dụ 1.** Xây dựng công thức tính tổng của

$$A = 1 + 2 + 3 + \dots + n \qquad (n \in \mathbb{N}^*).$$

**Lời giải.** Dựa vào hằng đẳng thức:

$$(x + 1)^2 = x^2 + 2x + 1. \qquad (1)$$

Lần lượt thay $$x = 0; \; 1; \; 2; \; \dots; \; n$$ vào $$(1)$$ ta có:

$$x = 0 \Rightarrow 1^2 = 0^2 + 2 \cdot 0 + 1.$$

$$x = 1 \Rightarrow 2^2 = 1^2 + 2 \cdot 1 + 1.$$

$$x = 2 \Rightarrow 3^2 = 2^2 + 2 \cdot 2 + 1.$$

$$\dots$$

$$x = n \Rightarrow (n + 1)^2 = n^2 + 2n + 1.$$

Cộng theo vế các đẳng thức trên ta được:

$$(n + 1)^2 = 2(1 + 2 + \dots + n) + n + 1.$$

$$\Rightarrow 1 + 2 + 3 + \dots + n = \frac{n(n + 1)}{2}.$$

Vậy $$A = 1 + 2 + 3 + \dots + n = \frac{n(n + 1)}{2}$$.

**Ví dụ 2.** Xây dựng công thức tính tổng của

$$B = 1^2 + 2^2 + 3^2 + \dots + n^2 \qquad (n \in \mathbb{N}^*).$$

**Lời giải.** Dựa vào hằng đẳng thức:

$$(x + 1)^3 = x^3 + 3x^2 + 3x + 1. \qquad (2)$$

Lần lượt thay $$x = 0; \; 1; \; 2; \; \dots; \; n$$ vào $$(2)$$ ta có:

$$x = 0 \Rightarrow 1^3 = 0^3 + 3 \cdot 0^2 + 3 \cdot 0 + 1.$$

$$x = 1 \Rightarrow 2^3 = 1^3 + 3 \cdot 1^2 + 3 \cdot 1 + 1.$$

$$x = 2 \Rightarrow 3^3 = 2^3 + 3 \cdot 2^2 + 3 \cdot 2 + 1.$$

$$\dots$$

$$x = n \Rightarrow (n + 1)^3 = n^3 + 3n^2 + 3n + 1.$$

Cộng theo vế các đẳng thức trên ta được:

$$(n + 1)^3 = 3(1^2 + 2^2 + \dots + n^2) + 3(1 + 2 + \dots + n) + n + 1.$$

$$\Rightarrow (n + 1)^3 = 3B + 3 \cdot \frac{n(n + 1)}{2} + n + 1.$$

$$\Rightarrow 1^2 + 2^2 + \dots + n^2 = \frac{n(n + 1)(2n + 1)}{6} \qquad (n \in \mathbb{N}^*).$$

Vậy $$B = 1^2 + 2^2 + \dots + n^2 = \frac{n(n + 1)(2n + 1)}{6}$$.

**Ví dụ 3.** Xây dựng công thức tính tổng của

$$C = 1^3 + 2^3 + 3^3 + \dots + n^3 \qquad (n \in \mathbb{N}^*).$$

**Lời giải.** Dựa vào hằng đẳng thức:

$$(x + 1)^4 = x^4 + 4x^3 + 6x^2 + 4x + 1. \qquad (3)$$

Lần lượt thay $$x = 0; \; 1; \; 2; \; \dots; \; n$$ vào $$(3)$$ ta có:

$$x = 0 \Rightarrow 1^4 = 0^4 + 4 \cdot 0^3 + 6 \cdot 0^2 + 4 \cdot 0 + 1.$$

$$x = 1 \Rightarrow 2^4 = 1^4 + 4 \cdot 1^3 + 6 \cdot 1^2 + 4 \cdot 1 + 1.$$

$$x = 2 \Rightarrow 3^4 = 2^4 + 4 \cdot 2^3 + 6 \cdot 2^2 + 4 \cdot 2 + 1.$$

$$\dots$$

$$x = n \Rightarrow (n + 1)^4 = n^4 + 4n^3 + 6n^2 + 4n + 1.$$

Cộng theo vế các đẳng thức trên ta được:

$$(n + 1)^4 = 4C + 6B + 4A + n + 1$$

$$\Rightarrow 4C = (n + 1)^4 - 6B - 4A - (n + 1)$$

$$\Rightarrow 4C = (n + 1)^4 - n(n + 1)(2n + 1) - 2n(n + 1) - (n + 1)$$

$$\Rightarrow 1^3 + 2^3 + 3^3 + \dots + n^3 = \left(\frac{n(n + 1)}{2}\right)^2 \qquad (n \in \mathbb{N}^*).$$

Vậy $$C = 1^3 + 2^3 + 3^3 + \dots + n^3 = \left(\frac{n(n + 1)}{2}\right)^2$$ ($$n \in \mathbb{N}^*$$).

### Bài tập

**Bài 1.** Xây dựng công thức tính tổng của

$$D = 1^2 + 3^2 + 5^2 + \dots + (2n + 1)^2 \qquad (n \in \mathbb{N}^*).$$

**Bài 2.** Xây dựng công thức tính tổng của

$$E = 1 \cdot 2 + 2 \cdot 3 + 3 \cdot 4 + \dots + n(n + 1) \qquad (n \in \mathbb{N}^*).$$

**Bài 3.** Xây dựng công thức tính tổng của

$$F = 1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot 4 + 3 \cdot 4 \cdot 5 + \dots + n(n + 1)(n + 2) \qquad (n \in \mathbb{N}^*).$$
