---
layout: ttt_article
title: "Vẽ như thế nào? & Kết quả: Có cân được không?"
issue: "171"
order: 250
pages: "25"
section: "Compa vui... tính"
author: "Nguyễn Khánh Nguyên, Anh Compa"
---

## Kì này: Vẽ như thế nào?

**Bài toán.** Cho hình vuông $$ABCD$$. Trên các cạnh $$BC, CD$$ thứ tự lấy các điểm $$E$$ và $$F$$ sao cho $$\widehat{EAF} = 45^\circ$$. Chỉ dùng thước thẳng (không có vạch chia) vẽ đường vuông góc từ $$A$$ đến $$EF$$.

*Nguyễn Khánh Nguyên (Số 3/29E, đường Đà Nẵng, Hải Phòng)*

## Kết quả (TTT2 số 168+169): Có cân được không?

Kí hiệu khối lượng $$12$$ đồng xu là $$k_1, k_2, k_3, \dots, k_{12}$$, khối lượng bằng nhau của $$11$$ đồng xu là $$k$$, khối lượng đồng xu giả là $$h$$. Trong các nhận xét dưới đây với $$1 \le n \le 4$$ ta sẽ so sánh khối lượng $$A$$ của $$n$$ đồng xu với khối lượng $$B$$ của $$n$$ đồng xu khác.

**Nhận xét 1.** Nếu $$A = B$$ thì đồng xu giả nằm trong các đồng xu không cân.

**Nhận xét 2.** Nếu $$A < B$$ thì đồng xu giả $$h$$ nằm trong các đồng xu đang cân và xu $$h$$ thuộc nhóm $$A$$ thì $$h$$ là xu giả nhẹ, còn $$h$$ thuộc nhóm $$B$$ thì $$h$$ là xu giả nặng.

**Chứng minh.** Từ giả thiết $$11$$ đồng xu đều có khối lượng bằng $$k$$ và *chỉ có một* đồng xu khối lượng không bằng $$k$$ suy ra kết luận của NX 1 và NX 2.

**Nhận xét 3.** Với cách chọn xu khác nhau cho hai lần cân, trong một lần cân nếu đồng xu $$k_i$$ thuộc nhóm $$A$$ được $$A < B$$ và trong một lần cân khác đồng xu $$k_i$$ thuộc nhóm $$C$$ được $$C > D$$ thì $$k_i = k$$.

**Chứng minh.** Giả sử $$k_i$$ là xu giả thuộc nhóm $$A$$, theo NX 2 khi cân lần 1 có $$A < B$$ thì $$k_i$$ là xu giả nhẹ, còn khi cân lần 2 xu $$k_i$$ thuộc nhóm $$C$$ có $$C > D$$ thì $$k_i$$ là xu giả nặng, mâu thuẫn. Vậy xu $$k_i = k$$ là xu không giả.

Các Nhận xét trên là cơ sở lựa chọn các đồng xu đem cân để giải toán. Một cách chọn các đồng xu đem cân để tìm đồng xu giả của bạn *Lê Ngọc Hoa* là:

Đặt $$A = k_1 + k_2 + k_3 + k_4$$, $$B = k_5 + k_6 + k_7 + k_8$$, $$C = k_3 + k_4 + k_5 + k_6$$, $$D = k_1 + k_9 + k_{10} + k_{11}$$. Lần cân *thứ nhất* so sánh $$A$$ và $$B$$, lần cân *thứ hai* so sánh $$C$$ và $$D$$, sau đó sẽ cân lần thứ ba. Xét các trường hợp xảy ra sau đây.

- **TH 1.** Nếu $$A = B$$ thì $$h$$ thuộc $$\{k_9, k_{10}, k_{11}, k_{12}\}$$ theo NX 1. (1)

Xét lần cân thứ hai so sánh $$C$$ và $$D$$:

  - **TH 1.1.** Nếu $$C = D$$ thì $$h = k_{12}$$ theo NX 1 và (1). Trong *lần cân thứ ba* so sánh $$k_1 = k$$ và $$k_{12}$$ sẽ có:
    - Nếu $$k_{12} < k_1$$ thì $$k_{12}$$ là xu giả nhẹ.
    - Nếu $$k_{12} > k_1$$ thì $$k_{12}$$ là xu giả nặng.
  - **TH 1.2.** Nếu $$C < D$$ thì $$h$$ thuộc $$\{k_9, k_{10}, k_{11}\}$$ theo (1) và NX 2, xu $$h$$ là giả nặng. (2) Trong *lần cân thứ ba* so sánh $$k_9$$ và $$k_{10}$$ sẽ có:
    - Nếu $$k_9 = k_{10}$$ thì $$k_{11}$$ là xu giả nặng theo NX 1 và (2).
    - Nếu $$k_9 < k_{10}$$ thì $$k_{10}$$ là xu giả nặng theo NX 2 và (2).
    - Nếu $$k_9 > k_{10}$$ thì $$k_9$$ là xu giả nặng theo NX 2 và (2).
  - **TH 1.3.** Nếu $$C > D$$ thì $$h$$ thuộc $$\{k_9, k_{10}, k_{11}\}$$ theo NX 2 và xu $$h$$ là giả nhẹ. (3) Trong *lần cân thứ ba* so sánh $$k_9$$ và $$k_{10}$$ sẽ có:
    - Nếu $$k_9 = k_{10}$$ thì $$k_{11}$$ là xu giả nhẹ theo NX 1 và (3).
    - Nếu $$k_9 < k_{10}$$ thì $$k_9$$ là xu giả nhẹ theo NX 2 và (3).
    - Nếu $$k_9 > k_{10}$$ thì $$k_{10}$$ là xu giả nhẹ theo NX 2 và (3).

- **TH 2.** Nếu $$A < B$$ thì $$h$$ thuộc $$\{k_1, k_2, k_3, k_4, k_5, k_6, k_7, k_8\}$$ theo NX 2. (4)

Xét lần cân thứ hai so sánh $$C$$ và $$D$$:

  - **TH 2.1.** Nếu $$C = D$$ thì $$h$$ thuộc $$\{k_2, k_7, k_8\}$$ theo NX 1 và (4). Theo NX 3 và $$A < B$$, nếu $$k_2 = h$$ thì $$k_2$$ là xu giả nhẹ, còn nếu $$k_7$$ hoặc $$k_8$$ là xu giả thì là giả nặng. (5) Trong *lần cân thứ ba* so sánh $$k_7$$ và $$k_8$$ sẽ có:
    - Nếu $$k_7 = k_8$$ thì $$k_2$$ là xu giả nhẹ theo NX 1 và (5).
    - Nếu $$k_7 < k_8$$ thì $$k_8$$ là xu giả nặng theo (5).
    - Nếu $$k_7 > k_8$$ thì $$k_7$$ là xu giả nặng theo (5).
  - **TH 2.2.** Nếu $$C < D$$ thì $$h$$ thuộc $$\{k_1, k_3, k_4, k_5, k_6\}$$ theo NX 2 và (4). Theo NX 3 từ $$A < B$$ và $$C < D$$ suy ra $$k_1 = k_5 = k_6 = k$$ nên chỉ còn xét $$h$$ thuộc $$\{k_3, k_4\}$$ và $$k_3, k_4$$ chỉ có thể là xu giả nhẹ theo NX 2. (6) Trong *lần cân thứ ba* so sánh $$k_3$$ và $$k_1 = k$$ sẽ có:
    - Nếu $$k_3 = k_1$$ thì $$k_4$$ là xu giả nhẹ theo NX 1 và (6).
    - Nếu $$k_3 < k_1$$ thì $$k_3$$ là xu giả nhẹ theo (6).
  - **TH 2.3.** Nếu $$C > D$$ thì $$h$$ thuộc $$\{k_1, k_3, k_4, k_5, k_6\}$$ theo NX 2 và (4). Theo NX 3 từ $$A < B$$ và $$C > D$$ suy ra $$k_3 = k_4 = k$$ nên chỉ còn xét $$h$$ thuộc $$\{k_1, k_5, k_6\}$$ và $$k_1$$ chỉ có thể là xu giả nhẹ, còn $$k_5, k_6$$ chỉ có thể là xu giả nặng theo NX 2. (7) Trong *lần cân thứ ba* so sánh $$k_5$$ và $$k_6$$ sẽ có:
    - Nếu $$k_5 = k_6$$ thì $$k_1$$ là xu giả nhẹ theo NX 1 và (7).
    - Nếu $$k_5 < k_6$$ thì $$k_6$$ là xu giả nặng theo NX 2 và (7).
    - Nếu $$k_5 > k_6$$ thì $$k_5$$ là xu giả nặng theo NX 2 và (7).

- **TH 3.** Nếu $$A > B$$ thì $$h$$ thuộc $$\{k_1, k_2, k_3, k_4, k_5, k_6, k_7, k_8\}$$ theo NX 2. Xét tương tự TH 2 khi ta đổi vị trí $$k_1$$ với $$k_5$$, đổi $$k_2$$ với $$k_6$$, đổi $$k_3$$ với $$k_7$$, đổi $$k_4$$ với $$k_8$$.

**Nhận xét.** Một số bạn đã giải bài toán với điều kiện biết đồng xu giả nặng hơn (hay nhẹ hơn) các đồng xu còn lại, nhưng tính thực tiễn và khó khăn của bài toán là ở chỗ không biết trước điều đó. Bài toán có nhiều cách giải tùy thuộc vào cách so sánh hai bộ 4 đồng xu ở lần cân thứ nhất và thứ hai. Các bạn được thưởng kì này: *Lê Ngọc Hoa*, 9E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Nguyễn Hữu Quyền*, 8C, THCS Nhữ Bá Sỹ, Thị trấn Bút Sơn, **Thanh Hóa**; *Thiều Thị Hạnh Nguyên*, 7B, THCS Xuân Diệu, Can Lộc, **Hà Tĩnh**.

*Anh Compa*
