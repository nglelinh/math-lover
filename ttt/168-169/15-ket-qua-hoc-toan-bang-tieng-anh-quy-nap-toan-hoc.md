---
layout: ttt_article
title: "Kết quả Học toán bằng tiếng Anh (TTT2 số 166): Quy nạp toán học"
slug: ket-qua-hoc-toan-bang-tieng-anh-quy-nap-toan-hoc
section: "Kết quả Học toán bằng tiếng Anh"
author: "Hà Mai"
issue: "168-169"
month: 2
year: 2017
magazine_pages: "15"
lang: vi
permalink: /ttt/168-169/ket-qua-hoc-toan-bang-tieng-anh-quy-nap-toan-hoc/
---

**1.** Ta muốn chứng minh một mệnh đề hay một câu (hoặc một công thức) $$P_n$$ là đúng với mọi giá trị nguyên của $$n$$ lớn hơn hoặc bằng với một số nguyên $$m$$ nào đó. Có một dạng mở rộng khác của quy nạp toán học có thể thực hiện điều này. Bước thứ ba phương pháp quy nạp về cơ bản là không thay đổi, và trong bước thứ hai chỉ việc thay thế $$P_1$$ bằng $$P_m$$ ($$m \ge 1$$). Các bước đó như sau:

- **Bước 1.** Cho $$m$$ là một số nguyên. Với mỗi số nguyên $$n \ge m$$, cho $$P_n$$ là một mệnh đề hay một câu (hoặc một công thức).
- **Bước 2.** Chỉ ra rằng $$P_m$$ là đúng.
- **Bước 3.** Giả sử mệnh đề đã cho đúng với một vài số nguyên $$k \ge m$$, trong đó $$k \in \mathbb{Z}^+$$. Sau đó chứng minh rằng $$P_{k+1}$$ là đúng.
- **Bước 4.** Tổ hợp bước 2 và bước 3 lại ta có kết luận: Vì $$P_m$$ đúng và $$P_k$$ đúng, suy ra $$P_{k+1}$$ đúng, bằng quy nạp toán học, mệnh đề $$P_n$$ đúng với mọi số nguyên $$n \ge m$$.

**2. Example.**

Prove by induction that $$3^{4n - 2} + 17^n + 22$$ is divisible by $$16$$ for every positive integer $$n$$.

**Proof.**

- **Step 1.** Let $$P_n$$ be $$3^{4n - 2} + 17^n + 22 \;\vdots\; 16$$ for every positive integer $$n$$.
- **Step 2.** $$P_1$$ is $$3^{4 - 2} + 17 + 22 \;\vdots\; 16$$ because $$3^{4 - 2} + 17 + 22 = 48$$. Therefore $$P_1$$ is true.
- **Step 3.** Assume $$P_k = 3^{4k - 2} + 17^k + 22 \;\vdots\; 16$$ for some positive integer $$n = k$$. We have to prove that $$P_n$$ is true for $$n = k + 1$$: $$P_{k+1} = 3^{4(k + 1) - 2} + 17^{k + 1} + 22 \;\vdots\; 16$$.
- **Step 4.**

$$\begin{aligned}
P_{k+1} &= 3^{4(k + 1) - 2} + 17^{k + 1} + 22 \\
&= 81 \cdot 3^{4k - 2} + 17 \cdot 17^k + 22 \\
&= 81(3^{4k - 2} + 17^k + 22) - 64 \cdot 17^k - 80 \cdot 22 \\
&= 81 \cdot P_k - 64 \cdot 17^k - 1760.
\end{aligned}$$

Since $$P_k \;\vdots\; 16$$; $$64 \cdot 17^k \;\vdots\; 16$$; and $$1760 \;\vdots\; 16$$, therefore $$P_{k+1} \;\vdots\; 16$$.

It follows that $$3^{4n - 2} + 17^n + 22$$ is divisible by $$16$$ for every positive integer $$n$$.

**Nhận xét.** Các bạn được thưởng kì này *(Tài trợ: Hồng Hà)* là: *Nguyễn Chí Công*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Trúc Quỳnh*, 8/1, THCS Lê Văn Thiêm, TP. Hà Tĩnh, **Hà Tĩnh**.

*Hà Mai*
