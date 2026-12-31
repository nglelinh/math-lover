---
layout: ttt_article
title: "Xấp xỉ gần đúng các góc nhỏ"
slug: "22-xap-xi-gan-dung-cac-goc-nho"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "Vũ Kim Thủy"
issue: 151
month: 9
year: 2015
magazine_pages: "22"
lang: vi
permalink: /ttt/151/22-xap-xi-gan-dung-cac-goc-nho/
---

**Chú ý.** Trên đường tròn tùy ý, cung có độ dài bằng bán kính được gọi là cung có số đo $$1$$ rađian (viết tắt là $$\text{rad}$$).

Từ đó $$1^\circ = \frac{\pi}{180} \text{ rad}$$ và $$1 \text{ rad} = \left(\frac{180}{\pi}\right)^\circ$$.

Tính gần đúng các góc nhỏ là vấn đề quan trọng đối với sự phát triển của lượng giác. Chẳng hạn xét các góc nhỏ (dưới $$5^\circ$$) ta thấy:

1. $$\sin x \approx x$$;
2. $$\operatorname{tg} x \approx x$$;
3. $$\cos x \approx 1 - \frac{x^2}{2}$$.

Trong đó $$x$$ là góc nhỏ đo bằng rađian và $$x^3, x^4, x^5, \ldots$$ là nhỏ không đáng kể.

Ta có thể xem xét các ví dụ sau:

- $$4^\circ = 4\left(\frac{\pi}{180}\right) \text{ rad} = 0{,}06981317 = 0{,}070$$ (đúng đến 3 chữ số thập phân)
- $$\sin 4^\circ = 0{,}069756474 = 0{,}070$$ (đúng đến 3 chữ số thập phân)
- $$\operatorname{tg} 4^\circ = 0{,}069926812 = 0{,}070$$ (đúng đến 3 chữ số thập phân)
- $$\cos 4^\circ = 0{,}99756405 = 0{,}99756$$ (đúng đến 5 chữ số thập phân)
- $$1 - \frac{1}{2}\left(\frac{4\pi}{180}\right)^2 = 0{,}997563061 = 0{,}99756$$ (đúng đến 5 chữ số thập phân)

*Các kết quả trên dựa vào ba định lí sau:*

**Định lí 1.** $$\sin x < x < \operatorname{tg} x$$ với $$x$$ thỏa mãn $$0 < x < \frac{\pi}{2}$$. *(bạn đọc tự chứng minh)*

**Định lí 2.** $$\lim_{x \to 0}\left(\frac{\sin x}{x}\right) = 1$$, $$\lim_{x \to 0}\left(\frac{\operatorname{tg} x}{x}\right) = 1$$.

*Các định lí này khi học ở các lớp trên sẽ được các thầy cô giáo chứng minh.*

**Định lí 3.** Với mọi góc $$x$$ nhỏ mà đo bằng rađian thì

$$\sin x \approx x, \quad \operatorname{tg} x \approx x, \quad \cos x \approx 1 - \frac{x^2}{2}.$$

Thực vậy, từ định lí 2, nếu $$x$$ là góc nhỏ đo bằng rađian thì sai số không đáng kể nên

$$\frac{\sin x}{x} \approx 1; \quad \frac{\operatorname{tg} x}{x} \approx 1.$$

Do đó $$\sin x \approx x$$, $$\operatorname{tg} x \approx x$$.

Ta có $$\cos x = 1 - 2\sin^2\frac{x}{2}$$ và $$\sin\frac{x}{2} \approx \frac{x}{2}$$ nên

$$\cos x \approx 1 - 2\left(\frac{x}{2}\right)^2 = 1 - \frac{x^2}{2}.$$

*Bạn hãy áp dụng các định lí trên để giải một số bài toán sau nhé.*

**Bài tập 1.** Chứng tỏ rằng với những góc nhỏ thì

a) $$2\cos\left(\frac{\pi}{3} + \alpha\right) \approx 1 - \sqrt{3}\alpha - \frac{\alpha^2}{2}$$;

b) $$(1 - \sin^2 2\alpha)\cos 3\alpha \approx 1 - \frac{17}{2}\alpha^2$$.

**Bài tập 2.** Cho đường tròn $$(O)$$ bán kính $$r$$. $$P$$ và $$Q$$ là hai điểm nằm trên đường tròn sao cho $$\widehat{POQ} = \alpha$$ rađian là một góc nhỏ. Tiếp tuyến với đường tròn tại $$P$$ cắt $$OQ$$ kéo dài tại $$T$$. Chứng minh rằng $$QT \approx \frac{1}{2}r\alpha^2$$.

**Chứng minh.** *(bạn đọc tự vẽ hình)*

Ta có $$2\cos x \approx 2 - x^2$$ nên

$$\begin{aligned}
QT &= OT - OQ = \frac{r}{\cos \alpha} - r = r\left(\frac{2}{2\cos\alpha} - 1\right) \\
&\approx r\left(\frac{2}{2 - \alpha^2} - 1\right) \cdot \frac{(2 + \alpha^2)}{(2 + \alpha^2)} \\
&= r\left[\frac{2(2 + \alpha^2) - 4 + \alpha^4}{4 - \alpha^4}\right] \approx r\left(\frac{2\alpha^2 + \alpha^4}{4 - \alpha^4}\right).
\end{aligned}$$

Vì $$\alpha^4$$ nhỏ không đáng kể nên

$$QT \approx r\left(\frac{2\alpha^2}{4}\right) = \frac{1}{2}r\alpha^2.$$
