---
layout: ttt_article
title: "Congruent Triangles"
issue: "192-193"
section: "Giải toán học Anh"
author: "Trịnh Hoài Dương, Hoàng Anh Quân"
pages: "42–43"
order: 420
---

**TRỊNH HOÀI DƯƠNG** – *GV. THCS Giảng Võ, Ba Đình, Hà Nội*  
**HOÀNG ANH QUÂN** – *Cử nhân tài năng toán, Đại học KHTN Hà Nội*

### 1. Key words

- **Congruent**: *bằng nhau*
- **Included angle**: *góc xen giữa*
- **Included side**: *cạnh xen giữa*
- **Hypotenuse**: *cạnh huyền*
- **Leg**: *cạnh góc vuông*

### 2. Definition

Two triangles are congruent if they have: exactly the same three sides and exactly the same three angles.

### 3. Three cases of congruent triangles

**Case 1.** SSS (Side – Side – Side)

Two triangles with the same three side lengths must be congruent.

*Corollary:* (Hypotenuse – Leg)

If the hypotenuse and a leg of a right triangle are respectively equal to the hypotenuse and a leg of the second right triangle, then the two triangles are congruent.

**Case 2.** SAS (Side – Angle – Side)

If two sides and the included angle of one triangle are congruent to two sides and the included angle of a second triangle, then the two triangles are congruent.

**Case 3.** ASA (Angle – Side – Angle)

If two angles and an included side of one triangle are congruent to two angles and the included side of a second triangle, then the two triangles are congruent.

*Corollary:* Hypotenuse – Adjacent angle

If the hypotenuse and an adjacent angle of a right triangle are respectively equal to the hypotenuse and an adjacent angle of the second right triangle, then the two triangles are congruent.

*Remark.* There is no AAA case (angle – angle – angle). Because the triangles can have the same angles but be different sizes.

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/congruent-triangles-fig1.svg" alt="Hai tam giác đồng dạng ABC và EFD có các góc tương ứng bằng nhau nhưng kích thước khác nhau">
  <figcaption>Hình vẽ minh họa cho nhận xét không có trường hợp AAA.</figcaption>
</figure>

### 4. Example

Given an isosceles right triangle $$ABC$$ (with $$\angle BAC = 90^\circ$$). Let $$D$$ be an arbitrary point on segment $$BC$$. Denote by $$H$$ and $$K$$ be the feet of the altitudes from $$B$$ and $$C$$ to $$AD$$. Prove that $$\triangle ABH = \triangle CAK$$.

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/congruent-triangles-fig2.svg" alt="Tam giác vuông cân ABC tại A, D trên BC, H và K là chân đường vuông góc từ B và C xuống AD">
  <figcaption>Hình vẽ minh họa cho ví dụ mục 4.</figcaption>
</figure>

**Solution.** We have:

$$\angle ABH = 90^\circ - \angle BAH = \angle CAH$$ (since $$\angle AHB$$ and $$\angle CAB$$ are right angles).

$$AB = AC$$ (since $$\triangle ABC$$ is an isosceles triangle with $$\angle BAC = 90^\circ$$).

They imply $$\triangle ABH = \triangle CAK$$ (Hypotenuse – Adjacent angle).

### 5. Homework

**Problem 1.** Given an isosceles triangle $$ABC$$ (with $$AB = AC$$). Denote by $$D, E$$ be the midpoints of $$AC, AB$$, respectively.

a) Prove that $$BD = CE$$.

b) Point $$I$$ is the intersection of $$BD$$ and $$CE$$. Prove that ray $$AI$$ is the angle bisector of $$\widehat{BAC}$$.

c) Let $$M, N$$ be the points such that $$D$$ is the midpoint of $$BM$$, $$E$$ is the midpoint of $$CN$$. Prove that $$A$$ is the midpoint of $$MN$$.

*Các bạn hãy viết lời giải bài toán trên bằng tiếng Anh và gửi về tòa soạn nhé!*

## Kết quả TRIANGLES (TTT2 số 190)

**Problem 1.** Answer: C

Explanation. Triangle $$ABC$$ has neither any pair of equal sides nor three sides of the same length and it does not have a Pythagorean triple.

Thus, it is a scalene triangle.

**Problem 2.** By setting $$\dfrac{\angle A}{2} = \dfrac{\angle B}{3} = r$$, we have: $$\angle A = 2r$$; $$\angle B = 3r$$.

Hence, $$\angle C = 180^\circ - (\angle A + \angle B) = 180^\circ - 5r$$.

Since,

$$
\begin{aligned}
\angle C - \angle B = 60^\circ &\Leftrightarrow 180^\circ - 5r - 3r = 60^\circ \\
&\Leftrightarrow 180^\circ - 8r = 60^\circ \Leftrightarrow 8r = 180^\circ - 60^\circ = 120^\circ \\
&\Leftrightarrow r = 15^\circ.
\end{aligned}
$$

Thus, $$\angle A = 2r = 30^\circ$$.

**Problem 3.**

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/congruent-triangles-fig3.svg" alt="Tam giác ABC với tia phân giác AD cắt BC tại D">
  <figcaption>Hình vẽ minh họa cho Problem 3 (Kết quả TRIANGLES).</figcaption>
</figure>

In triangle $$ADC$$, we have:

$$
\angle ADC = 180^\circ - \angle ACD - \angle CAD. \quad (1)
$$

In triangle $$ABD$$, we have

$$
\angle ADB = 180^\circ - \angle ABD - \angle BAD. \quad (2)
$$

Since (1) and (2), we have

$$
\angle ADC - \angle ADB = (\angle ABD - \angle ACD) + (\angle BAD - \angle CAD).
$$

As $$AD$$ is the bisector of $$\angle BAC$$, thus $$\angle BAD = \angle CAD \Rightarrow \angle BAD - \angle CAD = 0$$.

It implies that

$$
\angle ADC - \angle ADB = (\angle ABD - \angle ACD) = 30^\circ.
$$

In addition, $$\angle ADC + \angle ADB = 180^\circ$$ (supplemental angles).

As a result,

$$
\begin{cases}
\angle ADC = \dfrac{180^\circ + 30^\circ}{2} = 105^\circ \\
\angle ADB = \dfrac{180^\circ - 30^\circ}{2} = 75^\circ.
\end{cases}
$$

**Nhận xét.** Các bạn sau đã đưa ra đáp án và lời giải đúng cho cả 3 bài được thưởng kì này: *Nguyễn Phạm Thanh Nga*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Vũ Trần Ngọc Hữu*, 8/1, THCS Lý Tự Trọng, Tiên Kỳ, Tiên Phước, **Quảng Nam**; *Nguyễn Đăng Dương*, 7A4, THCS Lương Thế Vinh, TP. Thái Bình, **Thái Bình**; *Nguyễn Thế Sơn*, 8A1, THCS Vĩnh Yên, TP. Vĩnh Yên, **Vĩnh Phúc**; *Vũ Huy Hiệu*, 8C, THCS Lê Văn Thịnh, Gia Bình, **Bắc Ninh**.

Các bạn sau được khen: *Phạm Vũ Hoàng*, 8A, THCS Lý Tự Trọng, Thị trấn Hương Canh, Bình Xuyên, **Vĩnh Phúc**; *Lê Thị Thanh Hằng*, 9A3, THCS Trưng Vương, Mê Linh, **Hà Nội**; *Phạm Hà My*, *Vũ Ngọc Hiếu*, *Phạm Thu Trang*, 7A4, THCS Lương Thế Vinh, TP. Thái Bình, **Thái Bình**; *Nguyễn Thị Hoài An*, 7B; *Nguyễn Thị Nguyệt Minh*, 7A; *Nguyễn Hoàng Thắng*, 9D, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Nguyễn Phương Linh*, 7A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Diệu Hằng*, 9/2, THCS Lê Văn Thiêm, TP. Hà Tĩnh, **Hà Tĩnh**; *Dương Thị Khánh Linh*, 9A4, THCS Phong Châu, Phù Ninh, **Phú Thọ**.

**ĐỖ ĐỨC THÀNH**
