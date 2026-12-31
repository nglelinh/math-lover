---
layout: ttt_article
title: "Kết luận như thế đã đúng chưa?"
slug: "sai-o-dau-sua-cho-dung-ket-luan-nhu-the-da-dung-chua"
issue: "202"
month: 12
year: 2019
order: 50
pages: "7"
magazine_pages: "7"
section: "Sai ở đâu? Sửa cho đúng"
author: "Trần Anh Tuấn (Trường THCS Phú Phúc, Lý Nhân, Hà Nam), Vi Mạnh Tường"
lang: vi
permalink: /ttt/202/sai-o-dau-sua-cho-dung-ket-luan-nhu-the-da-dung-chua/
---

**Bài toán.** Cho tứ giác lồi $$ABCD$$. Tìm vị trí điểm $$M$$ nằm trong tứ giác $$ABCD$$ sao cho $$MA + MB + MC + MD$$ đạt giá trị nhỏ nhất.

*Một bạn học sinh đã có lời giải như sau:*

<figure class="ttt-figure">
  <img src="/public/ttt/202/figures/sai-o-dau-sua-cho-dung-ket-luan-nhu-the-da-dung-chua-fig1.svg" alt="Tứ giác lồi ABCD và điểm M nằm bên trong tứ giác">
  <figcaption>Hình vẽ minh họa bài toán tứ giác lồi \(ABCD\)</figcaption>
</figure>

Xét tam giác $$MAC$$ ta có $$MA + MC > AC$$.

Xét tam giác $$MBD$$ ta có $$MB + MD > BD$$.

Do đó $$MA + MB + MC + MD > AC + BD$$.

Vậy không tồn tại điểm $$M$$ nằm trong tứ giác $$ABCD$$ để $$MA + MB + MC + MD$$ đạt giá trị nhỏ nhất.

*Các bạn có ý kiến gì về lời giải trên không?*

**TRẦN ANH TUẤN**  
*Trường THCS Phú Phúc, Lý Nhân, Hà Nam*

## Kết quả (TTT2 số 199): Một lời giải... như đúng

Lời giải này mắc lỗi sai ở phép biến đổi: Chia từng vế của 2 bất đẳng thức cùng chiều, lỗi sai này hầu hết các em phát hiện ra và đã sửa lại bằng lời giải đúng.

**Lời giải đúng.** Áp dụng bất đẳng thức AM-GM cho 2 số dương ta có

$$\frac{\sqrt{bc}}{a + 2\sqrt{bc}} = \frac{1}{2}\left(1 - \frac{a}{a + 2\sqrt{bc}}\right) \le \frac{1}{2}\left(1 - \frac{a}{a + b + c}\right).$$

Đẳng thức xảy ra khi và chỉ khi $$b = c$$.

Tương tự ta có:

$$\frac{\sqrt{ca}}{b + 2\sqrt{ca}} \le \frac{1}{2}\left(1 - \frac{b}{a + b + c}\right),$$

$$\frac{\sqrt{ab}}{c + 2\sqrt{ab}} \le \frac{1}{2}\left(1 - \frac{c}{a + b + c}\right).$$

Từ đó suy ra

$$P \le \frac{1}{2}\left(1 - \frac{a}{a + b + c}\right) + \frac{1}{2}\left(1 - \frac{b}{a + b + c}\right) + \frac{1}{2}\left(1 - \frac{c}{a + b + c}\right) = \frac{1}{2}\left(3 - \frac{a + b + c}{a + b + c}\right) = 1.$$

Suy ra $$P \le 1$$.

Đẳng thức xảy ra khi và chỉ khi $$a = b = c$$.

Vậy $$P_{\max}$$ là $$1$$ khi $$a = b = c$$.

**Nhận xét.** Các bạn sau được thưởng kì này: *Phạm Ngọc Trinh*, 9B, THCS Hồ Xuân Hương, Quỳnh Lưu, **Nghệ An**; *Nguyễn Phạm Thanh Nga*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Đặng Vũ Cường*, 9A5, THCS Cầu Giấy, Q. Cầu Giấy, **Hà Nội**; *Hoàng Thị Yến Linh*, 9A, THCS Lê Văn Thịnh, Gia Bình, **Bắc Ninh**; *Lê Thị Diệu Thúy*, 9A, THCS Bình Thịnh, Đức Thọ, **Hà Tĩnh**.

**VI MẠNH TƯỜNG**
