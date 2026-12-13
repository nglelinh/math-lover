---
layout: ttt_article
title: "Tính số đo khoảng cách giữa hai điểm"
issue: "176-177"
section: "Toán quanh ta"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh)"
pages: "30-31"
order: 30
---

*Trong thực tế cuộc sống nhiều khi để tìm số đo khoảng cách giữa hai điểm, chúng ta không thể đo đạc trực tiếp được mà cần sử dụng các kiến thức hình học. Đó là định lí Pythagore, định lí Thales, tam giác đồng dạng, tỉ số lượng giác của góc nhọn, ... Sau đây là một số bài toán minh họa.*

### Bài toán 1

Ông Hà cần đóng hai chiếc cọc xuống đất và vuông góc với mặt đất sao cho phần cọc nhô lên khỏi mặt đất dài $$1\text{ m}$$ và $$2,5\text{ m}$$ (xem hình vẽ). Hỏi ông Hà phải đóng hai chiếc cọc này cách nhau bao nhiêu mét để khoảng cách giữa hai đỉnh của hai chiếc cọc là $$3,9\text{ m}$$.

<figure class="ttt-figure">
<img src="/public/ttt/176-177/figures/30-tinh-so-do-khoang-cach-giua-hai-diem-fig1.svg" alt="Hình vẽ hai chiếc cọc AD và BC vuông góc với mặt đất CD, kẻ AH vuông góc với BC tại H">
<figcaption>Minh họa Bài toán 1: hai cọc \(AD = 1\text{ m}\), \(BC = 2,5\text{ m}\), \(AB = 3,9\text{ m}\).</figcaption>
</figure>

**Hướng dẫn.** Gọi các điểm như hình vẽ, kẻ $$AH \perp BC$$ tại $$H$$. Tứ giác $$AHCD$$ là hình chữ nhật nên $$AH = CD$$, $$HC = AD = 1\text{ m}$$. Suy ra $$BH = BC - HC = 1,5\text{ m}$$.

Vì tam giác $$HAB$$ vuông tại $$H$$ nên $$AH^2 + BH^2 = AB^2$$ (định lí Pythagore).

Suy ra $$AH^2 = AB^2 - BH^2 = 3,9^2 - 1,5^2 = 3,6^2$$. Do đó $$AH = 3,6\text{ m}$$.

Vậy ông Hà phải đóng hai chiếc cọc cách nhau $$3,6\text{ m}$$.

### Bài toán 2

Hai chiếc cọc được đóng vuông góc với mặt đất sao cho phần cọc nhô lên khỏi mặt đất cao $$6\text{ m}$$ và $$3\text{ m}$$ (xem hình vẽ). Người ta buộc hai sợi dây từ đỉnh cọc này đến gốc của cọc kia. Gọi $$M$$ là giao điểm của hai sợi dây. Hỏi khoảng cách giữa hai cây cột là bao nhiêu để khoảng cách từ $$M$$ đến mặt đất là $$2\text{ m}$$.

<figure class="ttt-figure">
<img src="/public/ttt/176-177/figures/30-tinh-so-do-khoang-cach-giua-hai-diem-fig2.svg" alt="Hình vẽ hai cọc AB = 6 m và CD = 3 m, dây AD và BC cắt nhau tại M, đường cao MN xuống mặt đất AC">
<figcaption>Minh họa Bài toán 2: giao điểm \(M\) của hai sợi dây chéo giữa hai cọc.</figcaption>
</figure>

**Hướng dẫn.** Ta có $$AB \perp AC$$, $$CD \perp AC$$, $$MN \perp AC$$. Do đó $$AB \parallel CD \parallel MN$$.

Vì $$\triangle ABC$$ có $$MN \parallel AB$$ nên $$\frac{MN}{AB} = \frac{CN}{AC}$$.

Vì $$\triangle ACD$$ có $$MN \parallel CD$$ nên $$\frac{MN}{CD} = \frac{AN}{AC}$$.

Do đó:

$$\frac{MN}{AB} + \frac{MN}{CD} = 1 \Rightarrow \frac{MN}{6} + \frac{MN}{3} = 1.$$

Suy ra $$MN = 2\text{ m}$$, không phụ thuộc vào khoảng cách của hai chiếc cọc.

### Bài toán 3

Hai người quan sát ở vị trí $$A$$ và $$B$$ cách nhau $$300\text{ m}$$, máy bay trực thăng dự định hạ cánh thẳng đứng ở vị trí giữa hai người quan sát (xem hình vẽ). Tại vị trí đó hai người nhìn thấy máy bay với góc nhìn lần lượt là $$40^\circ$$ và $$30^\circ$$ so với phương nằm ngang. Hỏi hiện tại máy bay đang ở độ cao bao nhiêu so với mặt đất?

<figure class="ttt-figure">
<img src="/public/ttt/176-177/figures/30-tinh-so-do-khoang-cach-giua-hai-diem-fig3.svg" alt="Hình vẽ tam giác ABC với AB = 300 m, góc A bằng 40 độ, góc B bằng 30 độ và đường cao CH">
<figcaption>Minh họa Bài toán 3: hai vị trí quan sát \(A\), \(B\) và vị trí trực thăng \(C\).</figcaption>
</figure>

**Hướng dẫn.** Vẽ $$CH \perp AB$$ tại $$H$$. Vì tam giác $$HAC$$ và tam giác $$HBC$$ vuông tại $$H$$ nên:

$$AH = CH \cdot \cot A = CH \cdot \cot 40^\circ; \qquad BH = CH \cdot \cot B = CH \cdot \cot 30^\circ.$$

Ta có:

$$AH + BH = AB \Rightarrow CH \cdot \cot 40^\circ + CH \cdot \cot 30^\circ = 300 \Rightarrow CH(\cot 40^\circ + \cot 30^\circ) = 300 \Rightarrow CH = \frac{300}{\cot 40^\circ + \cot 30^\circ} \approx 102,6\text{ (m)}.$$

### Bài toán 4

Hai vệ tinh đang bay ở vị trí $$A$$ và $$B$$ cách mặt đất $$230\text{ km}$$, khoảng cách giữa chúng là $$2200\text{ km}$$. Hỏi hai vệ tinh đó có nhìn thấy nhau hay không?

<figure class="ttt-figure">
<img src="/public/ttt/176-177/figures/30-tinh-so-do-khoang-cach-giua-hai-diem-fig4.svg" alt="Hình vẽ Trái Đất tâm O và hai vệ tinh A, B cùng đường cao OH vuông góc với AB">
<figcaption>Minh họa Bài toán 4: hai vệ tinh \(A\), \(B\) bay quanh Trái Đất tâm \(O\).</figcaption>
</figure>

**Hướng dẫn.** Vẽ $$OH \perp AB$$ tại $$H$$. Ta có $$OB = OA = 230 + 6400 = 6630\text{ (km)}$$. Vì tam giác $$OAB$$ cân tại $$O$$ có đường cao $$OH$$ nên $$OH$$ là đường trung tuyến của tam giác. Do đó $$AH = \frac{AB}{2} = 1100\text{ (km)}$$.

Áp dụng định lí Pythagore vào tam giác vuông $$OHA$$, ta có $$OH^2 + AH^2 = OA^2$$.

Suy ra $$OH^2 = OA^2 - AH^2 = 6630^2 - 1100^2 = 42746900$$.

Do đó $$OH \approx 6538\text{ km} > 6400\text{ km}$$ (vì bán kính Trái Đất là $$6400\text{ km}$$). Vậy hai vệ tinh đó nhìn thấy nhau.

### Bài toán 5

Một vệ tinh địa tĩnh chuyển động theo một quỹ đạo tròn cách bề mặt Trái Đất một khoảng là $$36000\text{ km}$$. Tâm quỹ đạo của vệ tinh trùng với tâm $$O$$ của Trái Đất. Vệ tinh phát tín hiệu vô tuyến điện theo một đường thẳng đến một vị trí trên mặt đất. Hỏi vị trí xa nhất trên mặt đất có thể nhận được tín hiệu từ vệ tinh, cách vệ tinh một khoảng bằng bao nhiêu km (ghi kết quả gần đúng chính xác đến hàng đơn vị). Biết rằng Trái Đất được xem như một quả cầu có bán kính khoảng $$6400\text{ km}$$.

<figure class="ttt-figure">
<img src="/public/ttt/176-177/figures/30-tinh-so-do-khoang-cach-giua-hai-diem-fig5.svg" alt="Hình vẽ đường tròn tâm O biểu diễn Trái Đất, vệ tinh A ở ngoài đường tròn, cát tuyến AHB qua O và cát tuyến AMN">
<figcaption>Minh họa Bài toán 5: tín hiệu từ vệ tinh \(A\) tới bề mặt Trái Đất \((O)\).</figcaption>
</figure>

**Hướng dẫn.** Gọi $$A$$ là vị trí vệ tinh và $$M$$ là vị trí trên mặt đất nhận được tín hiệu từ vệ tinh. Ta có $$AH = 36000\text{ km}$$, $$OH = 6400\text{ km}$$.

Gọi $$B$$ là giao điểm thứ hai khác $$H$$ của tia $$AO$$ với đường tròn $$(O)$$, $$N$$ là giao điểm thứ hai của tia $$AM$$ với đường tròn $$(O)$$ ($$M$$ thuộc đoạn thẳng $$AN$$).

Xét $$\triangle ANH$$ và $$\triangle ABM$$ có:

- Chung $$\widehat{A}$$;
- $$\widehat{ANH} = \widehat{ABM}$$ (hai góc nội tiếp cùng chắn cung $$MH$$).

Suy ra $$\triangle ANH \sim \triangle ABM$$ (g.g). Do đó $$\frac{AN}{AB} = \frac{AH}{AM} \Rightarrow AM \cdot AN = AH \cdot AB$$.

Vì $$AB = AH + HB = 36000 + 6400 \cdot 2 = 48800\text{ (km)}$$ nên $$AM \cdot AN = 36000 \cdot 48800$$.

Vì $$AM \le AN$$ nên $$AM^2 \le AM \cdot AN = 36000 \cdot 48800 \Rightarrow AM \le \sqrt{36000 \cdot 48800} \approx 41914\text{ (km)}$$.

Đẳng thức xảy ra khi $$M \equiv N$$ hay $$AM$$ là tiếp tuyến của đường tròn $$(O)$$.

Vậy vị trí xa nhất trên Trái Đất có thể nhận được tín hiệu từ vệ tinh là vị trí cách vệ tinh $$41914\text{ km}$$.
