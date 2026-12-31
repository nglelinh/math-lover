---
layout: ttt_article
title: "Có sơ suất nào không? — Kết quả Lời giải có đúng không?"
issue: "277"
month: 3
year: 2026
lang: vi
section: "Sai ở đâu? Sửa cho đúng"
author: "Nguyễn Tấn Ngọc (Trường THCS Bình Định, Gia Lai)"
pages: "23"
order: 23
permalink: /ttt/277/23-co-so-suat-nao-khong/
---

### CÓ SƠ SUẤT NÀO KHÔNG?

**NGUYỄN TẤN NGỌC** *(Trường THCS Bình Định, Gia Lai)*

**Bài toán.** Cho tam giác $$ABC$$ vuông tại $$A$$ ($$AB < AC$$) và $$M$$ là điểm thay đổi trên cạnh huyền $$BC$$. Trên đường trung trực của đoạn thẳng $$AM$$ lấy hai điểm $$P, Q$$ sao cho $$\widehat{APQ} = \widehat{ABC}$$, $$\widehat{AQP} = \widehat{ACB}$$. Xác định vị trí của điểm $$M$$ trên cạnh $$BC$$ để tam giác $$APQ$$ có diện tích nhỏ nhất.

**Lời giải.** Gọi $$I$$ là trung điểm của $$AM$$ thì $$PQ$$ vuông góc với $$AM$$ tại $$I$$. Kẻ $$AH$$ vuông góc với cạnh huyền $$BC$$ tại $$H$$ thì $$H$$ là điểm cố định.

<figure class="ttt-figure">
  <img src="/public/ttt/277/figures/co-so-suat-nao-khong-fig1.svg" alt="Hình vẽ Có sơ suất nào không?">
  <figcaption>Hình vẽ minh họa bài toán</figcaption>
</figure>

Do $$\triangle PMQ = \triangle PAQ$$ nên $$\widehat{PMQ} = \widehat{PAQ} = 90^\circ$$, suy ra tứ giác $$APMQ$$ nội tiếp đường tròn đường kính $$PQ$$, dẫn đến $$PQ \ge AM$$.

Từ đó

$$
S_{APQ} = \dfrac{1}{2}PQ \cdot AI = \dfrac{1}{4}PQ \cdot AM \ge \dfrac{1}{4}AM^2 \ge \dfrac{1}{4}AH^2 \text{ (không đổi)}.
$$

Vậy tam giác $$APQ$$ có diện tích nhỏ nhất là $$\dfrac{1}{4}AH^2$$ và đạt được giá trị này khi $$M$$ trùng với $$H$$.

*Theo bạn, lời giải trên có sơ suất nào không?*

### Kết quả *(TTT2 số 275)*: LỜI GIẢI CÓ ĐÚNG KHÔNG?

**Phân tích.** Lời giải xét thiếu trường hợp cả hai hệ phương trình đã cho cùng vô nghiệm.

**Lời giải đúng.** Hai hệ phương trình tương đương là hai hệ phương trình có cùng tập nghiệm. Ta xét hai trường hợp sau:

TH1: Cả hai hệ phương trình đã cho đều có nghiệm. Giả sử hệ thứ nhất có nghiệm $$(x, y)$$ thì $$(x, y)$$ cũng là nghiệm của hệ thứ hai. Do đó $$(x, y)$$ phải thỏa mãn hệ phương trình sau đây

$$
\begin{cases} 2x + y = 5 \\ 3x - 5y = 1. \end{cases}
$$

Giải hệ phương trình mới này, ta được $$(x, y) = (2, 1)$$. Thay $$(x, y) = (2, 1)$$ vào hai hệ phương trình đã cho, ta thu được $$a = 7$$, $$b = -3$$.

Ngược lại, với $$a = 7$$, $$b = -3$$ thì hai hệ đã cho trở thành

$$
\begin{cases} 2x + y = 5 \\ 7x - 2y = 12 \end{cases} \quad \text{và} \quad \begin{cases} 4x - 9y = -1 \\ 3x - 5y = 1. \end{cases}
$$

Rõ ràng hai hệ này tương đương, vì chúng cùng có nghiệm duy nhất $$(x, y) = (2, 1)$$.

TH2: Cả hai hệ phương trình đã cho đều vô nghiệm.

Lúc này ta có

$$
\begin{cases} \dfrac{a}{2} = \dfrac{-2}{1} \ne \dfrac{12}{5} \\ \dfrac{4}{3} = \dfrac{3b}{-5} \ne \dfrac{-1}{2} \end{cases} \Leftrightarrow \begin{cases} a = -4 \\ b = -\dfrac{20}{9}. \end{cases}
$$

Vậy với $$a = 7$$, $$b = -3$$ hoặc $$a = -4$$, $$b = -\dfrac{20}{9}$$ thì hai hệ phương trình đã cho tương đương với nhau.

**Nhận xét.** Chỉ có bạn sau đưa ra lời giải đúng: *Trần Sơn Hà*, 7D, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**.

**VI MẠNH TƯỜNG**
