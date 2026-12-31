---
layout: ttt_article
title: "Có là số nguyên không? và Kết quả Có giá trị lớn nhất không? (TTT2 số 267)"
issue: "269-270"
section: "Compa vui tính"
author: "Nguyễn Tấn Ngọc, Quang Anh"
pages: "12"
permalink: /ttt/269-270/12-co-la-so-nguyen-khong/
order: 120
---

**Kì này: CÓ LÀ SỐ NGUYÊN KHÔNG?**

**Bài toán.** Cho số nguyên $$n$$ và $$n > 2025$$. Gọi $$x$$ là số thực sao cho $$x^n = 2025^n + 2026^n$$. Hỏi $$x$$ có thể là số nguyên không?

**NGUYỄN TẤN NGỌC** *(Trường THCS Bình Định, Gia Lai)*

## Kết quả (TTT2 số 267): CÓ GIÁ TRỊ LỚN NHẤT KHÔNG?

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/co-la-so-nguyen-khong-fig1.svg" alt="Tam giác tù ABC có điểm D nằm giữa B và C sao cho DB = AB = c">
  <figcaption>Hình vẽ minh họa Kết quả Có giá trị lớn nhất không?.</figcaption>
</figure>

Từ giả thiết $$3\widehat{B} + 2\widehat{C} = 180^\circ$$ ta có $$3\widehat{B} + 2\widehat{C} = \widehat{A} + \widehat{B} + \widehat{C}$$.

Suy ra

$$
\widehat{A} = 2\widehat{B} + \widehat{C} = \frac{\widehat{B} + (3\widehat{B} + 2\widehat{C})}{2} = \frac{\widehat{B}}{2} + 90^\circ.
$$

Vậy tam giác $$ABC$$ có $$\widehat{BAC}$$ là góc tù nên cạnh $$BC$$ là cạnh lớn nhất. Điều này dẫn đến tồn tại điểm $$D$$ nằm giữa $$B$$ và $$C$$ sao cho $$DB = AB$$.

Khi đó $$\widehat{DAB} = 90^\circ - \dfrac{\widehat{B}}{2}$$, dẫn đến

$$
\widehat{DAC} = \widehat{BAC} - \widehat{DAB} = \left(90^\circ + \frac{\widehat{B}}{2}\right) - \left(90^\circ - \frac{\widehat{B}}{2}\right) = \widehat{B}.
$$

Từ đó suy ra các tam giác $$ABC$$ và $$DAC$$ đồng dạng nên ta có $$\dfrac{AC}{DC} = \dfrac{BC}{AC}$$ hay $$b^2 = a(a - c)$$.

$$
\Rightarrow a(b + c) = a^2 - b^2 + ab = \frac{5a^2}{4} - \left(\frac{a}{2} - b\right)^2 \le \frac{5a^2}{4} \Rightarrow \frac{b + c}{a} \le \frac{5}{4}.
$$

Dấu đẳng thức xảy ra khi và chỉ khi

$$
\frac{a}{2} = b,\ \frac{b + c}{a} = \frac{5}{4} \Leftrightarrow \frac{a}{4} = \frac{b}{2} = \frac{c}{3}.
$$

Vậy biểu thức $$\dfrac{b + c}{a}$$ có giá trị lớn nhất là $$\dfrac{5}{4}$$ và đạt được giá trị này khi $$\dfrac{a}{4} = \dfrac{b}{2} = \dfrac{c}{3}$$.

**Nhận xét.** Với giả thiết $$3\widehat{B} + 2\widehat{C} = 180^\circ$$ thì độ lớn mỗi góc của tam giác $$ABC$$ có sự thay đổi, dẫn đến độ dài mỗi cạnh của tam giác $$ABC$$ cũng thay đổi. Rất tiếc kì này không có bạn nào đưa ra lời giải đúng.

**QUANG ANH**
