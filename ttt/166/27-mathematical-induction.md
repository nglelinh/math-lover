---
layout: ttt_article
title: "Mathematical Induction (Quy nạp toán học)"
slug: "27-mathematical-induction"
section: "Học Toán bằng tiếng Anh"
author: "Vũ Kim Thủy"
issue: 166
month: 12
year: 2016
order: 270
pages: "27"
lang: vi
permalink: /ttt/166/27-mathematical-induction/
---

**1.** We wish to prove that a proposition or a statement (or a formula) $$P_n$$ is true for all integral values of $$n$$ greater than or equal to some integer $$m$$. There is an extended version of mathematic induction that can be used to accomplish this. The inductive step 3 remains essentially in unchanged, and in step 2 we simply replace $$P_1$$ by $$P_m$$ ($$m \ge 1$$).

The steps are:

- **Step 1.** Let $$m$$ be an integer. For each integer $$n \ge m$$, let $$P_n$$ be the proposition or a statement (or a formula).
- **Step 2.** Show that $$P_m$$ is true.
- **Step 3.** Assume the proposition is true for some integer $$k \ge m$$, where $$k \in \mathbb{Z}^+$$. Then prove that $$P_{k+1}$$ is true.
- **Step 4.** Combining step 2 and step 3 we have a conclusion: Since $$P_m$$ is true and $$P_k$$ is true, deduce that $$P_{k+1}$$ is true, by mathematical induction, the proposition $$P_n$$ is true for all integer $$n \ge m$$.

**Example.** Prove by induction that $$3^{4n - 2} + 17^n + 22$$ is divisible by 16 for every positive integer $$n$$.

**Prove.**

- **Step 1.** Let $$P_n$$ be $$3^{4n - 2} + 17^n + 22 \ \vdots \ 16$$ for every positive integer $$n$$.
- **Step 2.** $$P_1$$ is $$3^{4 - 2} + 17 + 22 \ \vdots \ 16$$ because $$3^{4 - 2} + 17 + 22 = 48$$. Therefore $$P_1$$ is true.

## 2. Math terms

| English | Tiếng Việt |
| --- | --- |
| *proposition* | mệnh đề |
| *statement* | mệnh đề, câu |
| *formula* | công thức |
| *assume* | giả sử |
| *combining* | hợp lại, tổ hợp lại |
| *conclusion* | kết luận |
| *divisible by* | chia hết cho |

## 3. Practice

*Nhiệm vụ của bạn: Dịch đoạn bài nói về Quy nạp toán học. Dựa vào các từ đã cho và 4 bước của lí thuyết, hãy viết tiếp Step 3, Step 4 cho proof trên. Bài viết tốt và gửi sớm sẽ có phần thưởng.*
