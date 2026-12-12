---
layout: ttt_article
title: "Sử dụng nguyên lí Dirichlet để giải bài toán chia hết lớp 6 và 7"
slug: "02-nguyen-li-dirichlet-chia-het"
section: "Dành cho học sinh lớp 6 & 7"
author: "Tạ Minh Hiếu (GV. THCS Yên Lạc, Yên Lạc, Vĩnh Phúc)"
issue: 152
month: 10
year: 2015
magazine_pages: "2"
lang: vi
permalink: /ttt/152/02-nguyen-li-dirichlet-chia-het/
---

## Nguyên lí Dirichlet

- Nếu nhốt $$7$$ con thỏ vào $$3$$ cái lồng thì tồn tại ít nhất một cái lồng chứa ít nhất ba con thỏ.
- Nếu để $$m$$ đồ vật vào $$n$$ ngăn kéo ($$m > n$$) thì tồn tại ít nhất một ngăn kéo chứa ít nhất hai đồ vật.

## Một số ví dụ minh họa

**Ví dụ 1.** Cho $$112$$ số tự nhiên khác nhau đều có ba chữ số. Chứng minh rằng tồn tại hai số có hiệu là một số có ba chữ số giống nhau.

**Lời giải.** Lấy $$112$$ số tự nhiên khác nhau đã cho chia cho $$111$$ ta được $$112$$ số dư. Mà một số tự nhiên bất kì khi chia cho $$111$$ có $$111$$ khả năng dư là $$0, 1, 2, \dots, 110$$. Do đó theo nguyên lí Dirichlet thì tồn tại hai số cùng số dư khi chia cho $$111$$. Hiệu của chúng là một số chia hết cho $$111$$. Suy ra đpcm.

**Chú ý.** *Trong bài toán trên thì số đồ vật là $$112$$ số dư và số ngăn kéo là $$111$$ khả năng dư.*

**Ví dụ 2.** Chứng minh rằng tồn tại một bội số của $$2013$$ gồm toàn các chữ số $$1$$.

**Lời giải.** Xét $$2014$$ số $$1, 11, 111, \dots, \underbrace{111\dots1}_{2014}$$.

Lấy $$2014$$ số đó chia cho $$2013$$ ta được $$2014$$ số dư. Mà một số tự nhiên bất kì khi chia cho $$2013$$ chỉ có $$2013$$ khả năng dư là $$0, 1, 2, \dots, 2012$$. Do đó theo nguyên lí Dirichlet thì tồn tại hai số cùng số dư khi chia cho $$2013$$. Giả sử hai số đó là $$\underbrace{111\dots1}_{m}$$ và $$\underbrace{111\dots1}_{n}$$ ($$1 \le n < m \le 2014$$).

Hiệu của hai số đó bằng

$$\underbrace{111\dots1}_{m-n}\underbrace{00\dots0}_{n} = \underbrace{111\dots1}_{m-n} \cdot 10^n$$

chia hết cho $$2013$$.

Mà $$(10^n, 2013) = 1$$ nên $$\underbrace{111\dots1}_{m-n} \vdots 2013$$.

**Ví dụ 3.** Cho $$1008$$ số nguyên dương không vượt quá $$2014$$. Chứng minh rằng:

a) Mỗi số đều viết được dưới dạng $$a = 2^k b$$ ($$k, b \in \mathbb{N}$$, $$b$$ là số lẻ, quy ước $$2^0 = 1$$). Xác định khoảng giá trị của $$k$$ và $$b$$ để viết được mọi số lẻ nhỏ hơn $$2014$$.

b) Tồn tại hai số trong $$1008$$ số trên mà một số chia hết cho số kia.

**Lời giải.** a) Mỗi số nguyên dương nhỏ hơn $$2014$$ đều viết được dưới dạng $$a = 2^k b$$ với $$k \in \{0; 1; 2; \dots; 10\}$$, $$b \in \{1; 2; \dots; 2013\}$$.

b) Có $$1008$$ số, mà số lẻ $$b$$ chỉ có thể nhận nhiều nhất $$1007$$ giá trị từ $$1$$ đến $$2013$$. Do đó theo nguyên lí Dirichlet tồn tại hai số cùng có giá trị $$b$$ bằng nhau. Chẳng hạn $$a_i = 2^m \cdot b$$ và $$a_j = 2^n \cdot b$$ ($$m \ge n$$), khi đó $$a_i \vdots a_j$$.

**Ví dụ 4.** Có thể tìm được số có dạng $$201420142014\dots2014000\dots000$$ chia hết cho $$2015$$ hay không?

**Lời giải.** Xét $$2016$$ số hạng sau $$2014, 20142014, 201420142014, \dots, \underbrace{2014\dots2014}_{2016 \text{ lần } 2014}$$. Chia các số trên cho $$2015$$ ta được $$2016$$ số dư. Mà một số tự nhiên bất kì khi chia cho $$2015$$ có $$2015$$ khả năng dư là $$0, 1, 2, \dots, 2014$$. Do đó theo nguyên lí Dirichlet thì tồn tại hai số cùng số dư khi chia cho $$2015$$. Hiệu của chúng có dạng $$201420142014\dots2014000\dots000$$ chia hết cho $$2015$$.

**Ví dụ 5.** Chứng minh rằng tồn tại số tự nhiên $$k$$ sao cho $$13^k$$ tận cùng bằng $$001$$.

**Lời giải.** Xét $$1001$$ số $$13, 13^2, 13^3, \dots, 13^{1001}$$. Lấy các số trên chia cho $$1000$$ ta được $$1001$$ số dư. Mà một số tự nhiên bất kì khi chia cho $$1000$$ chỉ có $$1000$$ khả năng dư là $$0, 1, 2, \dots, 999$$. Do đó theo nguyên lí Dirichlet thì tồn tại hai số cùng số dư khi chia cho $$1000$$. Giả sử hai số đó là $$13^m$$ và $$13^n$$ ($$1 \le n < m \le 1001$$). Do đó $$13^m - 13^n = 13^n(13^{m-n} - 1) \vdots 1000$$. Mặt khác $$(13^n, 1000) = 1$$ nên $$13^{m-n} - 1 \vdots 1000$$. Vậy $$13^{m-n}$$ có tận cùng là $$001$$.

## Bài tập vận dụng

**Bài 1.** Phải lấy ít nhất bao nhiêu số tự nhiên để chắc chắn tồn tại hai số trong đó mà hiệu của chúng chia hết cho $$17$$?

**Bài 2.** Chứng minh rằng tồn tại một bội của $$1001$$ gồm toàn các chữ số $$4$$.

**Bài 3.** Cho $$2016$$ số tự nhiên bất kì. Chứng minh rằng trong các số đó tồn tại hai số có hiệu chia hết cho $$2015$$.

**Bài 4.** Cho $$100$$ số tự nhiên lẻ đầu tiên $$1, 3, 5, 7, \dots, 199$$. Tìm số tự nhiên $$k$$ bé nhất sao cho khi chọn $$k$$ số tùy ý trong $$100$$ số đã cho thì bao giờ cũng tìm được hai số mà số này là bội của số kia.

**Bài 5.** Có tồn tại hay không một số nguyên dương là bội của $$19$$ và có bốn chữ số tận cùng là $$2015$$.
