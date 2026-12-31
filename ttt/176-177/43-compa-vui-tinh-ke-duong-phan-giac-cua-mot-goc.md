---
layout: ttt_article
title: "Kẻ đường phân giác của một góc & Kết quả: Hình vuông nội tiếp tam giác"
issue: "176-177"
section: "Compa vui tính"
author: "Nguyễn Việt Hải (Hà Nội), Anh Compa"
pages: "43"
order: 43
---

## Kì này: Kẻ đường phân giác của một góc

**Bài toán.** Trên một mảnh giấy đã vẽ hai đường thẳng $$a$$ và $$b$$ cắt nhau tại một điểm nằm ngoài mảnh giấy. Chỉ dùng thước thẳng và compa, bạn hãy dựng trên mảnh giấy đó đường phân giác của góc (nhỏ hơn $$180^\circ$$) tạo bởi hai đường thẳng $$a$$ và $$b$$ sao cho số thao tác dựng hình là ít nhất (kẻ một đường thẳng hoặc vẽ một đường tròn coi là một thao tác).

*NGUYỄN VIỆT HẢI (Hà Nội)*

## Kết quả: Hình vuông nội tiếp tam giác *(TTT2 số 173+174)*

<figure class="ttt-figure"><img src="/public/ttt/176-177/figures/43-compa-vui-tinh-ke-duong-phan-giac-cua-mot-goc-fig1.svg" alt="Hình dựng hình vuông MNPQ nội tiếp tam giác ABC với đường cao AH và hình vuông phụ M1N1P1Q1"><figcaption>Dựng hình vuông \(MNPQ\) nội tiếp tam giác \(ABC\) bằng phép vị tự qua hình vuông phụ \(M_1N_1P_1Q_1\) và đường cao \(AH\)</figcaption></figure>

**Lời giải.**

**a)** Xét tam giác $$ABC$$. Giả sử hình vuông $$MNPQ$$ có cạnh $$MN$$ nằm trên cạnh $$BC = a$$, điểm $$P$$ thuộc cạnh $$AC$$ và điểm $$Q$$ thuộc cạnh $$AB$$. Vẽ đường cao $$AH = h_a$$ và $$AH$$ cắt $$PQ$$ tại $$K$$. Đặt $$PQ = PN = HK = x$$.

*Cách 1.*

- Dựng hình vuông $$M_1N_1P_1Q_1$$ có điểm $$Q_1$$ thuộc cạnh $$AB$$ và cạnh $$M_1N_1$$ nằm trên cạnh $$BC$$ với điểm $$P_1$$ nằm trong tam giác $$ABC$$.
- Dựng tia $$BP_1$$, tia này cắt cạnh $$AC$$ tại điểm $$P$$.
- Dựng đường thẳng $$PQ \parallel BC$$ và cắt cạnh $$AB$$ tại điểm $$Q$$.
- Dựng đường thẳng $$QM \perp BC$$ và cắt cạnh $$BC$$ tại $$M$$.
- Dựng đường thẳng $$PN \perp BC$$ và cắt cạnh $$BC$$ tại $$N$$.

Từ các cặp tam giác đồng dạng $$BQP$$ và $$BQ_1P_1$$, $$BNP$$ và $$BN_1P_1$$ suy ra $$MNPQ$$ là hình chữ nhật, mà $$QP = PN$$ nên $$MNPQ$$ là hình vuông.

*Cách 2.*

- **Phân tích.** Vì $$PQ \parallel BC$$ nên theo hệ quả của định lí Thales ta có

$$
\frac{x}{BC} = \frac{PQ}{BC} = \frac{AQ}{AB} = \frac{AK}{AH} = \frac{AH - HK}{AH} = \frac{AH - x}{AH}.
$$

Suy ra

$$
x \cdot AH = BC \cdot AH - x \cdot BC \Leftrightarrow x(BC + AH) = BC \cdot AH,
$$

hay là $$x(a + h_a) = a \cdot h_a$$. $$(1)$$

- **Cách dựng.**
  - Dựng $$AH \perp BC$$ tại điểm $$H$$.
  - Dựng đoạn thẳng tỉ lệ thứ tư $$x$$ thỏa mãn

  $$
  \frac{x}{h_a} = \frac{a}{a + h_a}.
  $$

  - Dựng điểm $$K$$ trên $$HA$$ sao cho $$HK = x$$.
  - Dựng đường thẳng $$QP \perp AK$$ và đi qua $$K$$, đường thẳng này cắt $$AB$$ tại $$Q$$ và cắt $$AC$$ tại $$P$$.
  - Dựng đường thẳng $$QM \perp BC$$ và cắt cạnh $$BC$$ tại $$M$$.
  - Dựng đường thẳng $$PN \perp BC$$ và cắt cạnh $$BC$$ tại $$N$$.
- **Chứng minh.** Từ phần phân tích và cách dựng bài toán suy ra đpcm.

**b)** Đặt $$BC = a$$, $$CA = b$$, $$AB = c$$ và giả sử $$c \le b \le a$$ thì $$a - b = k \ge 0$$. Gọi các đường cao từ đỉnh $$A$$ và đỉnh $$B$$ tương ứng là $$AH = h_a$$ và $$h_b$$.

Ta có

$$
b(h_b - h_a) = bh_b - bh_a = ah_a - bh_a = h_a(a - b) = h_ak \le bk \quad (\text{do } AH \le AB \le AC).
$$

Do đó $$h_b - h_a \le k = a - b$$ hay là $$b + h_b \le a + h_a$$.

Gọi $$y$$ (hoặc $$z$$) là độ dài cạnh hình vuông nội tiếp tam giác $$ABC$$ mà một cạnh hình vuông nằm trên $$AC$$ (hoặc $$AB$$).

Từ $$(1)$$ có $$x(a + h_a) = ah_a = 2S_{ABC} = bh_b = y(b + h_b)$$.

Do $$b + h_b \le a + h_a$$ nên $$x \le y$$.

Tương tự ta có $$x \le y \le z$$.

- **Kết luận.** Trong các hình vuông nội tiếp tam giác thì hình vuông ứng với đáy nhỏ nhất của tam giác là hình vuông có diện tích lớn nhất.

*(Tài trợ bởi Văn phòng phẩm Hồng Hà)* Bạn *Hà Minh Hiếu*, 8F, THCS Trần Mai Ninh, TP. Thanh Hóa, **Thanh Hóa** đã giải đúng bài này, được nhận phần thưởng.

*ANH COMPA*
