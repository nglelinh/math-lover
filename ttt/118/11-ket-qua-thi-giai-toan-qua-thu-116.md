---
layout: ttt_article
title: Kết quả Thi giải toán qua thư kì 116
issue: 118
section: Kết quả Thi giải toán qua thư
pages: 12–14
author: Ban Biên tập
permalink: /ttt/118/11-ket-qua-thi-giai-toan-qua-thu-116/
---

### Bài 1(116) — Hồ Quang Vinh
**Đề bài.** Biết rằng $$2^{29}$$ là một số có 9 chữ số phân biệt. Không dùng máy tính, hãy cho biết chữ số nào không có mặt trong $$2^{29}$$?

**Lời giải.** Ta thấy $$2^3 \equiv -1 \pmod 9$$, suy ra $$2^{29} \equiv (2^3)^9 \cdot 2^2 \equiv (-1)^9 \cdot 4 \equiv -4 \equiv 5 \pmod 9$$.
Gọi $$S$$ là tổng các chữ số của $$2^{29}$$, khi đó $$S \equiv 5 \pmod 9$$. Vì $$2^{29}$$ có 9 chữ số phân biệt nên:
$$0 + 1 + \dots + 8 \le S \le 1 + 2 + \dots + 9 \iff 36 \le S \le 45.$$
Suy ra $$S = 41$$. Chú ý $$0 + 1 + \dots + 9 = 45$$ nên chữ số không có mặt là $$45 - 41 = 4$$.

**Một số bạn giải gọn:** Nguyễn Ngọc Linh (9B, THCS Nguyễn Thượng Hiền, Ứng Hòa, Hà Nội); Nguyễn Thanh Tâm (7B), Bùi Duy Cường (9E, THCS Vĩnh Tường, Vĩnh Phúc); Nguyễn Thị Tố Diệp (7A), Nguyễn Hữu Nghĩa, Nguyễn Quang Minh (9A, THCS Yên Phong, Bắc Ninh); Nguyễn Lan Anh, Trần Thị Thu Huyền, Đào Tuấn Minh (6A3), Tạ Phương Thủy (7A3), Tạ Mai Phương (8A3, THCS Lâm Thao, Phú Thọ); Nguyễn Dương Hoàng Anh (6C, THCS Văn Lang, TP. Việt Trì, Phú Thọ); Nguyễn Thanh Lâm (7C, THCS Cao Xuân Huy, Diễn Châu, Nghệ An).

---

### Bài 3(116) — Nguyễn Anh Dũng
**Đề bài.** Giải phương trình $$\left(1 + \frac{1}{x}\right)^3 (1 + x^3) = 16$$.

**Lời giải.** Điều kiện $$x \ne 0$$. Phương trình tương đương:
$$\left(x + \frac{1}{x}\right)^3 + 3\left(x + \frac{1}{x}\right)^2 - 20 = 0.$$
Đặt $$t = x + \frac{1}{x}$$, ta được $$t^3 + 3t^2 - 20 = 0 \Leftrightarrow (t - 2)(t^2 + 5t + 10) = 0$$. Vì $$t^2 + 5t + 10 = (t + \frac{5}{2})^2 + \frac{15}{4} > 0$$ nên $$t = 2 \Leftrightarrow x + \frac{1}{x} = 2 \Leftrightarrow x = 1$$.

**Nhận xét:** Một số bạn dùng bất đẳng thức Côsi chứng minh $$(1 + \frac{1}{x})^3 (1 + x^3) \ge 16$$ là chưa đúng vì $$x$$ có thể âm.

**Các bạn có bài giải tốt:** Quản Đức Bình, Đinh Minh Hà (8A1), Nguyễn Thị Ngọc Huyền (8A3, THCS Lâm Thao, Phú Thọ); Nguyễn Thị Tú Linh, Nguyễn Minh Dương (8A1, THCS Yên Lạc, Vĩnh Phúc); Nguyễn Đức Thiện (8A, THCS Bàn Giản, Lập Thạch, Vĩnh Phúc); Nguyễn Thị Thanh Hương, Nguyễn Văn Minh, Lê Đắc Hùng, Nguyễn Thị Phương (8A), Nguyễn Khánh Thi (7A, THCS Yên Phong, Bắc Ninh); Trần Thị Thùy Linh, Nguyễn Phan Thảo Chi (6B), Hoàng Thị Ngọc Thúy (8B, THCS Hoàng Xuân Hãn, Đức Thọ, Hà Tĩnh); Nguyễn Phùng Thái Cường (8B, THCS Hòa Hiếu II, Thái Hòa, Nghệ An); Trương Hoàng Việt (8/4, THCS Thị trấn Cầu Quan, Tiểu Cần, Trà Vinh).

---

### Bài 4(116) — Cao Văn Dũng
**Đề bài.** Cho $$a, b > 0$$ thỏa mãn $$a + b = 4$$. Tìm giá trị nhỏ nhất của $$P = \frac{a}{\sqrt{b^3 + 1}} + \frac{b}{\sqrt{a^3 + 1}}$$.

**Lời giải.** Với mọi $$x > 0$$, theo Côsi: $$\sqrt{x^3 + 1} = \sqrt{(x + 1)(x^2 - x + 1)} \le \frac{x^2 + 2}{2}$$.
Kết hợp bất đẳng thức Bunhiacopxki:
$$P \ge 2\left(\frac{a}{b^2 + 2} + \frac{b}{a^2 + 2}\right) = 2\left(\frac{a^2}{a(b^2 + 2)} + \frac{b^2}{b(a^2 + 2)}\right) \ge \frac{2(a + b)^2}{ab(a + b) + 2(a + b)} = \frac{8}{ab + 2} \ge \frac{8}{\left(\frac{a + b}{2}\right)^2 + 2} = \frac{4}{3}.$$
Dấu bằng xảy ra khi $$a = b = 2$$.

**Các bạn có lời giải tốt:** Ngô Mai Hương (8C, THCS Đặng Thai Mai, TP. Vinh, Nghệ An); Nguyễn Thu Giang (7H1, THCS Lê Lợi, Hà Đông), Nguyễn Thanh Lan, Nguyễn Ngọc Linh, Nguyễn Thúy Hằng (9B, THCS Nguyễn Thượng Hiền, Ứng Hòa, Hà Nội); Nguyễn Hữu Mai Linh (7A1), Nguyễn Đức Thuận, Vũ Thùy Linh (8A3, THCS Lâm Thao, Phú Thọ); Hoàng Thị Ngọc Thúy (8B, THCS Hoàng Xuân Hãn, Hà Tĩnh); Nguyễn Thanh Tâm (7B, THCS Vĩnh Tường, Vĩnh Phúc); Nguyễn Thị Nga, Nguyễn Thị Tâm (8A1, THCS Yên Lạc, Vĩnh Phúc); Đỗ Nguyễn Vĩnh Huy (9A1, THPT Chuyên Trần Đại Nghĩa, TP. HCM); Nguyễn Trường Phong (9A1, THCS Hồng Bàng, Hải Phòng); Nguyễn Ngọc Quyền (9A, THCS Yên Phong, Bắc Ninh).

---

### Bài 5(116) — Nguyễn Ngọc Hân
**Đề bài.** Có một khu văn phòng gồm 12 phòng làm việc. Biết rằng hai phòng có chung cạnh đều thông nhau. Hỏi có bao nhiêu cách đi từ phòng A sang phòng B mà đi qua đúng 7 phòng?

![Khu văn phòng 12 phòng](/public/ttt/118/figures/giai-toan-qua-thu-116-bai-5.svg)

**Lời giải.** Để đi từ phòng $$A$$ đến phòng $$B$$ qua đúng 7 phòng, ta bắt buộc phải đi qua phòng $$C$$ và phòng $$D$$. Có 2 cách đi từ $$A$$ đến $$C$$, 2 cách đi từ $$C$$ đến $$D$$ và 2 cách đi từ $$D$$ đến $$B$$. Vậy có tất cả $$2 \times 2 \times 2 = 8$$ cách.

**Các bạn có lời giải tốt:** Hoàng Thị Hạnh, Lê Thị Anh, Nghiêm Thị Mai, Nguyễn Thị Phương Nhung, Mẫn Thị Phương Thư (6A3), Nguyễn Thị Thanh Tâm, Nguyễn Vân Anh (6A2, THCS Yên Phong, Bắc Ninh); Nguyễn Quang Huy (9A2, THCS Từ Sơn, Bắc Ninh); Nguyễn Phương Quỳnh (7A2), Tập thể lớp 8A1 (THCS Yên Lạc, Vĩnh Phúc); Nguyễn Thanh Tâm (7B), Nguyễn Quốc Nghiên (8A), Phan Đăng Nam (9C), Trần Công Anh, Bùi Duy Cường (9E, THCS Vĩnh Tường, Vĩnh Phúc); Phan Duy Phúc (9C), Trần Hữu Bình Minh (8C, THCS Đặng Thai Mai, TP. Vinh, Nghệ An); Phạm Thị Ngọc Hà, Nguyễn Việt Hoàng (9/3, THCS Lê Quý Đôn, TP. Hải Dương, Hải Dương); Tập thể lớp 7A1, 8A1, 8A3 (THCS Lâm Thao, Phú Thọ); Nguyễn Thu Giang (7H1, THCS Lê Lợi, Hà Đông), Nguyễn Thanh Lan (9B, THCS Nguyễn Thượng Hiền, Hà Nội); Trần Thị Hương Ly (7B, THCS Hoàng Xuân Hãn, Hà Tĩnh); Đỗ Nguyễn Vĩnh Huy (9A1, THPT Chuyên Trần Đại Nghĩa, TP. HCM); Vũ Thu Trang, Bùi Đức Nhật, Nguyễn Văn Mạnh (6A), Hoàng Thị Thu Hương, Nguyễn Thị Quỳnh Nga (6B, THCS Đại Thắng, Tiên Lãng, Hải Phòng).

---

### Bài 6(116) — Nguyễn Minh Hà
**Đề bài.** Cho tứ giác lồi $$ABCD$$. Biết rằng $$AB \cdot CD = AD \cdot BC$$. Chứng minh rằng $$\widehat{ABD} + \widehat{ACB} = \widehat{ACD} + \widehat{ADB}$$.

![Bài 6(116)](/public/ttt/118/figures/giai-toan-qua-thu-116-bai-6.svg)

**Lời giải.** Lấy điểm $$E$$ sao cho hai tam giác $$AEC$$ và $$ADB$$ đồng dạng (1). Khi đó dễ thấy $$\triangle AED \sim \triangle ACB$$, suy ra $$\frac{DE}{BC} = \frac{AD}{AB}$$ và $$\widehat{AED} = \widehat{ACB}$$ (2).
Kết hợp giả thiết $$\frac{AD}{AB} = \frac{DC}{BC}$$ suy ra $$DE = DC$$, nên $$\triangle DCE$$ cân tại $$D$$ và $$\widehat{DCE} = \widehat{DEC}$$ (3).
Từ (1), (2), (3):
$$\widehat{ABD} + \widehat{ACB} = \widehat{ACE} + \widehat{AED} = \widehat{ACD} - \widehat{DCE} + \widehat{AEC} + \widehat{DEC} = \widehat{ACD} + \widehat{AEC} = \widehat{ACD} + \widehat{ADB}.$$

*Cách dựng hình chính xác:* Vẽ tam giác $$ABD$$ không cân tại $$A$$; vẽ đường phân giác trong $$AX$$ và đường phân giác ngoài $$AY$$ của tam giác $$ABD$$; trên nửa mặt phẳng bờ $$BD$$ không chứa $$A$$, lấy $$C$$ thuộc đường tròn đường kính $$XY$$ sao cho $$ABCD$$ lồi.

**Các bạn có lời giải ngắn gọn và tốt:** Phạm Thị Ngọc Hà (9/3, THCS Lê Quý Đôn, Hải Dương); Vũ Thùy Linh (8A3, THCS Lâm Thao, Phú Thọ); Mẫn Bá Tuấn (8A, THCS Yên Phong, Bắc Ninh); Nguyễn Trường Phong (9A1, THCS Hồng Bàng, Hải Phòng); Nguyễn Trọng Đức, Nguyễn Kiều Linh, Nguyễn Huy Tuyển (9A3, THCS Lâm Thao, Phú Thọ).

---

### Các bạn được thưởng kì này (Microsoft Việt Nam tài trợ)
Nguyễn Ngọc Linh, Nguyễn Thanh Lan (9B, THCS Nguyễn Thượng Hiền, Ứng Hòa, Hà Nội); Nguyễn Thanh Tâm (7B), Bùi Duy Cường (9E, THCS Vĩnh Tường, Vĩnh Phúc); Trương Hoàng Việt (8/4, THCS Thị trấn Cầu Quan, Tiểu Cần, Trà Vinh); Vũ Thùy Linh (8A3, THCS Lâm Thao, Phú Thọ); Hoàng Thị Ngọc Thúy (8B, THCS Hoàng Xuân Hãn, Đức Thọ, Hà Tĩnh); Đỗ Nguyễn Vĩnh Huy (9A1, THPT Chuyên Trần Đại Nghĩa, TP. HCM); Nguyễn Trường Phong (9A1, THCS Hồng Bàng, Hải Phòng); Phạm Thị Ngọc Hà (9/3, THCS Lê Quý Đôn, Hải Dương).
