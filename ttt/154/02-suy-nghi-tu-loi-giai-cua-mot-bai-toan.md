---
layout: ttt_article
title: "Suy nghĩ từ lời giải của một bài toán"
slug: "02-suy-nghi-tu-loi-giai-cua-mot-bai-toan"
section: "Dành cho học sinh lớp 6 & 7"
author: "TS. Tạ Ngọc Trí (Vụ Giáo dục Tiểu học, Bộ Giáo dục và Đào tạo)"
issue: 154
month: 12
year: 2015
magazine_pages: "2"
lang: vi
permalink: /ttt/154/02-suy-nghi-tu-loi-giai-cua-mot-bai-toan/
---

Trong cuốn sách *Bài tập nâng cao và một số chuyên đề toán 6* (Bùi Văn Tuyên, Nhà xuất bản Giáo dục Việt Nam) có bài toán phát biểu như sau:

**Bài toán 1.** Cho tập hợp $$S = \{0; 7; 14; 21; 28; 35; 42\}$$. Hãy tìm $$a, b \in S$$ sao cho phân số $$\dfrac{a - b}{a + b}$$ là số dương và nhỏ nhất.

Lời giải của bài toán dựa vào các lập luận rất đơn giản: Để phân số trên là số dương nhỏ nhất thì cần $$a - b$$ là số dương nhỏ nhất (từ đó $$a > b$$) và $$a + b$$ lớn nhất. Xét tập $$S$$ ta thấy rằng hiệu nhỏ nhất giữa hai số trong tập hợp này là $$7$$ và tổng lớn nhất của hai số phân biệt trong tập hợp $$S$$ là $$35 + 42 = 77$$. Từ đó ta cần tìm hai số trong tập $$S$$ có tổng là $$77$$ và hiệu là $$7$$, suy ra hai số $$a$$ và $$b$$ cần tìm lần lượt là $$42$$ và $$35$$.

Suy nghĩ thêm một chút ở bài toán này ta thấy rằng *rất may mắn* có được hai số của tập $$S$$ với tổng là $$77$$ và hiệu là $$7$$. Như vậy nếu tập $$S$$ thay đổi đôi chút, chẳng hạn, xét $$S = \{0; 6; 14; 21; 28; 35; 42\}$$ thì không thể áp dụng lập luận trên. Bởi khi đó hiệu dương nhỏ nhất giữa hai phần tử của $$S$$ là $$6$$ nên không có hai số nào trong tập hợp $$S$$ có tổng lớn nhất và hiệu nhỏ nhất. Nếu tập $$S$$ là một tập có hữu hạn phần tử (chứa số $$0$$ và các số dương) thì ta phải giải thế nào? Bài viết ngắn sau đây sẽ giới thiệu cách giải quyết bài toán theo hướng đó.

Ta đặt $$k = \dfrac{a - b}{a + b}$$ và thấy để $$k$$ dương thì $$a > b$$. Từ cách đặt ta có $$k(a + b) = a - b$$. Từ đó

$$(k + 1)b = a(1 - k). \quad (1)$$

Do các phần tử của $$S$$ là các số không âm nên vế trái của $$(1)$$ không âm. Vậy $$k \ne 1$$. $$(2)$$

Chú ý rằng nếu $$k = 1$$ thì $$b = 0$$. Ta xét $$k < 1$$ khi đó $$b \ne 0$$ và từ đó có

$$\frac{a}{b} = \frac{1 + k}{1 - k} = \frac{2}{1 - k} - 1.$$

*Bây giờ ta có thể lập luận để tìm giá trị nhỏ nhất của $$k$$ như sau:*

Phân số $$\dfrac{2}{1 - k}$$ có tử số và mẫu số đều là các số dương và tử số không đổi là $$2$$. Do đó nếu $$k$$ nhỏ nhất ($$k < 1$$) thì phân số này sẽ nhỏ nhất. Mà $$k$$ nhỏ nhất nếu $$\dfrac{a}{b}$$ nhỏ nhất (trong đó $$b < a$$ và $$b \ne 0$$).

Như vậy ta có thể chỉ ra hai số $$a, b$$ thích hợp dựa vào các phần tử của tập $$S$$.

Chẳng hạn với tập $$S$$ ở bài toán 1, có thể xét $$b$$ lần lượt là $$7, 14, 21, 28$$ và $$35$$ thì ta cần so sánh các phân số $$\dfrac{14}{7}; \dfrac{21}{14}; \dfrac{28}{21}; \dfrac{35}{28}; \dfrac{42}{35}$$ và tìm được $$a = 42, b = 35$$ như đã tìm được ở cách lập luận trên. Ta cũng có thể nhận xét trong trường hợp này nếu chọn mẫu số của phân số trên là $$b$$ thì phân số có tử số là $$b + 7$$, từ đó ta cần phải so sánh các phân số dạng

$$\frac{b + 7}{b} = 1 + \frac{7}{b}$$

với nhau để có được giá trị nhỏ nhất cần tìm. Từ cách viết trên ta cần $$b$$ lớn nhất có thể, tức là $$b = 35$$ và lúc đó $$a = 42$$.

Nếu cho $$S = \{0; 6; 14; 21; 28; 35; 42\}$$ thì bằng cách lập luận như trên ta cần so sánh các phân số $$\dfrac{14}{6}; \dfrac{21}{14}; \dfrac{28}{21}; \dfrac{35}{28}; \dfrac{42}{35}$$ chúng ta vẫn được kết quả là $$a = 42, b = 35$$.

Tuy nhiên nếu cho $$S = \{0; 7; 14; 21; 28; 35; 44\}$$ thì ta cần so sánh các phân số $$\dfrac{14}{7}; \dfrac{21}{14}; \dfrac{28}{21}; \dfrac{35}{28}; \dfrac{44}{35}$$ và khi đó bộ số cần tìm phải là $$a = 35, b = 28$$.

Với một tập $$S$$ có không nhiều phần tử (chứa số $$0$$ và các số dương) ta hoàn toàn tìm được đáp số của bài toán trên một cách không khó khăn.

**Nhận xét.** Nếu tập hợp $$S$$ có chứa số $$0$$ và một số các số dương thì nhờ $$(2)$$ ta có thể tìm ra dễ dàng giá trị lớn nhất của $$k$$, tức tỉ số $$\dfrac{a - b}{a + b}$$ là $$1$$ khi $$b = 0$$ và $$a$$ là một số dương bất kì trong tập hợp $$S$$ đó.

Chẳng hạn nếu $$S = \{7; 14; 21; 28; 35; 42\}$$ thì $$\dfrac{a}{b}$$ lớn nhất là $$\dfrac{42}{7} = 6$$ từ đó giá trị lớn nhất của $$k$$ là $$\dfrac{5}{7}$$.
