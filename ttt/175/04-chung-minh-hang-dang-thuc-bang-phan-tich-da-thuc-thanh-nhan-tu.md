---
layout: ttt_article
title: "Chứng minh hằng đẳng thức bằng phân tích đa thức thành nhân tử"
slug: "chung-minh-hang-dang-thuc-bang-phan-tich-da-thuc-thanh-nhan-tu"
issue: "175"
order: 40
pages: "4"
section: "Học ra sao? Giải toán thế nào?"
author: "Trần Tươi"
lang: vi
permalink: /ttt/175/chung-minh-hang-dang-thuc-bang-phan-tich-da-thuc-thanh-nhan-tu/
---

*TRẦN TƯƠI (GV. THCS Huỳnh Thúc Kháng, Krông Pắc, Đắk Lắk)*

Ngoài cách chứng minh 7 hằng đẳng thức như sách giáo khoa Toán 8 đã trình bày *(theo cách nhân đa thức với đa thức)*, bài viết này sẽ giới thiệu cách chứng minh 7 hằng đẳng thức bằng phương pháp ***"Phân tích đa thức thành nhân tử bằng cách thêm và bớt cùng một hạng tử; tách một hạng tử thành hai hạng tử"*** và một số ứng dụng của hằng đẳng thức vào việc giải toán.

## A. Chứng minh hằng đẳng thức

- $$A^2 - B^2 = (A - B)(A + B)$$

Ta có

$$A^2 - B^2 = A^2 + AB - AB - B^2 = (A^2 + AB) - (AB + B^2) = A(A + B) - B(A + B) = (A - B)(A + B).$$

- $$(A + B)^2 = A^2 + 2AB + B^2$$

Ta có

$$A^2 + 2AB + B^2 = A^2 + AB + AB + B^2 = (A^2 + AB) + (AB + B^2) = A(A + B) + B(A + B) = (A + B)(A + B) = (A + B)^2.$$

- $$(A - B)^2 = A^2 - 2AB + B^2$$

Ta có

$$A^2 - 2AB + B^2 = A^2 - AB - AB + B^2 = (A^2 - AB) - (AB - B^2) = A(A - B) - B(A - B) = (A - B)(A - B) = (A - B)^2.$$

- $$(A + B)^3 = A^3 + 3A^2B + 3AB^2 + B^3$$

Ta có

$$A^3 + 3A^2B + 3AB^2 + B^3 = A^3 + 2A^2B + A^2B + 2AB^2 + AB^2 + B^3$$

$$= (A^3 + 2A^2B + AB^2) + (A^2B + 2AB^2 + B^3) = A(A^2 + 2AB + B^2) + B(A^2 + 2AB + B^2)$$

$$= (A + B)(A^2 + 2AB + B^2) = (A + B)(A + B)^2 = (A + B)^3.$$

- $$(A - B)^3 = A^3 - 3A^2B + 3AB^2 - B^3$$

Ta có

$$A^3 - 3A^2B + 3AB^2 - B^3 = A^3 - 2A^2B - A^2B + 2AB^2 + AB^2 - B^3$$

$$= (A^3 - 2A^2B + AB^2) - (A^2B - 2AB^2 + B^3) = A(A^2 - 2AB + B^2) - B(A^2 - 2AB + B^2)$$

$$= (A - B)(A^2 - 2AB + B^2) = (A - B)(A - B)^2 = (A - B)^3.$$

- $$A^3 + B^3 = (A + B)(A^2 - AB + B^2)$$

Ta có

$$A^3 + B^3 = A^3 + A^2B - A^2B + AB^2 - AB^2 + B^3$$

$$= (A^3 + A^2B) - (A^2B + AB^2) + (AB^2 + B^3)$$

$$= A^2(A + B) - AB(A + B) + B^2(A + B) = (A + B)(A^2 - AB + B^2).$$

- $$A^3 - B^3 = (A - B)(A^2 + AB + B^2)$$

Ta có

$$A^3 - B^3 = A^3 - A^2B + A^2B - AB^2 + AB^2 - B^3$$

$$= (A^3 - A^2B) + (A^2B - AB^2) + (AB^2 - B^3)$$

$$= A^2(A - B) + AB(A - B) + B^2(A - B) = (A - B)(A^2 + AB + B^2).$$

## B. Bài tập áp dụng

### Dạng 1. Tính giá trị của biểu thức

a) $$x^2 + 4x + 4$$ tại $$x = 98$$.

b) Cho $$x + y = -5$$ và $$xy = 6$$. Tính $$(x^3 + y^3 + 34)^{2015}$$.

c) Cho $$x^2 + y^2 = 30$$ và $$xy = 9$$. Tính $$x^4 + y^4$$.

d) Cho $$x + y = 20$$ và $$xy = -12$$. Tính $$(x - y)^2$$.

*Lời giải.*

a) $$x^2 + 4x + 4 = (x + 2)^2 = (98 + 2)^2 = 100^2 = 10000$$.

b) Ta có $$x^3 + y^3 = (x + y)^3 - 3xy(x + y) = (-5)^3 - 3 \cdot 6 \cdot (-5) = -35$$.

Do đó $$(x^3 + y^3 + 34)^{2015} = (-35 + 34)^{2015} = (-1)^{2015} = -1$$.

c) $$x^4 + y^4 = (x^2 + y^2)^2 - 2(xy)^2 = 30^2 - 2 \cdot 9^2 = 738$$.

d) $$(x - y)^2 = (x + y)^2 - 4xy = 20^2 - 4 \cdot (-12) = 448$$.

### Dạng 2. Phân tích đa thức thành nhân tử

a) $$9x^2 - 6x + 1$$; &nbsp;&nbsp;&nbsp; b) $$x^2 - y^2 + 6x + 9$$;

c) $$4x^2 - 9y^2$$; &nbsp;&nbsp;&nbsp; d) $$(2x + 3y)^2 + 4(2x + 3y) + 4$$.

*Lời giải.*

a) Ta có $$9x^2 - 6x + 1 = (3x)^2 - 2 \cdot 3x + 1 = (3x - 1)^2$$.

b) Ta có $$x^2 - y^2 + 6x + 9 = (x^2 + 6x + 9) - y^2 = (x + 3)^2 - y^2 = (x + 3 - y)(x + 3 + y)$$.

c) $$4x^2 - 9y^2 = (2x)^2 - (3y)^2 = (2x - 3y)(2x + 3y)$$.

d) $$(2x + 3y)^2 + 4(2x + 3y) + 4 = (2x + 3y + 2)^2$$.

### Dạng 3. Tìm $$x$$

a) $$x^2 - 4 = 0$$; &nbsp;&nbsp;&nbsp; b) $$x^2 + 4x + 4 = 0$$;

c) $$(2x - 1)^2 - (x + 3)^2 = 0$$.

*Lời giải.*

a) $$x^2 - 4 = 0 \Leftrightarrow (x + 2)(x - 2) = 0 \Leftrightarrow x = \pm 2$$.

b) $$(x + 2)^2 = 4 \Leftrightarrow x + 2 = \pm 2 \Leftrightarrow x = 0$$ hoặc $$x = -4$$. *(Lưu ý: đề bài in $$x^2 + 4x + 4 = 0$$, lời giải gốc in $$(x+2)^2 = 4$$.)*

c) $$(2x - 1)^2 - (x + 3)^2 = 0 \Leftrightarrow (2x - 1 - x - 3)(2x - 1 + x + 3) = 0 \Leftrightarrow (x - 4)(3x + 2) = 0 \Leftrightarrow x = 4$$ hoặc $$x = -\frac{2}{3}$$.

### Dạng 4. Chia đa thức

a) $$(x^2 + 2xy + y^2) : (x + y)$$; &nbsp;&nbsp;&nbsp; b) $$(125x^3 - 8) : (5x - 2)$$;

c) $$(4x^2 - 9y^2) : (2x - 3y)$$.

*Lời giải.*

a) $$(x^2 + 2xy + y^2) : (x + y) = (x + y)^2 : (x + y) = (x + y)$$.

b) Ta có $$(125x^3 - 8) : (5x - 2) = (5x - 2)(25x^2 + 10x + 4) : (5x - 2) = (25x^2 + 10x + 4)$$.

c) $$(4x^2 - 9y^2) : (2x - 3y) = (2x - 3y)(2x + 3y) : (2x - 3y) = 2x + 3y$$.
