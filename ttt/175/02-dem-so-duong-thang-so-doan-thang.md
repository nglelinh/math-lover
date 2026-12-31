---
layout: ttt_article
title: "Đếm số đường thẳng, số đoạn thẳng"
slug: "dem-so-duong-thang-so-doan-thang"
issue: "175"
order: 20
pages: "2"
section: "Dành cho học sinh lớp 6 & 7"
author: "Nguyễn Đức Tấn"
lang: vi
permalink: /ttt/175/dem-so-duong-thang-so-doan-thang/
---

*NGUYỄN ĐỨC TẤN (TP. Hồ Chí Minh)*

## A. Kiến thức cần nhớ

**1.** Có một và chỉ một đường thẳng đi qua hai điểm cho trước $$A$$ và $$B$$.

**2.** Đoạn thẳng $$AB$$ là hình gồm điểm $$A$$, điểm $$B$$ và tất cả các điểm nằm giữa $$A$$ và $$B$$.

**3.** Nếu ba điểm $$A, B, C$$ không thẳng hàng thì có 3 đường thẳng đi qua các cặp điểm là $$A, B$$; $$B, C$$ và $$C, A$$ và có 3 đoạn thẳng là $$AB, BC, CA$$.

**4.** Nếu ba điểm $$A, B, C$$ thẳng hàng thì có duy nhất 1 đường thẳng đi qua $$A, B, C$$ và có 3 đoạn thẳng là $$AB, BC, CA$$.

## B. Các bài toán

**Bài 1.** Cho 50 điểm trong đó không có 3 điểm nào thẳng hàng. Cứ qua hai điểm ta vẽ được một đường thẳng. Hỏi có tất cả bao nhiêu đường thẳng?

*Lời giải.* Chọn 1 điểm bất kì. Qua điểm đó và từng điểm trong 49 điểm còn lại, vẽ được 49 đường thẳng.

Có 50 điểm nên có $$49 \cdot 50 = 2450$$ (đường thẳng). Tuy nhiên mỗi đường thẳng đã được tính 2 lần. Do đó số đường thẳng có là: $$2450 : 2 = 1225$$ (đường thẳng).

**Chú ý.** Từ bài toán trên, ta rút ra được: Nếu có $$n$$ điểm trong đó không có 3 điểm nào thẳng hàng thì số đường thẳng có là $$n(n - 1) : 2$$.

**Bài 2.** Cho 50 điểm trong đó có đúng 5 điểm thẳng hàng, ngoài ra không có 3 điểm nào thẳng hàng. Cứ qua 2 điểm ta vẽ 1 đường thẳng. Hỏi có tất cả bao nhiêu đường thẳng?

*Lời giải.* Giả sử không có 3 điểm nào thẳng hàng. Từ bài toán 1, ta có số đường thẳng là 1225 đường thẳng. Có 5 điểm, không có 3 điểm nào thẳng hàng thì số đường thẳng vẽ được qua các cặp điểm là $$5 \cdot 4 : 2 = 10$$, số đường thẳng bị giảm đi $$10 - 1 = 9$$.

Do đó số đường thẳng có là:

$$1225 - 9 = 1216 \text{ (đường thẳng)}.$$

**Chú ý.** Từ bài toán trên, ta rút ra được: Nếu có $$n$$ điểm, trong đó có đúng $$m$$ điểm thẳng hàng, ngoài ra không có 3 điểm nào thẳng hàng thì số đường thẳng có là: $$n(n - 1) : 2 - m(m - 1) : 2 + 1$$ ($$m, n \in \mathbb{N}$$; $$m < n$$).

**Bài 3.** Cho $$n$$ điểm, trong đó không có 3 điểm nào thẳng hàng. Cứ qua 2 điểm ta vẽ được 1 đường thẳng. Số đường thẳng vẽ được là 435. Tìm $$n$$.

*Lời giải.* Ta có $$n(n - 1) : 2 = 435$$.

$$\Rightarrow n(n - 1) = 30 \cdot 29$$

$$\Rightarrow n = 30.$$

Vậy $$n = 30$$.

**Bài 4.** Cho 50 điểm, trong đó có đúng $$m$$ điểm thẳng hàng, ngoài ra không có 3 điểm nào thẳng hàng. Cứ qua 2 điểm ta vẽ một đường thẳng. Số đường thẳng vẽ được là 1216 đường thẳng. Tìm $$m$$.

*Lời giải.* Từ phần chú ý của bài toán 2, với $$n = 50$$ ta có $$50 \cdot 49 : 2 - m(m - 1) : 2 + 1 = 1216$$.

$$\Rightarrow 1225 - m(m - 1) : 2 + 1 = 1216.$$

$$\Rightarrow m(m - 1) = 5 \cdot 4 \Rightarrow m = 5.$$

Vậy $$m = 5$$.

## Bài tập tự luyện

**1.** Cho 2015 điểm, trong đó có đúng 100 điểm thẳng hàng, ngoài ra không còn 3 điểm nào thẳng hàng. Cứ qua 2 điểm ta vẽ 1 đường thẳng. Hỏi tất cả có bao nhiêu đường thẳng?

**2.** Cho $$n$$ điểm, trong đó có đúng 5 điểm thẳng hàng, ngoài ra không còn 3 điểm nào thẳng hàng. Cứ qua 2 điểm vẽ được 1 đường thẳng. Số đường thẳng vẽ được là 1216. Tìm $$n$$.
