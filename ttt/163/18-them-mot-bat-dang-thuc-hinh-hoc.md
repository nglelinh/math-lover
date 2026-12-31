---
layout: ttt_article
title: "Thêm một bất đẳng thức hình học"
slug: them-mot-bat-dang-thuc-hinh-hoc
section: "Bạn đọc phát hiện"
author: "Tạ Thập (TP. Hồ Chí Minh)"
issue: 163
month: 10
year: 2016
magazine_pages: "18"
lang: vi
permalink: /ttt/163/them-mot-bat-dang-thuc-hinh-hoc/
---

*Bài viết này chúng tôi xin giới thiệu cùng các bạn thêm một bất đẳng thức hình học. Đây là một bài toán hay và khó và chỉ dùng kiến thức ở THCS để giải.*

**Bài toán 1.** Cho tam giác $$ABC$$ nhọn. Chứng minh rằng $$\cot A + \cot B + \cot C \ge \sqrt{3}$$.

Trước hết ta chứng minh hai bổ đề.

- **Bổ đề 1.** Với $$a, b, c$$ dương thì $$a + b + c \ge \sqrt{3(ab + bc + ca)}$$.

**Chứng minh**

$$\begin{aligned}
a + b + c \ge \sqrt{3(ab + bc + ca)} &\Leftrightarrow (a + b + c)^2 \ge 3(ab + bc + ca) \\
&\Leftrightarrow a^2 + b^2 + c^2 + 2(ab + bc + ca) \ge 3(ab + bc + ca) \\
&\Leftrightarrow a^2 + b^2 + c^2 - ab - bc - ca \ge 0 \\
&\Leftrightarrow (a - b)^2 + (b - c)^2 + (c - a)^2 \ge 0.
\end{aligned}$$

(Bất đẳng thức luôn đúng). Bổ đề được chứng minh.

- **Bổ đề 2.** Nếu tam giác $$ABC$$ nhọn thì $$\cot A \cdot \cot B + \cot B \cdot \cot C + \cot C \cdot \cot A = 1$$.

**Chứng minh**

<figure class="ttt-figure">
  <img src="/public/ttt/163/figures/them-mot-bat-dang-thuc-hinh-hoc-fig1.svg" alt="Tam giác nhọn ABC với ba đường cao AD, BE, CF cắt nhau tại trực tâm H"/>
  <figcaption>Tam giác nhọn \(ABC\) với trực tâm \(H\)</figcaption>
</figure>

Vẽ các đường cao $$AD, BE, CF$$ của tam giác $$ABC$$. Gọi $$H$$ là trực tâm của tam giác.

Ta có $$\widehat{AHF} = \widehat{ABD}$$ (cùng phụ với $$\widehat{HAF}$$).

Do đó

$$\cot A \cdot \cot B = \cot A \cdot \cot \widehat{AHF} = \frac{AF}{CF} \cdot \frac{HF}{AF} = \frac{HF}{CF} = \frac{\dfrac{HF \cdot AB}{2}}{\dfrac{CF \cdot AB}{2}} = \frac{S_{HAB}}{S_{ABC}}.$$

Tương tự

$$\cot B \cdot \cot C = \frac{S_{HBC}}{S_{ABC}}; \qquad \cot C \cdot \cot A = \frac{S_{HCA}}{S_{ABC}}.$$

Suy ra $$\cot A \cdot \cot B + \cot B \cdot \cot C + \cot C \cdot \cot A = 1$$.

Quay lại bài toán ban đầu.

Áp dụng bổ đề 1 ta có

$$\cot A + \cot B + \cot C \ge \sqrt{3(\cot A \cdot \cot B + \cot B \cdot \cot C + \cot C \cdot \cot A)} = \sqrt{3}.$$

Ta còn chứng minh được

$$\cot B + \cot C = \frac{BD}{AD} + \frac{CD}{AD} = \frac{BC}{AD} = \frac{BC^2}{AD \cdot BC} = \frac{BC^2}{2S_{ABC}}.$$

Tương tự

$$\cot C + \cot A = \frac{AC^2}{2S_{ABC}}; \qquad \cot A + \cot B = \frac{AB^2}{2S_{ABC}}.$$

Do đó

$$\cot A + \cot B + \cot C = \frac{AB^2 + AC^2 + BC^2}{4S_{ABC}}.$$

Do đó

$$\frac{AB^2 + AC^2 + BC^2}{4S_{ABC}} \ge \sqrt{3} \Leftrightarrow S_{ABC} \le \frac{\sqrt{3}}{12}(AB^2 + AC^2 + BC^2).$$

*Chúng ta có thêm một bất đẳng thức sau.*

**Bài toán 2.** Cho tam giác $$ABC$$ nhọn. Chứng minh rằng

$$S_{ABC} \le \frac{\sqrt{3}}{12}(AB^2 + AC^2 + BC^2).$$

*Sau đây là bài tập tự luyện*

**Bài tập.** Cho tam giác $$ABC$$ nhọn. Chứng minh rằng:

a) $$\sin\frac{A}{2} \cdot \sin\frac{B}{2} \cdot \sin\frac{C}{2} \le \frac{1}{8}$$;

b) $$\cos A + \cos B + \cos C \le \frac{3}{2}$$;

c) $$\tan A + \tan B + \tan C \ge 3\sqrt{3}$$.
