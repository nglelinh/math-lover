---
layout: ttt_article
title: "Relationships within triangles"
slug: "06-relationships-within-triangles"
issue: "195"
month: 5
year: 2019
order: 50
pages: "6–7"
magazine_pages: "6–7"
section: "Giải toán học Anh"
author: "Trịnh Hoài Dương (GV. THCS Giảng Võ, Ba Đình, Hà Nội), Hoàng Anh Quân (Cử nhân tài năng toán, Đại học KHTN Hà Nội), Đỗ Đức Thành"
lang: vi
permalink: /ttt/195/06-relationships-within-triangles/
---

## 1. Key words

| English | Tiếng Việt |
| --- | --- |
| Median | Đường trung tuyến |
| Altitude | Đường cao |
| Perpendicular bisector | Đường trung trực |
| Internal angle bisector | Đường phân giác trong |
| External angle bisector | Đường phân giác ngoài |
| Concurrent (adj) | Đồng quy |
| Concurrency (n) | Sự đồng quy |
| Centroid | Trọng tâm |
| Orthocenter | Trực tâm |
| Circumcenter | Tâm đường tròn ngoại tiếp |
| Incenter | Tâm đường tròn nội tiếp |
| Excenter | Tâm đường tròn bàng tiếp |

## 2. Properties

| Lines of a triangle | Point of concurrency |
| --- | --- |
| 3 medians | Centroid |
| 3 altitudes | Orthocenter |
| 3 perpendicular bisectors | Circumcenter |
| 3 internal angle bisectors | Incenter |
| 1 internal angle bisector and 2 external angle bisectors | Excenter |

1) The centroid divides each of the medians in the ratio $$2:1$$.

2) The longer segment connects the centroid to the vertex and the other connects the centroid to the opposite midpoint of the triangle.

3) The incenter and excenter are equidistant to all sides of a triangle.

4) The circumcenter is equidistant to all vertices of a triangle.

5) If a point is on the bisector of an angle, then it is equidistant from the two sides of the angle.

6) *(Triangle inequality)* For any triangle, the sum of the lengths of any two sides must be greater than the length of the remaining side.

7) *(Relate side length and angle measure)* If one side of a triangle is longer than another side, then the angle opposite the longer side is larger than the angle opposite the shorter side.

The converse is also true: If one angle of a triangle is larger than another angle, then the side opposite the larger angle is longer than the side opposite the smaller angle.

## 3. Homework

**Problem 1.** A committee has decided to build a park in Deer County. The committee agreed that the park should be equidistant from the three largest cities in the county, which are labeled $$X, Y, Z$$ in the diagram. Explain why this may not be the best place to build the park. Use a sketch to support your answer.

<figure class="ttt-figure"><img src="/public/ttt/195/figures/06-relationships-within-triangles-fig1.svg" alt="Bản đồ Deer County với ba thành phố X, Y, Z tạo thành tam giác tù và các hạt lân cận"><figcaption>Problem 1: Map of Deer County showing cities \(X, Y, Z\).</figcaption></figure>

**Problem 2.** Given an isosceles triangle $$ABC$$. Denote by $$H$$ the feet of the altitude from $$A$$. Let $$O$$ be the intersection of the line $$AH$$ and the perpendicular bisector of $$AC$$. Let $$E; F$$ be any two points lying on the sides $$AB; AC$$, respectively, such that $$AE = CF$$.

a) Prove that the point $$O$$ is the circumcenter of the triangle $$ABC$$.

b) Prove that $$\angle OCF = \frac{1}{2}\angle BAC$$ and $$\triangle OAE = \triangle OCF$$.

c) Let $$ABC$$ be an arbitrary acute triangle. Denote by $$Ax$$ the angle bisector of angle $$BAC$$ and let $$d$$ be the perpendicular bisector of the segment $$AC$$; denote by $$O$$ the intersection of $$Ax$$ and $$d$$. Let $$M$$ and $$N$$ be points on segments $$AB$$ and $$AC$$ such that $$AM = CN$$. Prove that the line $$MN$$ contains the point $$O$$.

*Các bạn hãy viết lời giải bài toán trên bằng tiếng Anh và gửi về tòa soạn nhé!*

## Kết quả (TTT2 số 192+193): Congruent Triangles

**Problem 1.**

<figure class="ttt-figure"><img src="/public/ttt/195/figures/06-relationships-within-triangles-fig2.svg" alt="Tam giác cân ABC với các trung điểm E, D, giao điểm I và hai điểm N, M thẳng hàng với A"><figcaption>Problem 1: Isosceles triangle \(ABC\) with midpoints \(E, D\) and collinear points \(N, A, M\).</figcaption></figure>

a) From the information provided in the question, it is evident that $$AE = EB = AD = DC$$.

Considering triangle $$BDC$$ and $$CEB$$, we have:

$$\begin{cases} DC = BE \\ \angle DCB = \angle EBC \\ BC \text{ in common} \end{cases}$$

$$\Rightarrow \triangle BDC = \triangle CEB \text{ (S.A.S)}.$$

Thus, $$BD = CE$$.

b) Considering two triangles $$ABD$$ and $$ACE$$, we have

$$\begin{cases} AD = AE \\ BD = CE \\ AB = AC \end{cases} \Rightarrow \triangle ABD = \triangle ACE \text{ (S.S.S)}.$$

So, $$\angle ABD = \angle ACE \Rightarrow \angle IBC = \angle ICB$$ (As $$\angle ABC = \angle ACB$$).

Thus, triangle $$IBC$$ is an isosceles triangle, it implies that $$IB = IC$$.

Considering two triangles $$AIB$$ and $$AIC$$, we have

$$\begin{cases} AB = AC \\ IB = IC \\ \text{common side } AI \end{cases}$$

$$\Rightarrow \triangle AIB = \triangle AIC \text{ (S.S.S)} \Rightarrow \angle BAI = \angle CAI.$$

As a result, $$AI$$ is the bisector of angle $$BAC$$.

c) Considering two triangles $$AEN$$ and $$BEC$$, we have:

$$\begin{cases} EN = EC \\ \angle NEA = \angle CEB \\ EA = EB \end{cases}$$

$$\Rightarrow \triangle AEN = \triangle BEC \text{ (S.A.S)} \Rightarrow \begin{cases} \angle NAE = \angle CBE \\ AN = BC. \end{cases}$$

It implies that $$AN$$ is parallel to $$BC$$ as they are alternate interior angles.

Similarly, it is straightforward to prove that $$AM$$ is parallel to $$BC$$ and $$AM = BC$$.

Hence, $$AM = AN$$ and $$A, M, N$$ are collinear.

Consequently, $$A$$ is the midpoint of $$MN$$.

**Nhận xét.** Các bạn sau đã đưa ra lời giải và đáp số chính xác nên được thưởng kì này: *Dương Thu Hằng*, 7C, THCS Hùng Vương, TX. Phú Thọ, **Phú Thọ**; *Nguyễn Thị Hoài An*, 7B, THCS Đặng Thanh Mai, TP. Vinh; *Lê Thiệp Sang*, 7C, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Lê Minh Trí*, 8A1, THCS Phường Bình Định, TX. An Nhơn, **Bình Định**; *Trần Gia Huy*, 7C, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**.

*Đỗ Đức Thành*
