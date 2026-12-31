---
layout: ttt_article
title: "Trận đấu thứ hai trăm hai mươi tư — Kết quả Trận đấu thứ hai trăm hai mươi hai"
issue: "277"
month: 3
year: 2026
lang: vi
section: "Thách đấu"
author: "Võ Quốc Bá Cẩn (Trường Archimedes Academy Yên Hòa, Hà Nội)"
pages: "21"
order: 21
permalink: /ttt/277/21-thach-dau-tran-dau-224/
---

### TRẬN ĐẤU THỨ HAI TRĂM HAI MƯƠI TƯ

**Người thách đấu:** Võ Quốc Bá Cẩn *(Trường Archimedes Academy Yên Hòa, Hà Nội)*.

**Bài toán thách đấu:** Cho tập $$A$$ có các phần tử là số thực thỏa mãn:

i) $$2 \in A$$.

ii) Với mọi $$x \in A$$ mà $$x \ne 0$$ và $$x \ne 1$$ thì $$\dfrac{x + 1}{x} \in A$$ và $$\dfrac{2x - 1}{x - 1} \in A$$.

Hỏi số $$\dfrac{2026}{2025}$$ có thuộc tập $$A$$ hay không?

### Kết quả: TRẬN ĐẤU THỨ HAI TRĂM HAI MƯƠI HAI *(TTT2 số 275)*

**Đề bài.** Xét dãy các số nguyên tố $$a_1, a_2, \ldots$$ thỏa mãn $$a_1 = 7$$ và $$a_{n + 1}$$ là ước nguyên tố lớn nhất của số $$6a_1a_2 \cdots a_n + 1$$ với mọi $$n$$ nguyên dương. Chứng minh rằng $$a_n \ne 11$$ với mọi $$n$$ nguyên dương.

**Lời giải.** Dễ thấy $$a_1, a_2, \ldots$$ lẻ.

Giả sử tồn tại số nguyên dương $$n$$ sao cho $$a_n = 11$$, khi đó $$n > 1$$ và

$$
6a_1a_2 \cdots a_{n - 1} + 1 = 2^x 3^y 5^z 7^t 11^u
$$

với $$x, y, z, t, u$$ là các số tự nhiên, đồng thời $$u > 0$$.

Vì $$6a_1a_2 \cdots a_{n - 1} + 1$$ không chia hết cho $$2, 3, 7$$ nên $$x = y = t = 0$$, như vậy ta có

$$
6a_1a_2 \cdots a_{n - 1} + 1 = 5^z 11^u. \quad (1)
$$

Từ đây suy ra $$5^z 11^u \equiv 1 \pmod{7}$$ hay $$5^z 4^u \equiv 1 \pmod{7}$$.

Ta có bảng đồng dư $$\bmod 7$$ như sau

| Dạng của $$z$$ | $$6k$$ | $$6k + 1$$ | $$6k + 2$$ | $$6k + 3$$ | $$6k + 4$$ | $$6k + 5$$ |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| $$5^z \pmod{7}$$ | $$1$$ | $$5$$ | $$4$$ | $$6$$ | $$2$$ | $$3$$ |

| Dạng của $$u$$ | $$3t$$ | $$3t + 1$$ | $$3t + 2$$ |
| --- | :---: | :---: | :---: |
| $$4^u \pmod{7}$$ | $$1$$ | $$4$$ | $$2$$ |

Dựa vào hai bảng trên, ta thấy để $$5^z 4^u \equiv 1 \pmod{7}$$, thì một trong các trường hợp sau phải được thỏa mãn:

- $$z = 6k$$ ($$k \in \mathbb{N}$$), $$u = 3t$$ ($$t \in \mathbb{N}^*$$).
- $$z = 6k + 2$$ ($$k \in \mathbb{N}$$), $$u = 3t + 2$$ ($$t \in \mathbb{N}$$).
- $$z = 6k + 4$$ ($$k \in \mathbb{N}$$), $$u = 3t + 1$$ ($$t \in \mathbb{N}$$).

Trong mọi trường hợp, ta đều có $$z$$ chẵn. Đặt $$z = 2\ell$$ với $$\ell \in \mathbb{N}$$.

Vì $$6a_1a_2 \cdots a_{n - 1} + 1 \equiv 1 \pmod{3}$$ và $$5^{2\ell} \equiv (-1)^{2\ell} \equiv 1 \pmod{3}$$ nên từ $$(1)$$, ta suy ra $$11^u \equiv 1 \pmod{3}$$.

Nếu $$u$$ là số lẻ, thì $$11^u \equiv (-1)^u \equiv -1 \pmod{3}$$, mâu thuẫn. Do đó $$u$$ là số chẵn, tức $$u = 2w$$ với $$w \in \mathbb{N}^*$$. Lúc này, ta có

$$
5^z 11^u = 5^{2\ell} 11^{2w} \equiv 1^{2\ell}(-1)^{2w} \equiv 1 \pmod{4}.
$$

Do đó, kết hợp với $$(1)$$, ta suy ra $$6a_1a_2 \cdots a_{n - 1}$$ chia hết cho $$4$$, tức trong các số $$a_1, a_2, \ldots, a_{n - 1}$$ phải có ít nhất một số là $$2$$, mâu thuẫn.

Như vậy $$a_n \ne 11$$ với mọi $$n$$ nguyên dương.

**Nhận xét.** Bài toán này tương đối khó, chỉ có hai bạn tham gia giải, trong đó có một lời giải sai. Chúc mừng bạn *Nguyễn Mạnh Đạt*, 9C, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng** đã có lời giải đúng cho bài toán này.

**VÕ QUỐC BÁ CẨN**
