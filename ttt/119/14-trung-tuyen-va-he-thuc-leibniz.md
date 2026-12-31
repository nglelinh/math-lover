---
layout: ttt_article
title: "Từ công thức tính đường trung tuyến của tam giác đến hệ thức Leibniz"
slug: "14-trung-tuyen-va-he-thuc-leibniz"
section: "Dành cho các nhà toán học nhỏ"
author: "PGS. TS. Lê Quốc Hán (Đại học Vinh), ThS. Lê Thị Ngọc Thúy (Trường CĐSP Nghệ An)"
issue: 119
month: 1
year: 2013
magazine_pages: "22–23"
lang: vi
permalink: /ttt/119/14-trung-tuyen-va-he-thuc-leibniz/
---

## 1. Công thức tính đường trung tuyến

**Kết quả 1.** Cho $$\triangle ABC$$ với các cạnh $$a, b, c$$ và đường trung tuyến $$AM = m_a$$. Khi đó:

$$m_a^2 = \frac{2b^2 + 2c^2 - a^2}{4}.$$

**Chứng minh.** Khi $$b = c$$ thì điều phải chứng minh là hiển nhiên. Giả sử $$b > c$$, kẻ đường cao $$AH$$. Khi đó $$BH = \frac{a}{2} - HM, \; CH = \frac{a}{2} + HM$$.

![Đường trung tuyến AM](/public/ttt/119/figures/fig-14-leibniz-1.svg)

Áp dụng định lí Pytago cho $$\triangle AHB$$ và $$\triangle AHC$$:

$$c^2 = AH^2 + BH^2, \quad b^2 = AH^2 + CH^2 \implies b^2 - c^2 = CH^2 - BH^2 = 2a\cdot HM.$$

Từ đó:

$$b^2 = AH^2 + \left(\frac{a}{2} + HM\right)^2 = AH^2 + HM^2 + \frac{a^2}{4} + a\cdot HM = AM^2 + \frac{a^2}{4} + \frac{b^2 - c^2}{2}$$

$$\implies m_a^2 = AM^2 = b^2 - \frac{a^2}{4} - \frac{b^2 - c^2}{2} = \frac{2b^2 + 2c^2 - a^2}{4}.$$

---

**Bài toán 1.** Cho $$\triangle ABC$$ với các cạnh $$a, b, c$$ và các trung tuyến $$m_a, m_b, m_c$$. Chứng minh các hệ thức:
1) $$m_a^2 + m_b^2 + m_c^2 = \dfrac{3}{4}(a^2 + b^2 + c^2)$$;
2) $$m_a^4 + m_b^4 + m_c^4 = \dfrac{9}{16}(a^4 + b^4 + c^4)$$.

**Lời giải.**
1) Theo Kết quả 1: $$4m_a^2 = 2b^2 + 2c^2 - a^2$$, $$4m_b^2 = 2a^2 + 2c^2 - b^2$$, $$4m_c^2 = 2a^2 + 2b^2 - c^2$$. Cộng lại được $$4(m_a^2 + m_b^2 + m_c^2) = 3(a^2 + b^2 + c^2)$$.
2) Áp dụng $$(x + y + z)^2 = x^2 + y^2 + z^2 + 2xy + 2yz + 2zx$$ ta có:

$$16m_a^4 = (2b^2 + 2c^2 - a^2)^2 = a^4 + 4b^4 + 4c^4 - 4a^2b^2 - 4a^2c^2 + 8b^2c^2.$$

Viết tương tự cho $$16m_b^4, 16m_c^4$$ rồi cộng lại suy ra đpcm.

---

**Bài toán 2.** Cho $$\triangle ABC$$, trung tuyến $$BM$$ và $$CN$$. Chứng minh rằng $$BM \perp CN \iff b^2 + c^2 = 5a^2$$.

![Trung tuyến BM vuông góc CN](/public/ttt/119/figures/fig-14-leibniz-2.svg)

**Lời giải.** Gọi $$G$$ là trọng tâm $$\triangle ABC$$. Khi đó $$BG = \frac{2}{3}m_b, \; CG = \frac{2}{3}m_c$$. Theo định lí Pytago:

$$BM \perp CN \iff BG^2 + CG^2 = BC^2 \iff \frac{4}{9}m_b^2 + \frac{4}{9}m_c^2 = a^2 \iff \frac{4}{9}\cdot \frac{4a^2 + 2b^2 + 2c^2 - b^2 - c^2}{4} = a^2 \iff b^2 + c^2 = 5a^2.$$

*Chú ý 1:* Ba số $$x, y, z$$ lập thành một cấp số cộng nếu $$x + z = 2y$$.

---

**Bài toán 3.** Cho $$\triangle ABC$$, trung tuyến $$AM, CN$$ cắt nhau tại $$G$$. Chứng minh rằng điều kiện cần và đủ để bốn điểm $$B, M, G, N$$ nằm trên một đường tròn là $$a^2, b^2, c^2$$ lập thành một cấp số cộng.

![Bốn điểm B, M, G, N cùng thuộc đường tròn](/public/ttt/119/figures/fig-14-leibniz-3.svg)

**Lời giải.** $$B, M, G, N$$ nằm trên một đường tròn khi và chỉ khi:

$$AG\cdot AM = AN\cdot AB \iff \frac{2}{3}m_a^2 = \frac{c^2}{2} \iff 4m_a^2 = 3c^2 \iff 2b^2 + 2c^2 - a^2 = 3c^2 \iff a^2 + c^2 = 2b^2.$$

---

**Bài toán 4.** Cho $$\triangle ABC$$, các trung tuyến $$m_a, m_b, m_c$$.
1) Chứng minh rằng tồn tại một tam giác $$A'B'C'$$ có số đo các cạnh là $$m_a, m_b, m_c$$.
2) Tìm hệ thức liên hệ giữa $$a, b, c$$ để hai tam giác $$ABC$$ và $$A'B'C'$$ đồng dạng với nhau.

![Tam giác có ba cạnh là ba đường trung tuyến](/public/ttt/119/figures/fig-14-leibniz-4.svg)

**Lời giải.**
1) Gọi $$G$$ là trọng tâm và $$AM, BN, CP$$ là các trung tuyến của $$\triangle ABC$$. Gọi $$D$$ là điểm đối xứng của $$G$$ qua $$M$$, suy ra $$\triangle CGD$$ có các cạnh là $$\frac{2}{3}m_a, \frac{2}{3}m_b, \frac{2}{3}m_c$$. Đường thẳng qua $$P$$ song song với $$AD$$ cắt $$CD$$ tại $$E$$ thì $$\triangle CPE$$ có các cạnh bằng $$m_a, m_b, m_c$$.
2) Giả sử $$a \ge b \ge c$$ thì $$m_a^2 - m_b^2 = \frac{3}{4}(b^2 - a^2) \le 0 \implies m_a \le m_b \le m_c$$. Do đó:

$$\triangle ABC \sim \triangle A'B'C' \iff \frac{a}{m_c} = \frac{b}{m_b} = \frac{c}{m_a} \implies \frac{a^2}{m_c^2} = \frac{b^2}{m_b^2} = \frac{c^2}{m_a^2} = \frac{a^2+b^2+c^2}{m_a^2+m_b^2+m_c^2} = \frac{4}{3}.$$

Kết hợp với Kết quả 1 ta được $$a^2 + c^2 = 2b^2$$.

---

**Bài toán 5.** Trong mặt phẳng cho hai điểm $$A, B$$ cố định và điểm $$M$$ chuyển động sao cho $$MA^2 + MB^2 = k^2$$ ($$k$$ là độ dài cho trước). Tìm tập hợp các điểm $$M$$.

**Lời giải.** Gọi $$O$$ là trung điểm $$AB$$. Khi đó $$MA^2 + MB^2 = 2MO^2 + \dfrac{a^2}{2}$$, suy ra $$MO^2 = \dfrac{2k^2 - a^2}{4}$$.
- Nếu $$k < \dfrac{a}{\sqrt{2}}$$: Tập hợp các điểm $$M$$ là tập rỗng.
- Nếu $$k = \dfrac{a}{\sqrt{2}}$$: Tập hợp các điểm $$M$$ chỉ gồm một điểm $$O$$.
- Nếu $$k > \dfrac{a}{\sqrt{2}}$$: Tập hợp các điểm $$M$$ là đường tròn tâm $$O$$, bán kính $$\dfrac{\sqrt{2k^2 - a^2}}{2}$$.

## Bài tập

1. Chứng minh rằng trong một tam giác, ứng với cạnh lớn hơn là trung tuyến nhỏ hơn. Phát biểu và giải bài toán tương tự đối với đường cao hay đường phân giác trong.
2. Cho $$\triangle ABC$$ với diện tích $$S$$. Chứng minh rằng:
   a) $$2(m_a + m_b + m_c) > a + b + c$$;
   b) $$a^2 + b^2 + c^2 \ge (a - b)^2 + (b - c)^2 + (c - a)^2 + 4\sqrt{3}S$$;
   c) $$m_a^2 + m_b^2 + m_c^2 \ge (m_a - m_b)^2 + (m_b - m_c)^2 + (m_c - m_a)^2 \ge 3\sqrt{3}S$$.
3. Cho hình bình hành $$ABCD$$. Chứng minh hệ thức $$AC^2 + BD^2 = 2(AB^2 + AC^2)$$ *(nhắc lại: $$2(AB^2 + AD^2)$$)* và mở rộng cho tứ giác tùy ý.
4. Trong mặt phẳng cho hai điểm $$A, B$$ cố định và điểm $$M$$ chuyển động sao cho $$\lvert MA^2 - MB^2 \rvert = k^2$$. Chứng minh tập hợp các điểm $$M$$ là hai đường thẳng vuông góc với $$AB$$.
5. Cho tứ giác $$ABCD$$. Tìm điểm $$M$$ trong mặt phẳng chứa tứ giác sao cho:
   a) $$MA + MB + MC + MD$$ đạt giá trị nhỏ nhất;
   b) $$MA^2 + MB^2 + MC^2 + MD^2$$ đạt giá trị nhỏ nhất.
