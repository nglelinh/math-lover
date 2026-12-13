---
layout: ttt_article
title: "Về một bất đẳng thức hình học"
slug: "17-ban-doc-phat-hien-bat-dang-thuc-hinh-hoc"
section: "Bạn đọc phát hiện"
author: "Thái Nhật Phượng (GV. THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)"
issue: 119
month: 1
year: 2013
magazine_pages: "26"
lang: vi
permalink: /ttt/119/17-ban-doc-phat-hinh-bat-dang-thuc-hinh-hoc/
---

*TTT2 số 101* đăng bài viết *Một bất đẳng thức hình học* của tác giả Nguyễn Đễ nêu bài toán: Từ đỉnh góc vuông của một tam giác vuông vẽ các đường cao, đường phân giác, đường trung tuyến có chiều dài tương ứng là $$h, l, m$$. Chứng minh $$l^4 \le mh^3$$.

Tác giả đã xét trường hợp $$AB < AC$$, chứng minh được $$\widehat{KAH} = \widehat{KAM}$$ và đưa ra 3 bổ đề để chứng minh:

$$l^2 = \frac{2h^2m}{h + m}. \qquad (*)$$

Sau đây là một lời giải khác cho bài toán trên.

![Tam giác vuông ABC với đường cao AH, phân giác AK, trung tuyến AM](/public/ttt/119/figures/fig-17-bdt-hinh-hoc.svg)

**Lời giải.** Theo tính chất đường phân giác ta có $$\dfrac{HK}{HA} = \dfrac{MK}{MA}$$. Suy ra:

$$\frac{HK}{HA} = \frac{HK + MK}{HA + MA} = \frac{HM}{HA + MA} = \frac{\sqrt{m^2 - h^2}}{h + m} \implies HK = \frac{h\sqrt{m^2 - h^2}}{h + m}.$$

Mà $$HK = \sqrt{l^2 - h^2}$$ nên:

$$\sqrt{l^2 - h^2} = \frac{h\sqrt{m^2 - h^2}}{h + m} \implies l^2 = h^2 + \frac{h^2(m^2 - h^2)}{(h + m)^2} = h^2 + \frac{h^2(m - h)}{h + m} = \frac{2h^2m}{h + m}.$$

Theo bất đẳng thức Côsi ta có $$h + m \ge 2\sqrt{hm}$$, suy ra:

$$l^2 \le \frac{h^2m}{\sqrt{hm}} \implies l^4 \le h^3m.$$

**Nhận xét:**
1. Từ $$(*)$$ suy ra $$2mh^2 - l^2h - l^2m = 0$$. Giải phương trình bậc hai ẩn $$h$$ được $$h = \dfrac{l^2 + l\sqrt{l^2 + 8m^2}}{4m}$$.
2. Từ $$(*)$$ suy ra $$\dfrac{h^2}{l^2} = \dfrac{h + m}{2m} = \dfrac{h}{2m} + \dfrac{1}{2} \implies \dfrac{h^2}{l^2} > \dfrac{1}{2}$$ và $$\dfrac{h^2}{l^2} > \dfrac{h}{2m}$$, hay $$\dfrac{h}{l} > \dfrac{\sqrt{2}}{2}$$ và $$l^2 < 2hm$$.
3. Gọi $$r$$ là bán kính đường tròn nội tiếp $$\triangle ABC$$. Ta có:

$$h + m = \frac{bc}{a} + \frac{a}{2} = \frac{2bc + a^2}{2a} = \frac{(b + c)^2}{2a} \ge \frac{4bc}{2a} = \frac{2bc}{a} = \frac{4S}{a} = \frac{2r(a + b + c)}{a} > \frac{4ra}{a} = 4r.$$

Kết hợp với $$(*)$$ suy ra $$l^2 < \dfrac{2h^2m}{4r} \implies \dfrac{h}{l} > \sqrt{\dfrac{2r}{m}}$$.
