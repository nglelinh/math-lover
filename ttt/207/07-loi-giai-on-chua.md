---
layout: ttt_article
title: "Lời giải ổn chưa?"
issue: "207"
order: 70
pages: "7"
section: "Sai ở đâu? Sửa cho đúng"
author: "Đậu Công Nho (Trường THCS Diễn Bích, Diễn Châu, Nghệ An)"
---

**Bài toán.** Cho phương trình $$x^2 - 2(m + 2)x + m^2 - 9 = 0$$ ($$x$$ là ẩn, $$m$$ là tham số). Tìm $$m$$ để phương trình có hai nghiệm $$x_1, x_2$$ thỏa mãn $$\lvert x_1 - x_2 \rvert = x_1 + x_2$$.

*Một bạn đã có lời giải như sau:*

Phương trình có hai nghiệm $$x_1, x_2$$ khi $$\Delta' \ge 0 \Leftrightarrow (m + 2)^2 - (m^2 - 9) \ge 0 \Leftrightarrow 4m + 13 \ge 0 \Leftrightarrow m \ge -\dfrac{13}{4}$$.

Theo định lí Vi-ét ta có

$$\begin{cases} x_1 + x_2 = 2m + 4 \\ x_1 x_2 = m^2 - 9. \end{cases}$$

Ta có $$\lvert x_1 - x_2 \rvert = x_1 + x_2 \Leftrightarrow (x_1 - x_2)^2 = (x_1 + x_2)^2 \Leftrightarrow x_1 x_2 = 0 \Leftrightarrow m^2 - 9 = 0 \Leftrightarrow m = \pm 3$$ (thỏa mãn).

Vậy $$m = \pm 3$$ là giá trị cần tìm.

**Nhận xét.** Rõ ràng khi $$m = -3$$ thì phương trình trở thành $$x^2 + 2x = 0$$.

Phương trình này có hai nghiệm $$x_1 = 0$$ và $$x_2 = -2$$. Hai nghiệm này không thỏa mãn $$\lvert x_1 - x_2 \rvert = x_1 + x_2$$.

*Các bạn thấy lời giải trên ổn chưa?*

## Kết quả (TTT2 số 204+205): Lời giải được chưa?

**Nhận xét:** Bạn đó đã ngộ nhận ba điểm $$H, B, I$$ thẳng hàng trong suy luận

$$\widehat{MIH} = \frac{1}{2}(\text{sđ}\ \overset{\frown}{HM} - \text{sđ}\ \overset{\frown}{HC}) = \frac{1}{2}\text{sđ}\ \overset{\frown}{MC},$$

do đó lời giải chưa được.

**Lời giải đúng:** Gọi $$I$$ là giao điểm của $$EF$$ và $$MC$$, ta chứng minh $$A, B, I$$ thẳng hàng bằng cách chứng minh $$\widehat{ABM} + \widehat{MBI} = 180^\circ$$.

<figure class="ttt-figure">
  <img src="/public/ttt/207/figures/07-loi-giai-on-chua-fig1.svg" alt="Hình vẽ kết quả bài Lời giải được chưa?" />
  <figcaption>Hình vẽ lời giải đúng bài Lời giải được chưa?</figcaption>
</figure>

Ta có $$AMCB$$ là tứ giác nội tiếp nên $$\widehat{MAB} = \widehat{BCI}$$.

Tam giác $$O'ME$$ cân tại $$O'$$ nên ta có $$\widehat{O'ME} = \widehat{O'EM}$$.

Suy ra $$\widehat{MAB} = \widehat{MFE}$$ (vì cùng phụ với $$\widehat{O'ME} = \widehat{O'EM}$$).

Lại có $$\widehat{MFE} = \widehat{BFI}$$ (hai góc đối đỉnh).

Từ đó suy ra $$\widehat{BCI} = \widehat{BFI}$$.

Do đó tứ giác $$BFCI$$ nội tiếp.

Suy ra $$\widehat{FCI} + \widehat{FBI} = 180^\circ$$. (1)

Mặt khác, tứ giác $$EMCF$$ nội tiếp nên $$\widehat{FCI} = \widehat{FEM}$$.

Mà $$\widehat{FEM} = \widehat{HMA} = \widehat{FBA}$$ (cùng phụ với $$\widehat{HMB}$$).

Do đó $$\widehat{FCI} = \widehat{FBA}$$. (2)

Từ (1) và (2) suy ra $$\widehat{ABM} + \widehat{MBI} = 180^\circ$$.

Vậy $$AB, EF, CM$$ đồng quy.

**Nhận xét.** Không bạn nào phát hiện ra lỗi sai và có lời giải đúng. Phần thưởng kì này xin được để trao vào kì sau.

**VI MẠNH TƯỜNG**
