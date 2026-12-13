---
layout: ttt_article
title: "Trận đấu thứ một trăm ba mươi lăm"
issue: "157"
order: 210
pages: "21"
section: "Thách đấu! Thách đấu đây!"
author: "Nguyễn Minh Hà"
---

## Trận đấu thứ một trăm ba mươi lăm

- **Người thách đấu:** *Nguyễn Minh Hà*, GV. trường THPT chuyên Đại học Sư phạm Hà Nội.
- **Bài toán thách đấu:** Cho hai điểm $$A, B$$ thuộc đường tròn $$(O)$$. Hai đường tròn $$(I), (K)$$ tiếp xúc ngoài với nhau tại $$C$$, cùng tiếp xúc với $$AB$$ và cùng tiếp xúc trong với đường tròn $$(O)$$ ($$I, K$$ cùng nằm trên một nửa mặt phẳng có bờ là đường thẳng $$AB$$). Tìm quỹ tích điểm $$C$$ khi hai đường tròn $$(I), (K)$$ thay đổi.
- **Xuất xứ:** Sáng tác.
- **Thời hạn:** Trước ngày 08.4.2016 theo dấu bưu điện.

## Kết quả Trận đấu thứ một trăm ba mươi ba (TTT2 số 155)

Bài toán này không khó nhưng chỉ có một bạn tham gia giải với lời giải quá dài. Do đó không có võ sĩ nào đăng quang trong trận đấu này. Sau đây là lời giải chuẩn của bài toán.

Ta cần có một bổ đề.

**Bổ đề.** Cho tam giác $$ABC$$ và điểm $$M$$ thuộc đoạn $$BC$$. Một đường thẳng bất kì theo thứ tự cắt các đoạn $$AB, AC, AM$$ tại $$B', C', M'$$ (khác $$A$$). Khi đó

$$\frac{AM}{AM'} = \frac{MC}{BC} \cdot \frac{AB}{AB'} + \frac{MB}{CB} \cdot \frac{AC}{AC'}.$$

*Chứng minh.* Dựng các điểm $$E, F$$ thuộc $$AM$$ sao cho $$BE \parallel CF \parallel B'C'$$ (hình 1).

Không mất tính tổng quát, giả sử $$AE \ge AF$$.

<figure class="ttt-figure">
  <img src="/public/ttt/157/figures/21-tran-dau-thu-135-fig1.svg" alt="Hình 1 — Bổ đề chứng minh tỉ số trên đường thẳng cắt tam giác">
  <figcaption>Hình 1</figcaption>
</figure>

Vì $$BE \parallel CF \parallel B'C'$$ nên

$$\frac{AB}{AB'} = \frac{AE}{AM'}; \quad \frac{AC}{AC'} = \frac{AF}{AM'}; \quad \frac{ME}{MB} = \frac{MF}{MC}.$$

Do đó

$$\begin{aligned}
\frac{MC}{BC} \cdot \frac{AB}{AB'} + \frac{MB}{CB} \cdot \frac{AC}{AC'} &= \frac{MC}{BC} \cdot \frac{AE}{AM'} + \frac{MB}{CB} \cdot \frac{AF}{AM'} \\
&= \frac{MC(AM + ME) + MB(AM - MF)}{BC \cdot AM'} \\
&= \frac{(MC + MB)AM}{BC \cdot AM'} = \frac{AM}{AM'}.
\end{aligned}$$

**Trở lại giải bài toán thách đấu.**

Đặt $$BC = a$$; $$CA = b$$; $$AB = c$$. Gọi $$A_1$$ là giao điểm của $$AO$$ và $$BC$$ (hình 2). Vẽ $$AH \perp BC$$ và $$IK \perp BC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/157/figures/21-tran-dau-thu-135-fig2.svg" alt="Hình 2 — Tam giác ABC với các đường phân giác và đường cao AH, IK">
  <figcaption>Hình 2</figcaption>
</figure>

Theo bổ đề trên và tính chất đường phân giác, ta có

$$\begin{aligned}
\frac{AA_1}{AI} &= \frac{A_1B}{CB} \cdot \frac{AC}{AB_1} + \frac{A_1C}{BC} \cdot \frac{AB}{AC_1} \\
&= \frac{c}{b + c} \cdot \frac{a + c}{c} + \frac{b}{b + c} \cdot \frac{a + b}{b} = \frac{2a + b + c}{b + c}. \quad (1)
\end{aligned}$$

Vì $$IK \parallel AH$$; $$S_{IBC} = S_{ICA} + S_{IAB}$$ nên

$$\frac{AI}{AA_1} = \frac{IK}{AH} = \frac{IK \cdot BC}{AH \cdot BC} = \frac{\frac{1}{2} S_{IBC}}{\frac{1}{2} S_{ABC}} = \frac{S_{IBC} + S_{ICA} + S_{IAB}}{2 S_{ABC}} = \frac{1}{2}.$$

Do đó

$$\frac{AA_1}{AI} = 2. \quad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra

$$\frac{2a + b + c}{b + c} = 2.$$

Vậy $$a = \frac{1}{3}(a + b + c)$$.
