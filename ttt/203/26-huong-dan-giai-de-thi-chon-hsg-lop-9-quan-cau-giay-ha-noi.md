---
layout: ttt_article
title: "Hướng dẫn giải đề thi chọn HSG lớp 9 quận Cầu Giấy, TP. Hà Nội (TTT2 số 202)"
issue: "203"
order: 260
pages: "26–27"
section: "Hướng dẫn giải đề thi"
author: "Tòa soạn"
---

**Năm học 2019–2020 — Môn thi: Toán**  
*(Đề đăng trên TTT2 số 202)*

**Bài 1.**

1. a) ĐKXĐ: $$x \ge 0$$; $$x \ne 1$$; $$x \ne \dfrac{1}{4}$$.

Ta có

$$P = \left(\frac{\sqrt{x}(2\sqrt{x} - 1)(\sqrt{x} + 1)}{(\sqrt{x} - 1)(x + \sqrt{x} + 1)} - \frac{\sqrt{x}(\sqrt{x} + 1)}{(\sqrt{x} + 1)(\sqrt{x} - 1)}\right) \cdot \frac{(\sqrt{x} + 1)(\sqrt{x} - 1)}{(2\sqrt{x} - 1)(\sqrt{x} + 1)} + \frac{\sqrt{x}}{2\sqrt{x} - 1}$$

$$= \left(\frac{\sqrt{x}(2\sqrt{x} - 1)(\sqrt{x} + 1)}{(\sqrt{x} - 1)(x + \sqrt{x} + 1)} - \frac{\sqrt{x}}{\sqrt{x} - 1}\right) \cdot \frac{\sqrt{x} - 1}{2\sqrt{x} - 1} + \frac{\sqrt{x}}{2\sqrt{x} - 1}$$

$$= \frac{\sqrt{x}(\sqrt{x} + 1)}{x + \sqrt{x} + 1} - \frac{\sqrt{x}}{2\sqrt{x} - 1} + \frac{\sqrt{x}}{2\sqrt{x} - 1} = \frac{x + \sqrt{x}}{x + \sqrt{x} + 1}.$$

b) $$P \ge 0 \;\forall x \ge 0$$. Vậy $$P_{\min} = 0$$ khi $$x = 0$$.

2. a) Từ $$x^2 + y^2 + z^2 = (x - y)^2 + (y - z)^2 + (z - x)^2$$.

Ta có $$x^2 + y^2 + z^2 = 2xy + 2yz + 2zx$$ hay

$$(x + y + z)^2 = 4(xy + yz + zx) = 4 \cdot 9 = 36.$$

Từ đó suy ra $$x + y + z = 6$$ (vì $$x, y, z$$ dương).

b) $$x^2 + y^2 + z^2 = (x - y)^2 + (y - z)^2 + (z - x)^2 \Leftrightarrow (z - x - y)^2 = 4xy$$.

Không mất tính tổng quát, giả sử $$z \ge x \ge y$$.

Khi đó ta có $$(z - x - y)^2 = 4xy \ge 4y^2$$

$$\Leftrightarrow \left[\begin{aligned} z - x - y &\ge 2y \quad (1) \\ z - x - y &\le -2y \quad (2). \end{aligned}\right.$$

Từ (1) suy ra $$z - x - y > 0 \Leftrightarrow z > x + y$$.

Từ (2) suy ra $$z - x + y \le 0 \Leftrightarrow z \le x - y < x$$ (vô lí). Vậy $$z > x + y$$.

**Bài 2.**

1. Điều kiện: $$x \ge \dfrac{3}{4}$$.

Đặt $$a = \sqrt{3x + 4}$$; $$b = \sqrt{3x + 7}$$; $$c = \sqrt{4x - 3}$$.

Phương trình trở thành

$$ab + 5c = 5a + bc \Leftrightarrow (a - c)(b - 5) = 0 \Leftrightarrow \left[\begin{aligned} a &= c \\ b &= 5. \end{aligned}\right.$$

- $$a = c \Leftrightarrow \sqrt{3x + 4} = \sqrt{4x - 3} \Leftrightarrow x = 7$$ (TM).
- $$b = 5 \Leftrightarrow \sqrt{3x + 7} = 5 \Leftrightarrow x = 6$$ (TM).

Vậy tập nghiệm của phương trình là $$S = \{6; 7\}$$.

2. Phương trình tương đương với $$(x + 3y + 1)(x + y + 3) = 15$$.

Vì $$x \ge 0$$; $$y \ge 0$$ nên ta có 4 trường hợp:

- TH1: $$\begin{cases} x + 3y + 1 = 5 \\ x + y + 3 = 3 \end{cases} \Leftrightarrow \begin{cases} x = -2 \\ y = 2 \end{cases}$$ (loại).
- TH2: $$\begin{cases} x + 3y + 1 = 3 \\ x + y + 3 = 5 \end{cases} \Leftrightarrow \begin{cases} x = 2 \\ y = 0 \end{cases}$$ (TM).
- TH3: $$\begin{cases} x + 3y + 1 = 15 \\ x + y + 3 = 1 \end{cases} \Leftrightarrow \begin{cases} x = -10 \\ y = 8 \end{cases}$$ (loại).
- TH4: $$\begin{cases} x + 3y + 1 = 1 \\ x + y + 3 = 15 \end{cases} \Leftrightarrow \begin{cases} x = 18 \\ y = -6 \end{cases}$$ (loại).

Vậy $$(x; y) = (2; 0)$$.

**Bài 3.**

1. Từ giả thiết $$a^2 + b^2 + c^2 = 1$$ suy ra $$0 \le a; b; c \le 1$$, do đó $$b^{2011} \le b$$; $$c^{1954} \le c$$.

Suy ra $$T \le a + b + c - ab - bc - ac$$.

Lại có $$(1 - a)(1 - b)(1 - c) \ge 0$$

$$\Leftrightarrow 1 - abc - a - b - c + ab + bc + ac \ge 0$$

$$\Leftrightarrow a + b + c - ab - bc - ac \le 1 - abc \le 1.$$

Do đó $$T \le 1$$. Đẳng thức xảy ra khi $$\begin{cases} a = 1 \\ b = c = 0. \end{cases}$$

Vậy $$T_{\max} = 1$$ khi $$\begin{cases} a = 1 \\ b = c = 0. \end{cases}$$

2. Vì $$4x^3 + 14x^2 + 9x - 6$$ là số chính phương, nên ta có

$$4x^3 + 14x^2 + 9x - 6 = (x + 2)(4x^2 + 6x - 3) = k^2 \quad \text{với } k \in \mathbb{N}.$$

Đặt $$(x + 2, 4x^2 + 6x - 3) = d$$ ($$d \in \mathbb{N}^*$$).

Ta có

$$\begin{cases} (x + 2) \;\vdots\; d \\ (4x^2 + 6x - 3) \;\vdots\; d \end{cases} \Rightarrow \begin{cases} (x + 2)(4x - 2) \;\vdots\; d \\ (4x^2 + 6x - 3) \;\vdots\; d \end{cases} \Rightarrow \begin{cases} (4x^2 + 6x - 4) \;\vdots\; d \\ (4x^2 + 6x - 3) \;\vdots\; d \end{cases} \Rightarrow 1 \;\vdots\; d \Rightarrow d = 1.$$

Vậy $$(x + 2, 4x^2 + 6x - 3) = 1$$.

Mà $$(x + 2)(4x^2 + 6x - 3) = k^2$$ nên ta có $$x + 2$$ và $$4x^2 + 6x - 3$$ là số chính phương

$$\Rightarrow \begin{cases} x + 2 = a^2 \\ 4x^2 + 6x - 3 = b^2 \end{cases} \quad (a, b \in \mathbb{N}^*).$$

Vì $$x > 0$$ nên ta có

$$4x^2 < b^2 < 4x^2 + 12x + 9 \Leftrightarrow (2x)^2 < b^2 < (2x + 3)^2.$$

Vì $$b$$ lẻ nên $$b^2 = (2x + 1)^2 \Leftrightarrow 4x^2 + 6x - 3 = 4x^2 + 4x + 1 \Leftrightarrow x = 2$$.

Với $$x = 2$$ ta có $$4x^3 + 14x^2 + 9x - 6 = 100 = 10^2$$ là số chính phương. Vậy $$x = 2$$.

**Bài 4.**

<figure class="ttt-figure"><img src="/public/ttt/203/figures/huong-dan-giai-de-thi-chon-hsg-lop-9-quan-cau-giay-ha-noi-fig1.svg" alt="Hình vẽ Bài 4: tam giác đều ABC với tâm D, các điểm M, N, K, E, H, I"><figcaption>Hình minh họa Bài 4.</figcaption></figure>

a) Ta có $$\dfrac{AM}{AB} = \dfrac{1}{5} \Leftrightarrow \dfrac{AM}{MB} = \dfrac{1}{4}$$, mà $$\dfrac{AM}{MB} + \dfrac{AN}{NC} = 1$$ do đó

$$\frac{AN}{NC} = \frac{3}{4} \Leftrightarrow \frac{AN}{AC} = \frac{3}{7} \Leftrightarrow AN = \frac{3}{7}a.$$

Vẽ $$MH \perp AN$$. Xét tam giác $$AMH$$ có

$$MH = AM \cdot \sin A = AM \cdot \sin 60^\circ = \frac{AM\sqrt{3}}{2} = \frac{a\sqrt{3}}{10}.$$

Vậy

$$S_{AMN} = \frac{1}{2} MH \cdot AN = \frac{1}{2} \cdot \frac{a\sqrt{3}}{10} \cdot \frac{3}{7}a = \frac{3\sqrt{3}a^2}{140}\text{ (đvdt)}.$$

b) Vì $$\dfrac{AM}{MB} + \dfrac{AN}{NC} = 1$$ nên

$$\begin{cases} \dfrac{AM}{MB} < 1 \\ \dfrac{AN}{NC} < 1 \end{cases} \Rightarrow \begin{cases} AM < MB \\ AN < NC \end{cases} \Leftrightarrow \begin{cases} x < a - x \\ y < a - y \end{cases} \Leftrightarrow \begin{cases} x < \dfrac{a}{2} \\ y < \dfrac{a}{2} \end{cases} \Leftrightarrow x + y < a.$$

Xét tam giác $$AMH$$ có

$$AH = AM \cdot \cos A = AM \cdot \cos 60^\circ = \frac{AM}{2}.$$

Áp dụng định lí Pythagoras vào tam giác $$MHN$$ vuông tại $$H$$ ta có

$$MN^2 = MH^2 + HN^2 = AM^2 - AH^2 + (AN - AH)^2 = AM^2 + AN^2 - 2AN \cdot AH = AM^2 + AN^2 - AM \cdot AN = x^2 + y^2 - xy = (x + y)^2 - 3xy.$$

Theo đề bài ta có

$$\frac{AM}{MB} + \frac{AN}{NC} = 1 \Leftrightarrow \frac{AB}{MB} + \frac{AC}{NC} = 3 \Leftrightarrow \frac{a}{a - x} + \frac{a}{a - y} = 3 \Leftrightarrow a^2 - 2a(x + y) = -3xy. \quad (*)$$

Do đó

$$MN^2 = (x + y)^2 - 2a(x + y) + a^2 = (a - x - y)^2.$$

Suy ra $$MN = a - x - y$$ vì $$x + y < a$$.

c) Gọi $$E$$ là trung điểm $$AC$$. Ta có

$$DK = DE = \frac{a\sqrt{3}}{6}; \quad MK = \frac{a}{2} - x; \quad NE = \frac{a}{2} - y.$$

Do đó $$MK + NE = MN$$.

Từ $$(*)$$ ta có $$ax + ay - 3xy = a(a - x - y)$$.

$$S_{DMN} = 2S_{AKD} - S_{MKD} - S_{NDE} - S_{AMN} = DK \cdot AK - \frac{KD \cdot MK}{2} - \frac{DE \cdot EN}{2} - \frac{MH \cdot AN}{2}$$

$$= DK \cdot AK - \frac{KD \cdot MN}{2} - \frac{(AM \cdot \sin A) \cdot AN}{2} = \frac{a^2\sqrt{3}}{12} - \frac{a\sqrt{3}}{12}(a - x - y) - \frac{\sqrt{3}xy}{4}$$

$$= \frac{\sqrt{3}}{12}\left(a^2 - a(a - x - y) - 3xy\right) = \frac{\sqrt{3}}{12}(ax + ay - 3xy) = \frac{a\sqrt{3}}{12}(a - x - y) = \frac{DK \cdot MN}{2}.$$

Mặt khác $$S_{DMN} = \dfrac{DI \cdot MN}{2}$$.

Vậy $$DI = DK$$.

*(Xem tiếp trang 14)*

*(Tiếp theo trang 27)*

## Hướng dẫn giải đề thi...

**Bài 5.** Trước hết ta chứng minh mọi cách chọn $$2000$$ ô trên bảng đã cho luôn tồn tại một bảng con $$2 \times 2$$ chứa đúng $$1$$ trong $$2000$$ ô này.

Thật vậy, vì số hàng lớn hơn số ô nên tồn tại hai hàng liền nhau $$H1, H2$$ mà $$H1$$ không chứa ô nào và $$H2$$ có chứa ít nhất một ô đã chọn. Vì số cột cũng lớn hơn số ô được chọn nên tồn tại hai ô $$A, B$$ cạnh nhau trên $$H2$$ mà có đúng một ô đã chọn. Gọi $$C, D$$ là $$2$$ ô nằm trên $$H1$$ và cùng cột với $$A, B$$. Bảng con gồm $$4$$ ô $$A, B, C, D$$ chỉ có đúng một ô được chọn.

Giả sử ta có thể thu được bảng gồm đúng $$2000$$ ô màu đỏ sau hữu hạn lần đổi màu. Khi đó theo chứng minh trên, tồn tại một bảng con $$2 \times 2$$ chứa đúng một ô màu đỏ, $$3$$ ô màu xanh.

Vì ở trạng thái ban đầu tất cả các bảng con $$2 \times 2$$ đều gồm $$4$$ ô màu xanh nên mỗi lần đổi màu hàng hoặc cột số ô màu đỏ và số ô màu xanh trong bảng vuông $$2 \times 2$$ luôn luôn là số chẵn. Do đó không thể thu được một bảng vuông con $$2 \times 2$$ có $$1$$ ô màu đỏ và $$3$$ ô màu xanh (vô lí).

Vậy không thể thu được một bảng chứa đúng $$2000$$ ô màu đỏ sau hữu hạn lần đổi màu.
