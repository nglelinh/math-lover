---
layout: ttt_article
title: "Lời giải đã đúng chưa?"
slug: loi-giai-da-dung-chua
section: "Sai ở đâu? Sửa cho đúng"
author: "Chu Tuấn (GV. THCS Nguyễn Thượng Hiền, Ứng Hòa, Hà Nội)"
issue: "197-198"
month: 9
year: 2019
order: 520
pages: "52"
magazine_pages: "52"
lang: vi
permalink: /ttt/197-198/loi-giai-da-dung-chua/
---

## Kì này: Lời giải đã đúng chưa?

Trong giờ học, thầy giáo cho bài toán sau:

**Bài toán.** Chứng minh rằng số $$A = 2^{3^{4n+1}} + 3$$ là hợp số với mọi số nguyên dương $$n$$.

*Một bạn lên bảng giải như sau:*

Ta sẽ chứng minh $$A \vdots 11$$ với mọi số nguyên dương $$n$$.

Ta có:

$$
3^{4n+1} = 3 \cdot 3^{4n} = 3 \cdot (3^4)^n = 3 \cdot 81^n = 3 \cdot (80 + 1)^n \equiv 3 \cdot 1^n \equiv 3 \pmod{5}.
$$

Suy ra $$3^{4n+1} = 5k + 3$$ ($$k \in \mathbb{N}^*$$).

Do đó $$A = 2^{5k+3} + 3 = 2^3 \cdot 2^{5k} + 3 = 8 \cdot 32^k + 3$$.

Ta lại có:

$$
8 \cdot (32)^k = 8 \cdot (33 - 1)^k \equiv 8(-1)^k \equiv 8 \pmod{11}.
$$

Suy ra $$A \equiv 11 \equiv 0 \pmod{11} \Rightarrow A \vdots 11$$.

Vậy $$A$$ là hợp số với mọi số nguyên dương $$n$$.

*Bạn có phát hiện ra lời giải trên có chỗ nào chưa chặt chẽ không?*

*Chu Tuấn (GV. THCS Nguyễn Thượng Hiền, Ứng Hòa, Hà Nội)*

## Kết quả (TTT2 số 195): Có gì không ổn?

Lời giải sai lầm ở phép biến đổi

$$
\sqrt{4 - x^2} = P - x \Leftrightarrow 4 - x^2 = P^2 - 2Px + x^2
$$

đã thiếu điều kiện $$P \ge x$$. Do đó giá trị $$\min P = -2\sqrt{2}$$ khi $$x = -\sqrt{2}$$ không thỏa mãn điều kiện này.

**Lời giải đúng.** Do $$x \ge -2 \Rightarrow P \ge -2$$. Do đó $$\min P = -2$$ khi $$x = -2$$.

**Nhận xét.** Bài toán này thuộc chương trình toán lớp 9. Đây là sai lầm học sinh rất hay mắc phải, đó là kết luận biểu thức đạt giá trị lớn nhất hoặc giá trị nhỏ nhất khi không tồn tại giá trị của biến để dấu đẳng thức xảy ra trong bất đẳng thức.

**Các bạn sau có lời giải đúng được thưởng kì này:** *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**; *Trần Anh Vũ*, 8A, THCS Hợp Tiến, Nam Sách, **Hải Dương**; *Phạm Vũ Hoàng*, 8A, THCS Lý Tự Trọng, Hương Canh, Bình Xuyên, **Vĩnh Phúc**.

*Vi Mạnh Tường*

## Được thưởng kì này — Thi giải toán qua thư

*Nguyễn Sĩ Bách*, 6D, *Nguyễn Công An*, 7C, THCS Lý Nhật Quang, Đô Lương; *Phạm Ngọc Trinh*, 8B, THCS Hồ Xuân Hương, Quỳnh Lưu, **Nghệ An**; *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**; *Nguyễn Lương Ngọc Ánh*, 6C, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Lê Đức Chính*, 8B, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**; *Lê Tuấn Nghĩa*, 6C, THCS Đoàn Thị Điểm, Yên Mỹ, **Hưng Yên**; *Đỗ Minh Khánh*, *Đan Anh Thái*, 6 Liverpool, THPT chuyên Hà Nội Amsterdam, **Hà Nội**; *Hán Vũ Long*, 8C, THCS Văn Lang, TP. Việt Trì; *Trương Đức Tài*, 8A3, THCS Giấy Phong Châu, Phù Ninh, **Phú Thọ**; *Nguyễn Duy Khánh*, 7G, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Nguyễn Tuấn Dương*, 8C5, THCS Chu Văn An, Ngô Quyền, **Hải Phòng**.
