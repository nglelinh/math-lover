---
layout: ttt_article
title: "Dựng đường cao thế nào? & Kết quả Tam giác cân đặc biệt"
issue: "200-201"
section: "Compa vui... tính"
author: "Phạm Tuấn Khải, Vũ Đình Hòa"
pages: "12"
order: 120
---

## Kì này: Dựng đường cao thế nào?

**Bài toán.** Cho $$\triangle ABC$$ có $$\widehat{A} > 90^\circ$$, trong tờ giấy chỉ có cạnh $$BC$$, tia $$Bx$$ và tia $$Cy$$ (tia $$Bx$$ trùng với tia $$BA$$, tia $$Cy$$ trùng với tia $$CA$$), điểm $$A$$ nằm ngoài tờ giấy. Chỉ sử dụng thước thẳng và compa, hãy dựng điểm $$H$$ là hình chiếu vuông góc của điểm $$A$$ trên cạnh $$BC$$.

*Phạm Tuấn Khải (Hà Nội)*

**Đính chính.** *Do sơ suất, tòa soạn đã ghi nhầm tên tác giả của bài toán kì trước. Bài toán "Tam giác cân đặc biệt" đăng trên TTT2 số 197 + 198 của tác giả Thái Nhật Phượng (GV. THCS Cam Nghĩa, Cam Ranh, Khánh Hòa). Thành thật xin lỗi tác giả và bạn đọc.*

## Kết quả (TTT2 số 197+198) — Tam giác cân đặc biệt

<figure class="ttt-figure">
  <img src="/public/ttt/200-201/figures/dung-duong-cao-the-nao-fig1.svg" alt="Tam giác cân ABC tại A có đường cao BH">
  <figcaption>Hình vẽ: Tam giác cân \(ABC\) tại \(A\) với đường cao \(BH\).</figcaption>
</figure>

Đặt $$AB = AC = x$$, $$BC = y$$.

- **Bài toán thuận.** Vì $$\widehat{A} = 30^\circ$$ cho nên

$$BH = \frac{x}{2},\quad AH = \frac{x\sqrt{3}}{2} \Rightarrow CH = x - \frac{x\sqrt{3}}{2} = \frac{x(2 - \sqrt{3})}{2}.$$

Áp dụng định lí Pythagoras vào $$\triangle BCH$$ ta có

$$y^2 = \left(\frac{x}{2}\right)^2 + \frac{(2 - \sqrt{3})^2 x^2}{4} = (2 - \sqrt{3})x^2.$$

Do đó $$y = x\sqrt{2 - \sqrt{3}} = x\frac{\sqrt{3} - 1}{\sqrt{2}}$$.

Suy ra

$$AB - BC\sqrt{2} = x - \frac{x(\sqrt{3} - 1)}{\sqrt{2}} \cdot \sqrt{2} = x(2 - \sqrt{3}) = 2CH.$$

- **Bài toán đảo.** Nếu có $$AB - BC\sqrt{2} = 2CH$$ thì $$AB > BC$$, từ đó suy ra $$\widehat{A}$$ không lớn hơn $$60^\circ$$.

Vì $$AB^2 - AH^2 = BC^2 - CH^2$$ ($$= BH^2$$) nên

$$x^2 - \left(\frac{x + y\sqrt{2}}{2}\right)^2 = y^2 - \left(\frac{x - y\sqrt{2}}{2}\right)^2$$

$$\Leftrightarrow y^2 + \sqrt{2}yx - x^2 = 0$$

$$\Leftrightarrow \left(y - \frac{(\sqrt{6} - \sqrt{2})x}{2}\right)\left(y + \frac{(\sqrt{6} - \sqrt{2})x}{2}\right) = 0$$

$$\Leftrightarrow y - \frac{(\sqrt{6} - \sqrt{2})x}{2} = 0 \Leftrightarrow y = \frac{(\sqrt{6} - \sqrt{2})x}{2}.$$

Thay $$x, y$$ vào đẳng thức $$AB - BC\sqrt{2} = 2CH$$, ta có

$$BH^2 = y^2 - CH^2 = \left(\frac{(\sqrt{6} - \sqrt{2})x}{2}\right)^2 - \left(\frac{x - \frac{(\sqrt{6} - \sqrt{2})x}{2} \cdot \sqrt{2}}{2}\right)^2 = \frac{x^2}{4}$$

$$\Rightarrow BH = \frac{x}{2}.$$

Tam giác $$ABH$$ vuông tại $$H$$ có $$BH = \frac{AB}{2}$$ nên $$\widehat{A} = 30^\circ$$.

**Nhận xét.** Các bạn sau được thưởng kì này: *Nguyễn Minh Vương*, 9A5, THCS Cầu Giấy, Q. Cầu Giấy, **Hà Nội**; *Phạm Việt Anh*, 9D, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Lê Thị Diệu Thúy*, 9A, THCS Bình Định, Đức Thọ, **Hà Tĩnh**.

*Vũ Đình Hòa*
