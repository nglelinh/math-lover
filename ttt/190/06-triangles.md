---
layout: ttt_article
title: "Triangles & Kết quả Problem 1(187)"
slug: "06-triangles"
section: "Giải toán học Anh"
author: "Trịnh Hoài Dương, Hoàng Anh Quân, Đỗ Đức Thành"
issue: 190
month: 12
year: 2018
magazine_pages: "6–7"
lang: vi
permalink: /ttt/190/06-triangles/
---

*TRỊNH HOÀI DƯƠNG — GV. THCS Giảng Võ, Ba Đình, Hà Nội*
*HOÀNG ANH QUÂN — Cử nhân tài năng toán, Đại học KHTN Hà Nội*

## Keyword

| English | Tiếng Việt |
| :--- | :--- |
| Vertex | *đỉnh* |
| Angle | *góc* |
| Side | *cạnh* |
| Base | *cạnh đáy* |
| Vertical angle | *góc không kề đáy* |
| Base angle | *góc kề đáy* |
| Exterior angle | *góc ngoài* |
| Interior angle | *góc trong* |

## Classification of triangles

<figure class="ttt-figure"><img src="/public/ttt/190/figures/p06-fig1.svg" alt="Classification of triangles with respect to sides: scalene, isosceles, equilateral"><figcaption>Classification of triangles with respect to sides.</figcaption></figure>

<figure class="ttt-figure"><img src="/public/ttt/190/figures/p06-fig2.svg" alt="Classification of triangles with respect to angles: acute-angled, obtuse-angled, right triangle"><figcaption>Classification of triangles with respect to angles.</figcaption></figure>

## Properties

1) The sum of all the interior angles of a triangle is $$180^\circ$$.
2) An exterior angle of a triangle is equal to the sum of the interior opposite angles.
3) A triangle with two equal sides is an isosceles triangle.
4) The base angles of an isosceles triangle are equal.
5) The angles of an equilateral triangle are all equal and each of them is $$60^\circ$$.

**Examples.** Given a triangle $$ABC$$ with $$\angle A = 30^\circ$$, $$\angle B = x^\circ$$, $$\angle C = 2x^\circ + 30^\circ$$. What is the value of $$x$$?

- A. 10
- B. 20
- C. 30
- D. 40

**Solution.** Since the sum of all the interior angles of a triangle is $$180^\circ$$, we have $$180^\circ = 30^\circ + x^\circ + (2x^\circ + 30^\circ)$$. Hence $$x = 40$$.

## Homework

**Problem 1.** Given a triangle $$ABC$$ with $$AB = 5\text{ cm}$$, $$BC = 6\text{ cm}$$, $$AC = 7\text{ cm}$$. Which of the following statements is true?

- A. $$ABC$$ is an isosceles triangle.
- B. $$ABC$$ is an equilateral triangle
- C. $$ABC$$ is a scalene triangle.
- D. None of the above statements is true.

**Problem 2.** Given a triangle $$ABC$$ with $$\frac{\angle A}{2} = \frac{\angle B}{3}$$ and $$\angle C - \angle B = 60^\circ$$. Find $$\angle A$$.

**Problem 3.** Given a triangle $$ABC$$ with $$\angle B - \angle C = 30^\circ$$, the angle bisector of $$\angle A$$ intersects $$BC$$ at $$D$$. Compute $$\angle ADC$$, $$\angle ADB$$.

*Các bạn hãy viết lời giải 3 bài toán trên bằng tiếng Anh và gửi về tòa soạn nhé!*

## Kết quả Problem 1(187)

Firstly,

$$\begin{cases} 2^{b+1} \text{ is even} \\ 3^c \text{ is odd} \end{cases}$$

$$\Rightarrow a^2 \text{ is odd} \Rightarrow a^2 \equiv 1 \pmod{4}.$$

Secondly, $$2^{b+1} \equiv 0 \pmod{4}$$

$$\Rightarrow 3^c \equiv 1 \pmod{4}.$$

$$\Rightarrow (-1)^c \equiv 1 \pmod{4} \Rightarrow c \text{ is even.}$$

By setting $$c = 2k$$, where $$k \in \mathbb{N}$$, we have:

$$2^{b+1} = 3^{2k} - a^2 = (3^k - a)(3^k + a).$$

Therefore, $$3^k - a$$ and $$3^k + a$$ are both powers of 2. Since $$a$$ is odd, both of these terms are even, so none of these terms are 1. Hence, we can let $$s, t$$ ($$s < t$$) be positive integers such that:

$$\begin{cases} 3^k - a = 2^s \\ 3^k + a = 2^t \quad (*) \end{cases} \Rightarrow 2a = 2^t - 2^s$$

$$\Rightarrow a = 2^{t-1} - 2^{s-1}.$$

Since $$a$$ is odd

$$\Rightarrow s = 1 \Rightarrow a = 2^{t-1} - 1.$$

Substituting this into (*) yields

$$3^k + 2^{t-1} - 1 = 2^t \Leftrightarrow 3^k - 1 = 2^t - 2^{t-1}.$$

$$\Leftrightarrow 3^k - 1 = 2^{t-1}. \quad (**)$$

If $$t = 1$$, then $$3^k = 2$$, there does not exist any integer solutions.

If $$t = 2$$, then $$k = 1, c = 2$$

$$\Rightarrow a = 2^{t-1} - 1 = 2^{2-1} - 1 = 1.$$

Therefore, $$1 + 2^{b+1} = 3^2 \Rightarrow b = 2$$.

Consequently, $$(1, 2, 2)$$ is one required triple.

Otherwise, $$t > 2$$, implying $$4 \mid 2^{t-1}$$

$$\Rightarrow 3^k \equiv 1 \pmod{4}$$

$$\Rightarrow (-1)^k \equiv 1 \pmod{4}.$$

Hence, $$k$$ is even. Setting $$k = 2m$$ where $$m \in \mathbb{N}$$, from (**) we have:

$$(3^m - 1)(3^m + 1) = 2^{t-1}.$$

From this, we have that both $$3^m - 1$$ and $$3^m + 1$$ are powers of 2, and are consecutive even integers. This is only possible when the smaller integer is 2 and the larger integer is 4. Therefore, $$3^m - 1 = 2$$, implying $$m = 1, k = 2m = 2$$ and $$c = 2k = 4$$. Therefore, $$3^2 - 1 = 2^{t-1} = a + 1$$, or equivalently, $$a = 7$$.

Finally, $$7^2 + 2^{b+1} = 3^4$$, implying $$b = 4$$.

Therefore, $$(7, 4, 4)$$ is also one required triple.

Conclusion: There are 2 triples: $$(1, 2, 2)$$ and $$(7, 4, 4)$$.

**Nhận xét.** Các bạn sau có lời giải viết bằng tiếng Anh tốt, trình bày tỉ mỉ, chi tiết được thưởng kì này: *Lương Tùng Lâm*, 9H, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Lê Ngọc Tùng*, 9A, THCS Nguyễn Trực, Thanh Oai, **Hà Nội**; *Lê Hải Phong*, 9B, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**.

<p class="ttt-author">ĐỖ ĐỨC THÀNH</p>
