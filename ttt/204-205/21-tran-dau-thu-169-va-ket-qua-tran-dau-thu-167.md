---
layout: ttt_article
title: "Thách đấu: Trận đấu thứ 169 & Kết quả Trận đấu thứ 167 (TTT2 số 202)"
issue: "204-205"
order: 210
pages: "21"
section: "Thách đấu"
author: "Nguyễn Minh Hà, Nguyễn Minh Đức"
---

## Trận đấu thứ một trăm sáu mươi chín

**Người thách đấu:** *Nguyễn Minh Hà*, Hà Nội.

**Bài toán thách đấu:** Cho nửa đường tròn tâm $$O$$, đường kính $$AB$$. Hai điểm $$C, D$$ chạy trên nửa đường tròn sao cho $$\widehat{COD} = 90^\circ$$ và $$\widehat{AOC} < \widehat{AOD}$$. Tìm vị trí của $$C, D$$ sao cho tích $$AD \cdot BC$$ đạt giá trị lớn nhất.

**Thời hạn:** Trước ngày 08.3.2019 theo dấu bưu điện.

## Kết quả Trận đấu thứ một trăm sáu mươi bảy (TTT2 số 202)

**Đề bài.** Có $$n$$ đội bóng tham gia một giải thi đấu bóng đá ($$n \in \mathbb{N}$$, $$n \ge 2$$). Giải đấu tổ chức theo thể thức thi đấu vòng tròn một lượt. Cách tính điểm mỗi trận đấu như sau: Đội thắng được $$3$$ điểm, đội thua được $$0$$ điểm, trận đấu có kết quả hòa thì mỗi đội được $$1$$ điểm. Khi kết thúc giải không có hai đội nào có điểm bằng nhau. Hỏi đội đứng đầu ít nhất hơn đội xếp cuối bao nhiêu điểm?

**Lời giải.** Kí hiệu $$a_i$$ là điểm của đội thứ $$i$$, không mất tính tổng quát ta giả sử $$a_1 < a_2 < \dots < a_n$$.

Vì $$a_i$$ là các số tự nhiên do đó

$$
T_n = a_n - a_1 = (a_n - a_{n-1}) + (a_{n-1} - a_{n-2}) + \dots + (a_2 - a_1) \ge n - 1.
$$

Ta kí hiệu $$aTb$$ là đội $$a$$ thắng đội $$b$$, $$aHb$$ là đội $$a$$ hòa đội $$b$$.

- Với $$n = 2$$: Có một trận đấu duy nhất $$2T1 \Rightarrow a_1 = 0, a_2 = 3 \Rightarrow T_2 = 3$$.
- Với $$n = 3$$: Xét các khả năng thì không có $$a_3 - a_2 = 1 \Rightarrow T_3 \ge 3$$, $$T_3 = 3$$ nếu $$3T1, 3H2, 2H1$$ ($$a_1 = 1, a_2 = 2, a_3 = 4$$).
- Với $$n = 4$$: $$T_4 = 3$$. Ví dụ $$4T3, 4H2, 4H1, 3H2, 3T1, 2H1$$ ($$a_1 = 2, a_2 = 3, a_3 = 4, a_4 = 5$$).
- Giả sử $$n \ge 4$$ và có một kết quả đấu cho $$n$$ đội mà $$a_1 = n - 2, a_2 = n - 1, \dots, a_n = 2n - 3$$.
  Bây giờ ta có đội thứ $$n + 1$$ với các kết quả thi đấu: $$(n + 1)Tn$$, $$(n - 1)T(n + 1)$$, $$(n - 2)T(n + 1)$$, $$(n + 1)T(n - 3)$$, $$(n - 4)T(n + 1)$$, $$(n - 5)T(n + 1)$$, ...
  - Nếu $$n = 3k$$ thì điểm của các đội thứ $$1, 2, 3, \dots, n + 1$$ tương ứng là $$n - 1, n + 2, n, n + 4, n + 5, n + 3, \dots, 2n - 2, 2n - 1, 2n - 3, n + 1$$ khi kết quả của đội thứ $$(n + 1)$$ với ba đội $$1, 2, 3$$ là $$(n + 1)T3$$, $$2T(n + 1)$$, $$1H(n + 1)$$.
  - Nếu $$n = 3k + 1$$, kết quả tương ứng $$n - 1, n + 2, n + 3, n + 1, n + 5, \dots, 2n - 2, 2n - 1, 2n - 3, n$$ khi kết quả của đội thứ $$(n + 1)$$ với đội $$1$$ là $$(n + 1)H1$$.
  - Nếu $$n = 3k + 2$$, kết quả tương ứng $$n + 1, n, n + 3, n + 4, n + 2, \dots, 2n - 2, 2n - 1, 2n - 3, n - 1$$ khi kết quả của đội thứ $$(n + 1)$$ với hai đội $$1$$ và $$2$$ là $$1T(n + 1)$$, $$2H(n + 1)$$.

Cả ba trường hợp, điểm của $$(n + 1)$$ đội đều là $$(n + 1)$$ số nguyên dương liên tiếp $$n - 1, n, n + 1, \dots, 2n - 1$$.

Như vậy nếu $$n \ge 4$$ giá trị nhỏ nhất của $$T_n$$ bằng $$n - 1$$, giá trị nhỏ nhất của $$T_3$$ bằng $$3$$, $$T_2$$ chỉ có một giá trị bằng $$3$$.

**Nhận xét.** Đây là bài toán tổ hợp rất hay và khó, phần học sinh Việt Nam hay bị mất nhiều điểm trong kì thi học sinh giỏi quốc tế. Có $$4$$ võ sĩ tham gia trận đấu, nhưng rất tiếc không có võ sĩ nào giải đúng bài toán này. Rất mong ở những trận đấu sau sẽ có võ sĩ đăng quang trong các trận đấu hấp dẫn như thế này.

*NGUYỄN MINH ĐỨC*
