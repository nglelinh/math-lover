---
layout: ttt_article
title: "Chữ & Chữ số — Kì 31 và Kết quả Kì 30 (TTT2 số 176+177)"
issue: "180-181"
section: "Chữ & Chữ số"
author: "Đông Ba, Việt Hải"
pages: "14"
order: 140
---

## Kì này: KÌ 31

Hãy thay các chữ cái bởi các chữ số. Các chữ khác nhau biểu diễn các chữ số khác nhau. Lời giải cần có lập luận lôgic.

$$\begin{array}{ccccccc} & & & \text{B} & \text{U} & \text{L} & \text{L} \\ & \times & & & \text{B} & \text{U} & \text{S} \\ \hline & \text{S} & \text{O} & \text{U} & \text{N} & \text{D} & \text{S} \end{array}$$

**ĐÔNG BA**

## Kết quả KÌ 30 (TTT2 số 176+177)

$$\begin{array}{cccccc} & & & & \text{G} & \text{O} \\ & \times & & \text{F} & \text{L} & \text{Y} \\ \hline & \text{K} & \text{I} & \text{T} & \text{E} & \text{S} \end{array}$$

Điều kiện đề bài là tất cả $$10$$ chữ số đều khác nhau nên có đủ các giá trị từ $$0$$ đến $$9$$. Dễ thấy rằng $$G, F, K$$ đều khác $$0$$. Nếu $$G = 1$$ thì $$\overline{GO} \cdot \overline{FLY} < 19 \cdot 999 = 18981$$, nếu $$F = 1$$ thì $$\overline{GO} \cdot \overline{FLY} < 99 \cdot 199 = 19701$$, trong cả hai trường hợp thì $$K = 1$$ (loại). Như thế cả $$G$$ và $$F$$ đều lớn hơn $$1$$. Để cho gọn ta kí hiệu chữ số tận cùng của một số $$a$$ là $$t(a)$$, chữ số hàng chục là cshc, chữ số hàng trăm là csht. Ta xét từ hàng đơn vị đến hàng chục, hàng trăm, hàng nghìn.

**1a)** Với $$O = 2,\ Y = 3$$ thì $$S = 2 \cdot 3 = 6$$.

- Nếu $$G = 4$$ thì $$42 \cdot (10L + 3) = 420L + 126$$, cshc là $$E = t(2L + 2)$$. Do $$E$$ khác $$2, 3, 4, 6$$ thì $$t(2L)$$ khác $$0, 1, 2, 4$$ nên $$L$$ chỉ có thể bằng $$8, 9$$.
  - Khi $$L = 8$$ thì $$42 \cdot (100F + 83) = 4200F + 3486$$, $$E = 8 = L$$ (loại).
  - Khi $$L = 9$$ thì $$42 \cdot (100F + 93) = 4200F + 3906$$, $$E = 0$$, $$T = t(2F + 9)$$. Do $$T$$ và $$F$$ khác $$0, 2, 3, 4, 6, 9$$ thì $$t(2F)$$ khác $$1, 3, 4, 5, 7, 0$$ nên $$F$$ chỉ có thể bằng $$8$$. Kiểm tra thấy $$42 \cdot 893 = 37506$$ (loại).

**1b)** Với $$O = 3,\ Y = 2$$ thì $$S = 3 \cdot 2 = 6$$.

- Nếu $$G = 4$$ thì $$43 \cdot (10L + 2) = 430L + 86$$, cshc là $$E = t(3L + 8)$$. Do $$E$$ và $$L$$ khác $$2, 3, 4, 6$$ thì $$t(3L)$$ khác $$4, 5, 6, 8$$ nên $$L$$ chỉ có thể bằng $$0, 1, 7, 9$$.
  - Khi $$L = 0$$ thì $$43 \cdot (100F + 2) = 4300F + 86$$, $$E = 8$$, $$T = t(3F)$$. Do $$T$$ và $$F$$ khác $$0, 2, 3, 4, 6, 8$$ thì $$F$$ chỉ có thể bằng $$5, 7, 9$$. Có $$43 \cdot 502 = 21586$$, $$43 \cdot 902 = 38786$$ nên $$2 \le K \le 3$$ (loại).
  - Khi $$L = 1$$ thì $$43 \cdot (100F + 12) = 4300F + 516$$, $$E = 1 = L$$ (loại).
  - Khi $$L = 7$$ thì $$43 \cdot (100F + 72) = 4300F + 3096$$, $$E = 9$$, $$T = t(3F)$$. Do $$T$$ và $$F$$ khác $$2, 3, 4, 6, 7, 9$$ thì $$F$$ chỉ có thể bằng $$5$$. Lúc đó $$43 \cdot 572 = 24596$$ (loại).
  - Khi $$L = 9$$ thì $$43 \cdot (100F + 92) = 4300F + 3956$$, $$E = 5$$, $$T = t(3F + 9)$$. Do $$T$$ và $$F$$ khác $$2, 3, 4, 5, 6, 9$$ thì $$t(3F)$$ khác $$3, 4, 5, 6, 7, 0$$ nên $$F$$ chỉ có thể bằng $$7$$. Lúc đó $$43 \cdot 792 = 34056$$ (loại).

Nếu $$G = 5,\ G = 7,\ G = 8,\ G = 9$$, lập luận tương tự trên, không có số nào thỏa mãn.

Tiếp tục xét các bộ số $$(O;\ Y;\ S)$$ bằng $$(2;\ 4;\ 8)$$, $$(4;\ 2;\ 8)$$, $$(2;\ 5;\ 0)$$, $$(5;\ 2;\ 0)$$, $$(2;\ 7;\ 4)$$, $$(7;\ 2;\ 4)$$, $$(2;\ 8;\ 6)$$, $$(8;\ 2;\ 6)$$, $$(2;\ 9;\ 8)$$, $$(9;\ 2;\ 8)$$, $$(3;\ 4;\ 2)$$, $$(4;\ 3;\ 2)$$, $$(3;\ 6;\ 8)$$, $$(6;\ 3;\ 8)$$, $$(3;\ 7;\ 1)$$, $$(7;\ 3;\ 1)$$, $$(3;\ 8;\ 4)$$, $$(8;\ 3;\ 4)$$, $$(3;\ 9;\ 7)$$, $$(9;\ 3;\ 7)$$, $$(4;\ 5;\ 0)$$, $$(5;\ 4;\ 0)$$, $$(4;\ 7;\ 8)$$, $$(7;\ 4;\ 8)$$, $$(4;\ 8;\ 2)$$, $$(8;\ 4;\ 2)$$, $$(4;\ 9;\ 6)$$, $$(9;\ 4;\ 6)$$, $$(5;\ 6;\ 0)$$, $$(6;\ 5;\ 0)$$, $$(5;\ 8;\ 0)$$, $$(8;\ 5;\ 0)$$, $$(6;\ 7;\ 2)$$, $$(7;\ 6;\ 2)$$, $$(6;\ 9;\ 4)$$, $$(9;\ 6;\ 4)$$, $$(7;\ 8;\ 6)$$, $$(8;\ 7;\ 6)$$, $$(7;\ 9;\ 3)$$, $$(9;\ 7;\ 3)$$, $$(8;\ 9;\ 2)$$, $$(9;\ 8;\ 2)$$. Ta có các nghiệm sau:

$$52 \cdot 367 = 19084,\quad 39 \cdot 402 = 15678,\quad 63 \cdot 927 = 58401,\quad 27 \cdot 594 = 16038,$$

$$54 \cdot 297 = 16038,\quad 45 \cdot 396 = 17820,\quad 46 \cdot 715 = 32890,\quad 36 \cdot 495 = 17820,\quad 78 \cdot 345 = 26910.$$

**VIỆT HẢI**
