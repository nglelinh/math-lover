---
layout: ttt_article
title: "Chứng minh một số hệ thức lượng trong tam giác"
slug: "02-chung-minh-mot-so-he-thuc-luong-trong-tam-giac"
issue: "203"
month: 1
year: 2020
order: 20
pages: "2–3"
magazine_pages: "2–3"
section: "Giải toán thế nào?"
author: "Phan Đình Ánh (Trường THCS Thạch Kim, Lộc Hà, Hà Tĩnh)"
lang: vi
permalink: /ttt/203/02-chung-minh-mot-so-he-thuc-luong-trong-tam-giac/
---

*Khi biết độ dài ba cạnh của một tam giác, ta có thể tính được độ dài các đường cao, đường trung tuyến, đường phân giác, diện tích và các góc của tam giác đó. Bài viết dưới đây chúng ta đi xây dựng các công thức trên khi cho tam giác $$ABC$$ là tam giác nhọn có $$BC = a, \; AC = b, \; AB = c$$. Kí hiệu độ dài đường cao $$AH = h_a$$, đường trung tuyến $$AM = m_a$$, đường phân giác $$AD = d_a$$, nửa chu vi là $$p$$.*

## 1. Công thức tính độ dài đường cao

<figure class="ttt-figure"><img src="/public/ttt/203/figures/chung-minh-mot-so-he-thuc-luong-trong-tam-giac-fig1.svg" alt="Tam giác nhọn ABC có đường cao AH = h_a, AB = c, AC = b, BH = x và CH = a - x"><figcaption>Tam giác nhọn \(ABC\) với đường cao \(AH = h_a\).</figcaption></figure>

Vì tam giác $$ABC$$ là tam giác nhọn, $$AH \perp BC$$ nên điểm $$H$$ nằm giữa hai điểm $$B$$ và $$C$$.

Đặt $$BH = x$$, khi đó $$CH = a - x$$.

Áp dụng định lí Pythagoras vào các tam giác $$AHB$$ và $$AHC$$ vuông tại $$H$$ ta có

$$c^2 - x^2 = b^2 - (a - x)^2 \quad (= h_a^2)$$

$$\Leftrightarrow c^2 - x^2 = b^2 - a^2 - x^2 + 2ax \Rightarrow x = \frac{c^2 + a^2 - b^2}{2a}.$$

Khi đó

$$h_a^2 = c^2 - x^2 = c^2 - \left(\frac{c^2 + a^2 - b^2}{2a}\right)^2$$

$$= \left(c - \frac{c^2 + a^2 - b^2}{2a}\right)\left(c + \frac{c^2 + a^2 - b^2}{2a}\right)$$

$$= \frac{b^2 - (a - c)^2}{2a} \cdot \frac{(a + c)^2 - b^2}{2a}$$

$$= \frac{(a + b + c)(b + c - a)(a + c - b)(a + b - c)}{4a^2} = \frac{4p(p - a)(p - b)(p - c)}{a^2}$$

$$\Rightarrow h_a = \frac{2}{a}\sqrt{p(p - a)(p - b)(p - c)}.$$

## 2. Công thức tính độ dài đường trung tuyến

<figure class="ttt-figure"><img src="/public/ttt/203/figures/chung-minh-mot-so-he-thuc-luong-trong-tam-giac-fig2.svg" alt="Tam giác nhọn ABC có đường cao AH = h_a, đường trung tuyến AM = m_a và đoạn HM = x"><figcaption>Tam giác nhọn \(ABC\) với đường cao \(AH = h_a\) và trung tuyến \(AM = m_a\).</figcaption></figure>

Không mất tổng quát giả sử $$AB \le AC$$. Kết hợp với tam giác $$ABC$$ là tam giác nhọn ta có điểm $$H$$ trên đoạn thẳng $$BM$$.

Đặt $$HM = x$$ khi đó $$BH = \dfrac{a}{2} - x; \; CH = \dfrac{a}{2} + x$$.

Áp dụng định lí Pythagoras vào các tam giác $$AHB$$ và $$AHC$$ vuông tại $$H$$ ta có

$$c^2 - \left(\frac{a}{2} - x\right)^2 = b^2 - \left(\frac{a}{2} + x\right)^2 \quad (= h_a^2)$$

$$\Rightarrow x = \frac{b^2 - c^2}{2a} \Rightarrow h_a^2 = c^2 - \left(\frac{a}{2} - \frac{b^2 - c^2}{2a}\right)^2.$$

Do đó

$$m_a^2 = h_a^2 + x^2 = c^2 - \left(\frac{a}{2} - \frac{b^2 - c^2}{2a}\right)^2 + \left(\frac{b^2 - c^2}{2a}\right)^2$$

$$= \frac{b^2 + c^2}{2} - \frac{a^2}{4} \Rightarrow m_a = \sqrt{\frac{b^2 + c^2}{2} - \frac{a^2}{4}}.$$

## 3. Công thức tính độ dài đường phân giác

Trên nửa mặt phẳng bờ $$BC$$ không chứa điểm $$A$$ vẽ tia $$BE$$ ($$E$$ thuộc tia $$AD$$) sao cho $$\widehat{CBE} = \widehat{BAD} = \widehat{CAD}$$, khi đó ta có

$$\triangle ADC \sim \triangle BDE \text{ (g.g)} \Rightarrow BD \cdot DC = AD \cdot DE.$$

$$\triangle ABE \sim \triangle ADC \text{ (g.g)} \Rightarrow AB \cdot AC = AD \cdot AE.$$

<figure class="ttt-figure"><img src="/public/ttt/203/figures/chung-minh-mot-so-he-thuc-luong-trong-tam-giac-fig3.svg" alt="Tam giác ABC có phân giác AD kéo dài đến E sao cho góc CBE bằng góc BAD bằng góc CAD"><figcaption>Xây dựng công thức độ dài đường phân giác \(AD = d_a\).</figcaption></figure>

Suy ra $$AD^2 = AB \cdot AC - BD \cdot DC$$.

Mặt khác $$\dfrac{BD}{AB} = \dfrac{CD}{AC} = \dfrac{BC}{AB + AC} \Rightarrow BD = \dfrac{AB \cdot BC}{AB + AC}; \; CD = \dfrac{AC \cdot BC}{AB + AC}$$.

Do đó

$$AD^2 = bc\left(1 - \frac{a^2}{(b + c)^2}\right) = \frac{bc(a + b + c)(b + c - a)}{(b + c)^2} = \frac{4bcp(p - a)}{(b + c)^2}$$

$$\Rightarrow d_a = \frac{2\sqrt{bcp(p - a)}}{b + c}.$$

## 4. Công thức tính diện tích tam giác

Từ công thức tính độ dài đường cao $$h_a = \dfrac{2}{a}\sqrt{p(p - a)(p - b)(p - c)}$$, suy ra

$$S = \frac{1}{2} h_a \cdot a = \sqrt{p(p - a)(p - b)(p - c)}.$$

Đặc biệt, nếu biết độ dài $$2$$ cạnh và số đo góc xen giữa ta kẻ $$BK \perp AC$$ ($$K \in AC$$) thì ta có

<figure class="ttt-figure"><img src="/public/ttt/203/figures/chung-minh-mot-so-he-thuc-luong-trong-tam-giac-fig4.svg" alt="Tam giác ABC với đường cao BK vuông góc với AC, AB = c và AC = b"><figcaption>Kẻ đường cao \(BK \perp AC\) để tính diện tích theo hai cạnh và góc xen giữa.</figcaption></figure>

$$BK = c \cdot \sin A \Rightarrow S_{ABC} = \frac{1}{2} BK \cdot AC = \frac{1}{2} bc \cdot \sin A.$$

Từ đó

$$S = \frac{1}{2} bc \cdot \sin A = \frac{1}{2} ac \cdot \sin B = \frac{1}{2} ab \cdot \sin C.$$

## 5. Công thức tính tỉ số lượng giác các góc của tam giác

Từ $$x = \dfrac{c^2 + a^2 - b^2}{2a}$$ (xem hình vẽ ở mục 1), áp dụng hệ thức về cạnh và góc trong tam giác vuông $$AHB$$ ta có

$$c \cdot \cos B = x = \frac{c^2 + a^2 - b^2}{2a} \Rightarrow \cos B = \frac{c^2 + a^2 - b^2}{2ac}.$$

Tương tự

$$\cos A = \frac{b^2 + c^2 - a^2}{2bc}; \quad \cos C = \frac{a^2 + b^2 - c^2}{2ab}.$$

Từ đó ta có:

$$a^2 = b^2 + c^2 - 2bc \cdot \cos A; \quad b^2 = a^2 + c^2 - 2ac \cdot \cos B; \quad c^2 = a^2 + b^2 - 2ab \cdot \cos C.$$

Sau khi tính được $$\cos A$$, ta tính $$\sin A, \tan A, \cot A$$ dựa vào các công thức

$$\sin^2 A + \cos^2 A = 1; \quad \tan A = \frac{\sin A}{\cos A}; \quad \cot A = \frac{\cos A}{\sin A}.$$

*Các bạn hãy tìm thêm các cách khác để chứng minh các công thức trên nhé.*
