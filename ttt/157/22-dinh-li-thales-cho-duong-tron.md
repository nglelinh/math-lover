---
layout: ttt_article
title: "Định lí Thalès cho đường tròn"
issue: "157"
order: 220
pages: "22-23"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "Thái Nhật Phượng (GV. THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)"
---

Trong chuyên mục *Nhìn ra thế giới*, Toán Tuổi thơ số 96 tháng 02 năm 2011 có giới thiệu một bài toán của "Cuộc thi đồng đội toán Baltic Way" như sau:

**Bài toán.** Cho 3 cung tròn $$(C_1), (C_2), (C_3)$$ có 2 điểm chung $$A$$ và $$B$$. Cả 3 cung này ở cùng một phía đối với $$AB$$, trong đó $$(C_2)$$ nằm giữa $$(C_1)$$ và $$(C_3)$$. Tia $$Bx$$ cắt $$(C_1), (C_2), (C_3)$$ lần lượt tại $$M_1, M_2, M_3$$. Tia $$By$$ cắt $$(C_1), (C_2), (C_3)$$ lần lượt tại $$K_1, K_2, K_3$$. Chứng minh rằng

$$\frac{M_1M_2}{M_2M_3} = \frac{K_1K_2}{K_2K_3}.$$

<figure class="ttt-figure">
  <img src="/public/ttt/157/figures/22-dinh-li-thales-cho-duong-tron-fig1.svg" alt="Ba cung tròn (C1), (C2), (C3) đi qua A, B và hai tia Bx, By">
  <figcaption>Ba cung tròn \((C_1), (C_2), (C_3)\) đi qua \(A, B\) bị cắt bởi hai tia \(Bx, By\)</figcaption>
</figure>

*(Lời giải đăng trên TTT số 98. Hướng dẫn: Xét các tam giác đồng dạng $$\triangle AM_iM_j$$ và $$\triangle AK_iK_j$$, $$i, j \in \{1; 2; 3\}$$)*

Kết quả của bài toán trên ta gọi là định lí Thalès trong đường tròn. Bài viết này sẽ mở rộng, bổ sung thêm một số tính chất khác của định lí Thalès trong đường tròn.

**1.** Vẽ tiếp các cung tròn $$(C_4), (C_5), \dots, (C_n)$$ có 2 điểm chung $$A$$ và $$B$$ và gọi các giao điểm của các tia $$Bx$$ và $$By$$ với các cung tròn trên tương ứng là $$M_4, M_5, \dots, M_n$$ và $$K_4, K_5, \dots, K_n$$. Ta sẽ chứng minh $$\widehat{M_iAM_j}$$ không đổi với $$i, j \in \{1, 2, \dots, n\}$$ và $$i \neq j$$ khi tia $$Bx$$ thay đổi. $$(1)$$

Gọi $$(C_1), (C_2), (C_3)$$ lần lượt là cung chứa góc $$\alpha, \beta, \gamma$$ có 2 điểm chung $$A$$ và $$B$$.

Ta có $$\widehat{M_1AM_2} = \widehat{AM_1B} - \widehat{AM_2B} = \alpha - \beta$$ không đổi.

Tương tự $$\widehat{M_2AM_3} = \beta - \gamma$$ không đổi, $$\widehat{M_1AM_3} = \alpha - \gamma$$ không đổi, ...

**2.** Vì $$\widehat{AK_1M_1} = \widehat{ABM_2} = \widehat{AK_2M_2}$$ và $$\widehat{M_1AK_1} = \widehat{xBy} = \widehat{M_2AK_2}$$ nên $$\triangle AM_1K_1 \sim \triangle AM_2K_2$$. Tương tự ta có $$\triangle AM_iK_i \sim \triangle AM_jK_j$$ với $$i, j \in \{1, 2, \dots, n\}$$ và $$i \neq j$$.

**3.** Xét tia $$Bx$$ nằm giữa hai tia $$By$$ và $$BA$$.

Ta có $$\widehat{AM_1K_1} = \widehat{AM_2K_2}$$ (vì $$\triangle AM_1K_1 \sim \triangle AM_2K_2$$), mà $$\widehat{AM_1B} > \widehat{AM_2B}$$ nên $$\widehat{BM_1K_1} < \widehat{BM_2K_2}$$.

Tương tự ta có

$$\widehat{BM_1K_1} < \widehat{BM_2K_2} < \widehat{BM_3K_3} < \dots < \widehat{BM_nK_n}.$$

Suy ra $$M_1K_1, M_2K_2, M_3K_3, \dots, M_nK_n$$ đôi một cắt nhau.

Gọi $$D, E, F$$ thứ tự là giao điểm của $$M_1K_1$$ với $$M_2K_2$$, $$M_2K_2$$ với $$M_3K_3$$, $$M_1K_1$$ với $$M_3K_3$$.

Từ $$\triangle AM_1K_1 \sim \triangle AM_2K_2 \sim \triangle AM_3K_3$$ suy ra $$\widehat{AK_1D} = \widehat{AK_2E} = \widehat{AK_3F}$$ và $$\widehat{AM_1D} = \widehat{AM_2E} = \widehat{AM_3F}$$.

Suy ra các tứ giác sau nội tiếp: $$AK_1K_2D, AK_2K_3E, AK_1K_3F, AM_1M_2D, AM_2M_3E, AM_1M_3F$$.

Do đó

$$\widehat{M_1DM_2} = \widehat{M_1AM_2} = \alpha - \beta, \quad \widehat{M_2EM_3} = \widehat{M_2AM_3} = \beta - \gamma, \quad \widehat{M_1FM_3} = \widehat{M_1AM_3} = \alpha - \gamma.$$

Tức là các đường thẳng $$M_1K_1, M_2K_2, M_3K_3$$ đôi một cắt nhau tạo thành góc không đổi khi các tia $$Bx, By$$ thay đổi.

**4.**

<figure class="ttt-figure">
  <img src="/public/ttt/157/figures/22-dinh-li-thales-cho-duong-tron-fig2.svg" alt="Các tâm O1, O2, O3 và đường kính AO1N1, AO2N2, AO3N3">
  <figcaption>Các tâm \(O_1, O_2, O_3\) và các đường kính \(AO_1N_1, AO_2N_2, AO_3N_3\)</figcaption>
</figure>

Gọi $$O_1, O_2, O_3$$ lần lượt là tâm của các cung $$(C_1), (C_2), (C_3)$$ và vẽ các đường kính $$AO_1N_1, AO_2N_2, AO_3N_3$$. Gọi $$I$$ là trung điểm của $$AB$$, ta có $$IO_1, O_1O_2, O_2O_3$$ là các đường trung bình của các tam giác $$ABN_1, AN_1N_2, AN_2N_3$$.

Mà $$I, O_1, O_2, O_3$$ thẳng hàng nên $$B, N_1, N_2, N_3$$ thẳng hàng. Vì $$O_1O_3 \parallel N_1N_3$$ nên $$N_2N_1 = k N_2N_3 \Leftrightarrow O_2O_1 = k O_2O_3$$. $$(2)$$

Từ $$(1)$$ suy ra $$\triangle AM_1M_2 \sim \triangle AN_1N_2 \Rightarrow \frac{M_1M_2}{N_1N_2} = \frac{AM_2}{AN_2}$$ và $$\triangle AM_2M_3 \sim \triangle AN_2N_3 \Rightarrow \frac{M_2M_3}{N_2N_3} = \frac{AM_2}{AN_2}$$.

Do đó

$$\frac{M_1M_2}{N_1N_2} = \frac{M_2M_3}{N_2N_3} \Leftrightarrow \frac{M_1M_2}{M_2M_3} = \frac{N_1N_2}{N_2N_3}.$$

Kết hợp với $$(2)$$ suy ra

$$\frac{M_iM_j}{M_iM_t} = \frac{N_iN_j}{N_iN_t} = \frac{O_iO_j}{O_iO_t}$$

(không đổi) với $$i, j, t \in \{1, 2, \dots, n\}$$.

Nói riêng $$M_2$$ là trung điểm của $$M_1M_3$$ khi và chỉ khi $$O_2$$ là trung điểm của $$O_1O_3$$.

**5.** Từ các kết quả trên suy ra

$$\frac{M_iM_j}{M_iM_t} = \frac{N_iN_j}{N_iN_t} = \frac{K_iK_j}{K_iK_t}$$

hay tỉ số $$\frac{M_iM_j}{K_iK_j} = \frac{M_iM_t}{K_iK_t}$$ không đổi với các chỉ số khác nhau $$i, j, t \in \{1; 2; 3; \dots; n\}$$.

**6.**

<figure class="ttt-figure">
  <img src="/public/ttt/157/figures/22-dinh-li-thales-cho-duong-tron-fig3.svg" alt="Điều kiện thẳng hàng A, M1, K2 và A, M2, K3">
  <figcaption>Trường hợp \(A, M_1, K_2\) thẳng hàng và \(A, M_2, K_3\) thẳng hàng</figcaption>
</figure>

Ta có $$A, M_1, K_2$$ thẳng hàng $$\Leftrightarrow \widehat{AM_1B} = \widehat{AK_2B} + \widehat{xBy} \Leftrightarrow \widehat{xBy} = \alpha - \beta$$.

Tương tự $$A, M_2, K_3$$ thẳng hàng $$\Leftrightarrow \widehat{xBy} = \beta - \gamma$$.

Vậy $$A, M_1, K_2$$ thẳng hàng và $$A, M_2, K_3$$ thẳng hàng $$\Leftrightarrow \widehat{xBy} = \alpha - \beta = \beta - \gamma$$.

**7.** Đảo lại nếu có $$\alpha - \beta = \beta - \gamma$$ thì $$A, M_1, K_2$$ thẳng hàng $$\Leftrightarrow A, M_2, K_3$$ thẳng hàng.

Thật vậy: $$A, M_1, K_2$$ thẳng hàng $$\Leftrightarrow \widehat{xBy} = \alpha - \beta \Leftrightarrow \widehat{xBy} = \beta - \gamma \Leftrightarrow A, M_2, K_3$$ thẳng hàng.

**8.** Giả sử $$\alpha - \beta = \beta - \gamma$$. Trên $$(C_2)$$ và $$(C_3)$$ lần lượt lấy $$K_2$$ và $$M_3$$ sao cho $$AM_3 = AK_2 = AB$$. Tia $$BM_3$$ cắt $$(C_1), (C_2)$$ lần lượt tại $$M_1, M_2$$. Tia $$BK_2$$ cắt $$(C_3)$$ tại $$K_3$$. Thế thì $$A, M_1, K_2$$ thẳng hàng và $$A, M_2, K_3$$ thẳng hàng.

*Chứng minh.* Từ $$AM_3 = AK_2 = AB$$, suy ra

$$\begin{aligned}
\widehat{ABK_2} &= \widehat{AK_2B}; \quad \widehat{ABM_3} = \widehat{AM_3B} = \widehat{AK_3B} \\
\Rightarrow \widehat{AK_2B} &= \widehat{ABK_2} = \widehat{ABM_3} + \widehat{M_3BK_3} = \widehat{AK_3B} + \widehat{M_3BK_3} \\
\Rightarrow \widehat{M_3BK_3} &= \beta - \gamma = \alpha - \beta.
\end{aligned}$$

Vậy $$A, M_1, K_2$$ thẳng hàng và $$A, M_2, K_3$$ thẳng hàng.

**9.** Nếu $$A, M_1, K_2$$ thẳng hàng và $$A, M_2, K_3$$ thẳng hàng thì $$\widehat{M_1AK_1} = \widehat{M_1AM_2} = \widehat{M_2AM_3} = \widehat{xBy}$$.

Bài toán trên còn có những tính chất thú vị và ứng dụng nào khác? Các bạn hãy tiếp tục khai thác nhé.

## Bài tập áp dụng

**Bài 1.** Vẽ ba cung tròn $$(C_1), (C_2), (C_3)$$ thứ tự là các cung chứa góc $$90^\circ, 70^\circ, 50^\circ$$ cùng dựng trên đoạn thẳng $$AB$$ và nằm cùng một phía đối với $$AB$$. Lấy $$D \in (C_2)$$ sao cho $$AD = AB$$. Gọi $$E$$ là giao điểm của $$AD$$ và đường tròn $$(C_1)$$, $$F$$ là giao điểm của $$BE$$ và đường tròn $$(C_3)$$. Tính $$\widehat{BFD}$$.

**Bài 2.** Vẽ ba cung tròn $$(C_1), (C_2), (C_3)$$ thứ tự có tâm là $$O_1, O_2, O_3$$ sao cho $$O_1O_2 = O_2O_3$$ cùng dựng trên đoạn thẳng $$AB$$ và nằm cùng một phía đối với $$AB$$, lấy $$M \in (C_2)$$. Tia $$AM$$ cắt $$(C_1), (C_3)$$ thứ tự tại $$C$$ và $$D$$. Tia $$BM$$ cắt $$(C_1), (C_3)$$ thứ tự tại $$E$$ và $$F$$. Chứng minh rằng $$CF \parallel DE$$.
