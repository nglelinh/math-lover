---
layout: ttt_article
title: "Bài toán chuyển động biết hiệu hai vận tốc và hiệu hai thời gian giải bằng phương pháp giả thiết tạm"
slug: "01-bai-toan-chuyen-dong-gia-thiet-tam"
section: "Học ra sao?"
author: "Vũ Hữu Bình (25 Phố Yên Thái, Hoàn Kiếm, Hà Nội)"
issue: 119
month: 1
year: 2013
magazine_pages: "2–3"
lang: vi
permalink: /ttt/119/01-bai-toan-chuyen-dong-gia-thiet-tam/
---

**Bài toán 1.** Anh Việt đi từ $$A$$ và đã đến $$B$$ gặp bạn đúng giờ hẹn. Anh nói với bạn rằng nếu tôi đi với vận tốc ít hơn vận tốc đã đi $$6\text{ km/h}$$ thì đến $$B$$ sau giờ hẹn $$2$$ giờ. Còn nếu tôi đi với vận tốc nhiều hơn vận tốc đã đi $$10\text{ km/h}$$ thì đến $$B$$ trước giờ hẹn $$2$$ giờ. Tính thời gian anh Việt đã đi quãng đường $$AB$$.

## Giải bằng phương pháp đại số

Gọi vận tốc và thời gian anh Việt đã đi quãng đường $$AB$$ lần lượt là $$v\text{ (km/h)}$$ và $$t\text{ (h)}$$ ($$v, t > 0$$); vận tốc và thời gian đi trong trường hợp thứ nhất và trường hợp thứ hai theo thứ tự là $$v_1, v_2\text{ (km/h)}$$ và $$t_1, t_2\text{ (h)}$$ ($$v_1, t_1, v_2, t_2 > 0$$).

Ta có $$vt = v_1 t_1 = v_2 t_2$$, với $$v - v_1 = 6, \; t_1 - t = 2$$ và $$v_2 - v = 10, \; t - t_2 = 2$$.

Từ $$vt = v_1 t_1$$ suy ra $$vt = v_1(t + 2) \Rightarrow vt = v_1 t + 2v_1$$. Do đó:

$$2v_1 = (v - v_1)t = 6t. \qquad (1)$$

Từ $$vt = v_2 t_2$$ suy ra $$vt = v_2(t - 2) \Rightarrow vt = v_2 t - 2v_2$$. Do đó:

$$2v_2 = (v_2 - v)t = 10t. \qquad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$2v_2 - 2v_1 = 10t - 6t \Rightarrow v_2 - v_1 = 2t$$.

Ta lại có $$v_2 - v_1 = (v_2 - v) + (v - v_1) = 10 + 6 = 16$$ nên $$t = 8$$.

Vậy thời gian anh Việt đi quãng đường $$AB$$ là $$8$$ giờ.

## Giải bằng phương pháp giả thiết tạm

Giả sử có xe $$1$$ và xe $$2$$ cùng đi từ $$A$$ đến $$B$$ và cùng xuất phát với anh Việt. Xe $$1$$ đi với vận tốc chậm hơn vận tốc của anh Việt $$6\text{ km/h}$$, xe $$2$$ đi với vận tốc nhanh hơn vận tốc của anh Việt $$10\text{ km/h}$$. Khi anh Việt đi đến $$B$$ thì xe $$1$$ mới chỉ đi đến $$C$$ (chưa đến $$B$$) và xe $$2$$ đi đến $$D$$ (đi quá $$B$$).

![Sơ đồ quãng đường A C B D](/public/ttt/119/figures/fig-01-chuyen-dong.svg)

Xe $$1$$ đi tiếp quãng đường $$CB$$ trong $$2$$ giờ, xe $$2$$ đi quãng đường $$BD$$ trong $$2$$ giờ.

Vận tốc của xe $$2$$ lớn hơn vận tốc của xe $$1$$ là $$10 + 6 = 16\text{ (km/h)}$$ nên quãng đường $$BD$$ dài hơn quãng đường $$CB$$ là $$16 \cdot 2 = 32\text{ (km)}$$.

Giả sử cùng thời gian anh Việt đi quãng đường $$AB$$, đồng thời có xe $$3$$ đi từ $$C$$ đến $$B$$ và xe $$4$$ đi từ $$B$$ đến $$D$$ thì vận tốc xe $$3$$ là $$6\text{ km/h}$$ và vận tốc xe $$4$$ là $$10\text{ km/h}$$.

Vận tốc của xe $$4$$ lớn hơn vận tốc của xe $$3$$ là $$10 - 6 = 4\text{ (km/h)}$$.

Thời gian xe $$3$$ đi quãng đường $$CB$$ là $$32 : 4 = 8\text{ (giờ)}$$.

Vậy thời gian anh Việt đi quãng đường $$AB$$ là $$8$$ giờ.

## Mối quan hệ giữa hai cách giải

- Biến đổi $$v_1(t+2) = vt$$ thành $$v_1 t + 2v_1 = vt$$ diễn đạt: khi anh Việt đi hết $$AB$$ ($$vt$$) thì xe $$1$$ đi đoạn $$AC$$ ($$v_1 t$$) và cần $$2$$ giờ để đi tiếp $$CB$$ nên $$CB = 2v_1$$.
- Tương tự, $$v_2(t-2) = vt$$ thành $$v_2 t - 2v_2 = vt$$ diễn đạt $$BD = 2v_2$$.
- $$2v_1 = 6t$$ diễn đạt $$CB$$ do xe $$3$$ vận tốc $$6\text{ km/h}$$ đi trong thời gian $$t$$; $$2v_2 = 10t$$ diễn đạt $$BD$$ do xe $$4$$ vận tốc $$10\text{ km/h}$$ đi trong thời gian $$t$$.
- Biểu thức $$2v_2 - 2v_1$$ là hiệu quãng đường $$BD - CB$$; chia cho hiệu vận tốc $$10 - 6$$ được thời gian $$t$$.

Ngoài ra, theo cách giải đại số thông thường:

$$\begin{cases}(v - 6)(t + 2) = vt \\ (v + 10)(t - 2) = vt\end{cases} \iff \begin{cases}2v - 6t = 12 \\ 2v - 10t = -20\end{cases} \iff \begin{cases}4t = 32 \\ v - 3t = 6\end{cases} \iff \begin{cases}v = 30 \\ t = 8\end{cases}$$

*(thỏa mãn)*.

## Khai thác bài toán & Bài tập tự luyện

*Bài toán 1* có đặc điểm là hiệu hai thời gian bằng nhau (đều bằng $$2$$ giờ). Ta sẽ gặp khó khăn khi giải bằng phương pháp giả thiết tạm nếu hai hiệu thời gian không bằng nhau, như trong bài toán sau:

**Bài toán 2.** Anh Nam đi từ $$A$$ và đã đến $$B$$ gặp bạn đúng giờ hẹn. Anh nói với bạn rằng nếu tôi đi với vận tốc ít hơn vận tốc đã đi $$16\text{ km/h}$$ thì đến $$B$$ sau giờ hẹn $$2$$ giờ, còn nếu tôi đi với vận tốc nhiều hơn vận tốc đã đi $$20\text{ km/h}$$ thì đến $$B$$ trước giờ hẹn $$1$$ giờ. Tính thời gian anh Nam đã đi quãng đường $$AB$$ và chiều dài quãng đường đó.

**Bài tập 1.** Ba người khởi hành cùng một lúc đi từ $$A$$ đến $$B$$. Người thứ hai đi chậm hơn người thứ nhất $$4\text{ km/h}$$ nên đến $$B$$ sau người thứ nhất $$1$$ giờ. Người thứ ba đi nhanh hơn người thứ nhất $$6\text{ km/h}$$ nên đến $$B$$ trước người thứ nhất $$1$$ giờ. Tính thời gian người thứ nhất đi quãng đường $$AB$$ và chiều dài quãng đường đó.
