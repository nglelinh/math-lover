---
layout: ttt_article
title: "Giải một số dạng toán bằng cách sử dụng hệ số bất định"
slug: "giai-mot-so-dang-toan-bang-cach-su-dung-he-so-bat-dinh"
issue: "192-193"
order: 30
pages: "3-4"
section: "Giải toán thế nào?"
author: "ThS. Nguyễn Thanh Hòa"
lang: vi
permalink: /ttt/192-193/giai-mot-so-dang-toan-bang-cach-su-dung-he-so-bat-dinh/
---

*ThS. NGUYỄN THANH HÒA (GV. Trường THCS Tân Quới, Thanh Bình, Đồng Tháp)*

*Trong chương trình toán cấp THCS, phương pháp sử dụng hệ số bất định ít khi được đề cập đến trong sách giáo khoa cũng như các sách tham khảo. Bài viết này xin giới thiệu tới bạn đọc một số dạng toán sử dụng phương pháp hệ số bất định.*

## Dạng 1. Tìm hệ số của đa thức

**Bài toán 1.** Không khai triển, hãy viết đa thức $$P(x) = (x - 1)(x - 3)(3x + 4) + 5x - 2$$ dưới dạng lũy thừa giảm dần của biến $$x$$.

*Lời giải.* Ta thấy $$P(x)$$ là một đa thức bậc 3 và có hệ số cao nhất bằng 3. Do đó ta viết $$P(x)$$ dưới dạng chính tắc như sau:

$$P(x) = 3x^3 + Bx^2 + Cx + D$$

$$\Rightarrow (x - 1)(x - 3)(3x + 4) + 5x - 2 = 3x^3 + Bx^2 + Cx + D.$$

- Với $$x = 0$$ ta có $$D = 10$$.
- Với $$x = 1$$ ta có $$3 = 3 + B + C + 10 \Rightarrow B + C = -10$$. (1)
- Với $$x = -1$$ ta có $$1 = -3 + B - C + 10 \Rightarrow B - C = -6$$. (2)

Từ (1) và (2) suy ra $$B = -8, C = -2$$.

Vậy $$P(x) = 3x^3 - 8x^2 - 2x + 10$$.

**Bài toán 2.** Viết đa thức $$5x^3 + 7x - 13$$ dưới dạng lũy thừa giảm dần của $$x - 1$$.

*Lời giải.* Ta viết đa thức đã cho dưới dạng

$$5x^3 + 7x - 13 = 5(x - 1)^3 + a(x - 1)^2 + b(x - 1) + c.$$

- Với $$x = 1$$ ta được $$c = -1$$.
- Với $$x = 0$$ ta được $$-5 + a - b - 1 = -13 \Rightarrow a - b = -7$$. (1)
- Với $$x = 2$$ ta được $$5 + a + b - 1 = 41 \Rightarrow a + b = 37$$. (2)

Từ (1) và (2) suy ra $$a = 15, b = 22$$.

Vậy $$5x^3 + 7x - 13 = 5(x - 1)^3 + 15(x - 1)^2 + 22(x - 1) - 1$$.

## Dạng 2. Tìm đa thức dư trong phép chia đa thức

**Bài toán 3.** Tìm đa thức dư khi chia $$x^{2019} + 1$$ cho $$x^2 - 1$$.

*Lời giải.* Vì ta thực hiện phép chia cho đa thức bậc 2 nên đa thức dư là đa thức bậc không vượt quá 1. Đặt đa thức dư là $$ax + b$$. Khi đó $$x^{2019} + 1 = (x^2 - 1) \cdot g(x) + ax + b$$ ở đó $$g(x)$$ là đa thức thương của phép chia.

- Với $$x = 1$$ ta được $$2 = a + b$$. (1)
- Với $$x = -1$$ ta được $$0 = -a + b$$. (2)

Từ (1), (2) suy ra $$a = b = 1$$.

Vậy ta tìm được đa thức dư của phép chia là $$x + 1$$.

**Bài toán 4.** Tìm đa thức dư khi chia $$x^{2019} + x^2 + 1$$ cho $$x^3 - x$$.

*Lời giải.* Ta thấy đa thức dư trong phép chia có dạng $$ax^2 + bx + c$$.

Đặt $$x^{2019} + x^2 + 1 = (x^3 - x) \cdot g(x) + ax^2 + bx + c$$.

- Với $$x = 0$$ ta được $$1 = c$$.
- Với $$x = 1$$ ta được $$3 = a + b + 1 \Rightarrow a + b = 2$$. (1)
- Với $$x = -1$$ ta được $$1 = a - b + 1 \Rightarrow a - b = 0$$. (2)

Từ (1) và (2) suy ra $$a = b = 1$$.

Vậy đa thức dư là $$x^2 + x + 1$$.

## Dạng 3. Phân tích đa thức thành nhân tử

**Bài toán 5.** Phân tích các đa thức sau thành nhân tử:

a) $$A = x^4 - 6x^3 + 12x^2 - 14x + 3$$;

b) $$B = 12x^2 + 5x - 12y^2 + 12y - 10xy - 3$$.

*Lời giải.*

a) Ta nhận thấy rằng không thể nhẩm được nghiệm nguyên cũng như nghiệm hữu tỉ của đa thức $$A$$.

Ta thấy hệ số cao nhất của đa thức $$A$$ bằng 1. Do đó ta viết được $$A$$ dưới dạng:

$$A = (x^2 + ax + b)(x^2 + cx + d)$$

$$\Rightarrow x^4 - 6x^3 + 12x^2 - 14x + 3 = x^4 + (a + c)x^3 + (ac + b + d)x^2 + (ad + bc)x + bd.$$

Đồng nhất hai vế ta có

$$\begin{cases} a + c = -6 \\ ac + b + d = 12 \\ ad + bc = -14 \\ bd = 3. \end{cases}$$

Từ $$bd = 3$$, ta chọn $$b = 1$$ và $$d = 3$$

$$\Rightarrow \begin{cases} a + c = -6 \\ ac = 8 \\ 3a + c = -14 \end{cases} \Rightarrow \begin{cases} a = -4 \\ c = -2. \end{cases}$$

Như vậy $$A = (x^2 - 4x + 1)(x^2 - 2x + 3)$$.

Từ đó ta tìm được cách phân tích đa thức $$A$$ thành nhân tử.

**Chú ý.** *Khi giải bài toán trên bằng phương pháp hệ số bất định, ta chỉ cần tìm được một bộ số $$(a, b, c, d)$$ bằng phương pháp thử chọn.*

b) Ta thấy các hạng tử có trong đa thức $$B$$ có đầy đủ các biến $$x, y$$ cùng bậc. Suy ra đa thức $$B$$ viết được dưới dạng

$$B = (ax + by + 3)(cx + dy - 1)$$

$$\Rightarrow 12x^2 + 5x - 12y^2 + 12y - 10xy - 3 = acx^2 + (3c - a)x + bdy^2 + (3d - b)y + (bc + ad)xy - 3.$$

Đồng nhất hai vế ta có

$$\begin{cases} ac = 12 \\ 3c - a = 5 \\ bd = -12 \\ 3d - b = 12 \\ bc + ad = -10 \end{cases} \Rightarrow \begin{cases} a = 4 \\ b = -6 \\ c = 3 \\ d = 2. \end{cases}$$

Vậy $$B = (4x - 6y + 3)(3x + 2y - 1)$$.

Từ đó ta tìm được cách phân tích đa thức $$B$$ thành nhân tử.

## Dạng 4. Chứng minh một số cho trước là số chính phương

**Bài toán 6.** Chứng minh tích của 4 số tự nhiên liên tiếp cộng thêm 1 luôn là số chính phương.

*Lời giải.* Gọi 4 số tự nhiên liên tiếp là $$n, n + 1, n + 2, n + 3$$ ($$n \in \mathbb{N}$$).

Ta có $$A = n(n + 1)(n + 2)(n + 3) + 1$$.

Giả sử $$A$$ là số chính phương. Do $$A$$ là đa thức bậc 4 với hệ số bậc cao nhất là 1 nên ta có

$$n(n + 1)(n + 2)(n + 3) + 1 = (n^2 + an + b)^2$$

$$\Rightarrow n^4 + 6n^3 + 11n^2 + 6n + 1 = n^4 + 2an^3 + (a^2 + 2b)n^2 + 2abn + b^2.$$

Đồng nhất hai vế ta được

$$\begin{cases} 2a = 6 \\ a^2 + 2b = 11 \\ 2ab = 6 \\ b^2 = 1 \end{cases} \Rightarrow \begin{cases} a = 3 \\ b = 1. \end{cases}$$

Vậy $$n(n + 1)(n + 2)(n + 3) + 1 = (n^2 + 3n + 1)^2$$ với mọi $$n$$. Ta có điều phải chứng minh.

## Bài tập vận dụng

**Bài 1.** Không khai triển, viết đa thức sau dưới dạng lũy thừa giảm dần của $$x$$:

$$(x - 2)(x - 3)(2x + 3) + 4x - 1.$$

**Bài 2.** Tìm đa thức dư khi chia $$x^{2018} - x + 2$$ cho $$x^2 - x$$.

**Bài 3.** Phân tích đa thức sau thành nhân tử:

$$A = x^4 - 6x^3 + 12x^2 - 14x + 3.$$

**Bài 4.** Chứng minh rằng $$n^4 + 6n^3 + 7n^2 - 6n + 1$$ là số chính phương với mọi số nguyên $$n$$.
