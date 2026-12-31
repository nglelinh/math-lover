---
layout: ttt_article
title: "Chia đôi chu vi tam giác"
issue: "172"
section: "Compa vui tính"
author: "Phạm Tuấn Khải"
pages: "15"
order: 150
---

**Kì này: CHIA ĐÔI CHU VI TAM GIÁC**

**Bài toán.** Cho tam giác $$ABC$$. Hãy chỉ ra cách dựng điểm $$M$$ thuộc $$BC$$ sao cho $$M$$ và $$A$$ chia chu vi tam giác $$ABC$$ thành hai phần bằng nhau ($$AB + BM = AC + CM$$). Nếu $$\widehat{A} = 90^\circ$$, $$\widehat{B} = 60^\circ$$. Tính $$\widehat{MAB}$$.

**PHẠM TUẤN KHẢI**  
*(Số 29 ngõ 67 đường Giáp Bát, Q. Hoàng Mai, Hà Nội)*

## Kết quả (TTT2 số 170): Đúng hay sai?

Vẽ đường phân giác $$AD$$ của tam giác $$ABC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/172/figures/chia-doi-chu-vi-tam-giac-fig1.svg" alt="Tam giác ABC với đường phân giác AD">
  <figcaption>Tam giác \(ABC\) với đường phân giác \(AD\).</figcaption>
</figure>

Theo tính chất đường phân giác có

$$\frac{DB}{AB} = \frac{DC}{AC} = \frac{DB + DC}{AB + AC} = \frac{BC}{AB + AC} = \frac{12}{8 + 10} = \frac{2}{3}.$$

Từ đó $$DB = \dfrac{2}{3} AB = \dfrac{2 \cdot 8}{3} = \dfrac{16}{3}\text{ (cm)}$$.

Hai tam giác $$ABD$$ và $$CBA$$ có góc $$B$$ chung và $$\dfrac{BD}{BA} = \dfrac{2}{3} = \dfrac{BA}{BC}$$ nên $$\triangle ABD$$ và $$\triangle CBA$$ đồng dạng với nhau. Suy ra $$\widehat{BAD} = \widehat{BCA}$$.

Do đó $$\widehat{BAC} = 2\widehat{BAD} = 2\widehat{BCA}$$.

Vì $$AB < AC < BC$$ nên $$\widehat{BCA} < \widehat{ABC} < \widehat{BAC}$$.

Do đó $$\widehat{ABC} < 2\widehat{BAC}$$ và $$\widehat{BAC} = 2\widehat{BCA} < 2\widehat{ABC}$$.

Vậy tam giác $$ABC$$ có *đúng* một góc gấp đôi một góc khác, bạn Hồng Hà nói đúng.

**Nhận xét.** Một số bạn sử dụng công thức phức tạp để chứng minh. Đa số các bạn chưa đọc kĩ đề bài nên chỉ chứng minh được $$\widehat{BAC} = 2\widehat{BCA}$$ mà chưa so sánh các góc còn lại. Các bạn sau có lời giải tốt được thưởng: *Nguyễn Lê Anh Thư*, 8/1, THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, **Khánh Hòa**; *Nguyễn Đình Quân*, 9C, THCS Bạch Liêu, Yên Thành, **Nghệ An**; *Bùi Phương Anh*, 8D, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Bùi Xuân Dưỡng*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**.

**Các bạn sau có lời giải đúng được khen:** *Nguyễn Thị Nga, Nguyễn Thị Hằng B, Chu Tuấn Nghĩa, Phan Thị Thảo Ngân*, 9C, THCS Bạch Liêu, Yên Thành, **Nghệ An**.

**ANH COMPA**
