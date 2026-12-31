---
layout: ttt_article
title: "Compa vui... tính — Tồn tại hay không?"
issue: "276"
section: "Compa vui... tính"
author: "Trần Thanh Hưng (Trường THCS Võ Trứ, Tuy An Bắc, Đắk Lắk) & Quang Anh"
pages: "15"
order: 150
month: 2
year: 2026
lang: vi
permalink: /ttt/276/15-compa-vui-tinh-ton-tai-hay-khong/
---

## Kì này: TỒN TẠI HAY KHÔNG?

**Bài toán.** Có hay không năm hình vuông với các cạnh lần lượt là năm số tự nhiên liên tiếp mà khi ghép hoặc cắt ghép chúng (không bỏ mảnh nào và không chồng lên nhau) sẽ được một hình vuông có cạnh là số tự nhiên?

**TRẦN THANH HƯNG** *(Trường THCS Võ Trứ, Tuy An Bắc, Đắk Lắk)*

## Kết quả (TTT2 số 274): CÁC SỐ TỰ NHIÊN CÓ TẬN CÙNG LÀ 2026

**Lời giải.** Vì $$2026$$ không chia hết cho $$2023$$ nên các số tự nhiên có bốn chữ số tận cùng là $$2026$$ mà chia hết cho $$2023$$ thì phải có nhiều hơn bốn chữ số hay các số này có dạng $$10000k + 2026$$ (với $$k \in \mathbb{N}^*$$).

Theo bài toán, ta chỉ cần tìm số nguyên dương $$k$$ nhỏ nhất sao cho $$10000k + 2026$$ chia hết cho $$2023$$.

Biến đổi ta được $$1908k + 3 \vdots 2023$$ nên $$1908k + 3 = 2023m$$ (với $$m \in \mathbb{N}^*$$).

Suy ra $$k = \dfrac{2023m - 3}{1908} = m + \dfrac{115m - 3}{1908}$$.

Từ đây lại có $$115m - 3 = 1908n$$ (với $$n \in \mathbb{N}^*$$).

Suy ra $$m = \dfrac{1908n + 3}{115} = 16n + \dfrac{68n + 3}{115}$$.

Lại có $$68n + 3 = 115p$$ (với $$p \in \mathbb{N}^*$$).

Suy ra $$n = \dfrac{115p - 3}{68} = p + \dfrac{47p - 3}{68}$$.

Lại có $$47p - 3 = 68q$$ (với $$q \in \mathbb{N}^*$$).

Suy ra $$p = \dfrac{68q + 3}{47} = q + \dfrac{21q + 3}{47}$$.

Lại có $$21q + 3 = 47r$$ (với $$r \in \mathbb{N}^*$$).

Suy ra $$q = \dfrac{47r - 3}{21} = 2r + \dfrac{5r - 3}{21}$$.

Lại có $$5r - 3 = 21s$$ (với $$s \in \mathbb{N}^*$$).

Suy ra $$r = \dfrac{21s + 3}{5} = 4s + \dfrac{s + 3}{5}$$.

Lại có $$s + 3 = 5t$$ (với $$t \in \mathbb{N}^*$$).

Tới đây ta thấy với mỗi số nguyên dương $$t$$ thì luôn tìm được số nguyên dương $$s$$ tương ứng. Do $$A$$ nhỏ nhất nên $$t$$ nhỏ nhất, suy ra $$t = 1$$.

Tìm ngược lại, ta lần lượt được $$s = 2$$, $$r = 9$$, $$q = 20$$, $$p = 29$$, $$n = 49$$, $$m = 813$$, $$k = 862$$.

Thử lại, ta thấy $$8622026 = 2023 \cdot 4262$$ (thỏa mãn). Vậy số nhỏ nhất cần tìm là $$8622026$$.

**Nhận xét.** Các bạn sau có lời giải đúng: *Đỗ Đức Thiện*, 7A1, THCS Quán Hành, Nghi Lộc; *Vương Thị Hải Châu*, *Thái Thu Hà*, 9C, THCS Bạch Liêu, Yên Thành, **Nghệ An**; *Hoàng Thanh Nhàn*, *Phan Thị Phương Thảo*, 7A, THCS Bình Thịnh, Đức Thịnh, **Hà Tĩnh**.

*QUANG ANH*
