---
layout: ttt_article
title: "Lời giải như thế đã đúng chưa?"
slug: loi-giai-nhu-the-da-dung-chua
section: "Sai ở đâu? Sửa cho đúng"
author: "Thái Nhật Phượng (GV. THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)"
issue: "183"
month: 5
year: 2018
order: 140
pages: "14"
magazine_pages: "14"
lang: vi
permalink: /ttt/183/loi-giai-nhu-the-da-dung-chua/
---

## Kì này: Lời giải như thế đã đúng chưa?

**Bài toán.** Cho $$x, y, z$$ là các số thực dương thỏa mãn $$x + y + z \le \frac{5}{2}$$. Tìm giá trị nhỏ nhất của

$$
A = \sqrt{x^2 + \frac{1}{y^2}} + \sqrt{y^2 + \frac{1}{z^2}} + \sqrt{z^2 + \frac{1}{x^2}}.
$$

**Lời giải.** Dùng phương pháp biến đổi tương đương ta có:

$$
\sqrt{a^2 + b^2} + \sqrt{c^2 + d^2} \ge \sqrt{(a + c)^2 + (b + d)^2} \quad \text{với } a, b, c, d \in \mathbb{R}.
$$

Đẳng thức xảy ra $$\Leftrightarrow ad = bc$$. Áp dụng bất đẳng thức trên hai lần và sử dụng bất đẳng thức AM–GM ta được:

$$
A = \sqrt{x^2 + \frac{1}{y^2}} + \sqrt{y^2 + \frac{1}{z^2}} + \sqrt{z^2 + \frac{1}{x^2}} \ge \sqrt{(x + y + z)^2 + \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2}
$$

$$
\ge \sqrt{2(x + y + z)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)} \ge \sqrt{2 \cdot 9} = 3\sqrt{2}.
$$

Đẳng thức xảy ra $$\Leftrightarrow x = y = z \le \frac{5}{6}$$. Vậy giá trị nhỏ nhất của $$A$$ bằng $$3\sqrt{2}$$.

*Nếu giải như thế thì lúc đầu ta áp dụng bất đẳng thức AM–GM có gọn hơn không?*

*Thái Nhật Phượng (GV. THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)*

## Kết quả (TTT2 số 180+181): Chấp nhận được không?

<figure class="ttt-figure">
  <img src="/public/ttt/183/figures/loi-giai-nhu-the-da-dung-chua-fig1.svg" alt="Hình vẽ đường tròn tâm O bán kính R, đường thẳng d, OH vuông góc d và tiếp tuyến AB, HM">
  <figcaption>Minh họa lời giải đúng cho bài toán tiếp tuyến kẻ từ điểm \(A \in d\) đến đường tròn \((O; R)\).</figcaption>
</figure>

Bạn học sinh khi giải bài toán đã biến đổi đúng cho đến bất đẳng thức $$AB \ge OH - R$$ không đổi, nhưng đã sai khi khẳng định: Đẳng thức xảy ra khi và chỉ khi $$A \equiv H$$. Lúc đó $$HB = OH - R \Leftrightarrow HB + R = OH$$, tức là tiếp điểm $$B$$ của $$AB$$ nằm trên đoạn thẳng $$OH$$, điều này không xảy ra.

*Lời giải đúng như sau.* Vẽ $$OH \perp d$$ tại $$H$$. Ta có điểm $$H$$ cố định và $$OA \ge OH$$. Vẽ $$AB$$ tiếp xúc với đường tròn $$(O)$$ tại $$B$$ thì $$\widehat{ABO} = 90^\circ$$. Áp dụng định lí Pythagoras vào tam giác vuông $$OAB$$ được

$$
AB^2 = OA^2 - OB^2 = OA^2 - R^2 \ge OH^2 - R^2 \quad \text{(không đổi)}.
$$

Đẳng thức xảy ra khi và chỉ khi $$A \equiv H$$. Lúc đó kẻ tiếp tuyến $$HM$$ với đường tròn $$(O)$$ tại $$M$$ thì $$HM^2 = OH^2 - OM^2 = OH^2 - R^2$$ không đổi.

Vậy khi điểm $$A$$ trùng với điểm $$H$$ thì độ dài đoạn thẳng tiếp tuyến $$HM$$ là nhỏ nhất và lúc đó $$HM^2 = OH^2 - R^2$$.

**Nhận xét.**

1. Một số bạn chỉ ra được $$AB^2 \ge OH^2 - R^2$$ đã kết luận ngay mà chưa nói $$OH^2 - R^2$$ không đổi.
2. Hầu hết các bạn giải bằng lời đúng, nhưng không vẽ hình để chứng tỏ sự tồn tại của điểm $$A$$ khi $$A$$ trùng với $$H$$, tức là tồn tại điểm $$H$$ để $$HM^2 = OH^2 - R^2$$. Chính bạn học sinh đã đưa ra lời giải không được chấp nhận đã mắc lỗi này.

**Các bạn sau có lời giải đúng, được thưởng kì này:** *Đặng Phương Nam*, 9E1, THCS Vĩnh Tường, **Vĩnh Phúc**; *Nguyễn Tiến Phong*, *Trần Quang Tài*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Phạm Minh Thư*, 8A, THCS Thị trấn Neo, Yên Dũng, **Bắc Giang**; *Lê Quang Chiến*, 9A, THCS Quang Sơn, TP. Tam Điệp, **Ninh Bình**.

*Anh Kính Lúp*
