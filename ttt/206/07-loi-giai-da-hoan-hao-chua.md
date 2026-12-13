---
layout: ttt_article
title: "Lời giải đã hoàn hảo chưa? & Kết quả Tồn tại hay không tồn tại?"
slug: "loi-giai-da-hoan-hao-chua"
issue: "206"
order: 70
pages: "7"
section: "Sai ở đâu? Sửa cho đúng"
author: "Nguyễn Xuân Bình, Vi Mạnh Tường"
lang: vi
permalink: /ttt/206/loi-giai-da-hoan-hao-chua/
---

## Lời giải đã hoàn hảo chưa?

*Nguyễn Xuân Bình — Nhà xuất bản Giáo dục Việt Nam*

**Bài toán.** Cô Mai có một miếng vải hình tam giác vuông, cô muốn cắt miếng vải này để được chiếc khăn tay hình chữ nhật. Em hãy giúp cô Mai cách cắt để được chiếc khăn tay có diện tích lớn nhất.

*Một bạn đã có lời giải như sau:*

<figure class="ttt-figure">
  <img src="/public/ttt/206/figures/loi-giai-da-hoan-hao-chua-fig1.svg" alt="Tam giác vuông ABC tại A và hình chữ nhật AMPN nội tiếp">
  <figcaption>Tam giác vuông \(ABC\) tại \(A\) và hình chữ nhật \(AMPN\) với \(P \in BC\).</figcaption>
</figure>

Giả sử miếng vải là tam giác $$ABC$$ vuông tại $$A$$. Ta cần dựng hình chữ nhật $$AMPN$$ sao cho diện tích hình chữ nhật $$AMPN$$ lớn nhất, tức là tìm vị trí của $$P$$ trên $$BC$$ để tích $$PM \cdot PN$$ lớn nhất.

Ta có:

$$\frac{PM}{CA} = \frac{BP}{BC}, \qquad \frac{PN}{BA} = \frac{PC}{BC}$$

$$\Rightarrow \frac{PM}{CA} + \frac{PN}{BA} = \frac{BP}{BC} + \frac{PC}{BC} = \frac{BC}{BC} = 1.$$

Do đó $$\frac{PM}{CA} \cdot \frac{PN}{BA}$$ lớn nhất khi và chỉ khi:

$$\frac{PM}{CA} = \frac{PN}{BA} \Leftrightarrow \frac{BP}{BC} = \frac{PC}{BC} \Leftrightarrow PB = PC.$$

Vậy hình chữ nhật $$AMPN$$ có diện tích lớn nhất khi và chỉ khi $$P$$ là trung điểm của $$BC$$.

*Theo các bạn, lời giải trên đã hoàn hảo chưa?*

## Kết quả (TTT2 số 203): Tồn tại hay không tồn tại?

**Nhận xét:** Cách suy luận của bạn đó là không đúng, vì đẳng thức không xảy ra ở giá trị này nhưng có thể xảy ra ở giá trị khác.

**Lời giải đúng:**

$$P = a^2 + b^2 + a + b + \frac{1}{a} + \frac{1}{b} + \frac{a}{b} + \frac{b}{a}$$

$$= 1 + \left(a + \frac{1}{2a}\right) + \left(b + \frac{1}{2b}\right) + \left(\frac{a}{b} + \frac{b}{a}\right) + \frac{1}{2}\left(\frac{1}{a} + \frac{1}{b}\right)$$

$$\ge 1 + \sqrt{2} + \sqrt{2} + 2 + \frac{1}{2} \cdot 2\sqrt{\frac{1}{ab}}$$

$$\ge 3 + 2\sqrt{2} + \frac{1}{\sqrt{\frac{a^2 + b^2}{2}}} = 3 + 3\sqrt{2}.$$

Đẳng thức xảy ra khi và chỉ khi:

$$a = \frac{1}{2a},\ b = \frac{1}{2b},\ \frac{a}{b} = \frac{b}{a},\ a^2 + b^2 = 1;\ a > 0;\ b > 0 \Leftrightarrow a = b = \frac{\sqrt{2}}{2}.$$

Vậy giá trị nhỏ nhất của $$P$$ là $$3 + 3\sqrt{2}$$ tại $$a = b = \frac{\sqrt{2}}{2}$$.

**Nhận xét.** Đây là bài toán quen thuộc, đa số học sinh gặp sai lầm khi tìm giá trị lớn nhất, nhỏ nhất của biểu thức đại số, khi chứng minh bất đẳng thức mà không chỉ ra được giá trị của các biến số để đẳng thức xảy ra, dẫn đến kết luận sai. Kì này có nhiều bạn tham gia giải bài đều chỉ ra được lỗi sai và có lời giải đúng. Các bạn sau có lời giải tốt, được thưởng kì này: *Nguyễn Trung Kiên*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Thị Chi Mai*, 8G, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Bùi Kim Chúc*, 9A3, THCS Giấy Phong Châu, Phù Ninh; *Phùng Đăng Dương*, 9C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Trần Trung Phúc*, 8A4, THCS Ngô Gia Tự, Hồng Bàng, **Hải Phòng**.

*VI MẠNH TƯỜNG*
