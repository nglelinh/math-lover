---
layout: ttt_article
title: "Chữ & Chữ số — Kết quả Kì 28 (TTT2 số 170)"
issue: "172"
section: "Chữ và chữ số"
author: "Nguyễn Việt Hải"
pages: "21"
order: 215
---

$$\begin{array}{r}
\text{S E V E N} \\
+\ \text{S E V E N} \\
\text{S I X} \\
\hline
\text{T W E N T Y} \\
1\ 2\ 3\ 4\ 5\ 6
\end{array}$$

Đánh số cột ở phép cộng như trên.

Dễ thấy $$0 < T < 2$$ nên $$T = 1$$. Xét cột 3 có:

- **TH1.** $$2E + 1 = 10 + E$$ nếu cột 4 nhỏ hơn $$20$$, lúc đó $$E = 9$$. $$(1)$$
- **TH2.** $$2E + 1 = 20 + E$$ nếu cột 4 không nhỏ hơn $$20$$, lúc đó $$E = 8$$. $$(2)$$

Trong cả hai trường hợp ($$16 \le 2E \le 18$$) thì ở cột 5 chỉ có thể là $$2E + I = 21$$ $$(3)$$ và $$2N + X = Y$$. $$(4)$$

Suy ra $$N < 5$$, còn ở cột 2 có $$2S + 1 = 10 + W$$, hay là $$2S = 9 + W$$ $$(5)$$ nên $$W$$ và $$I$$ đều là số lẻ.

Xét hai trường hợp sau:

- **TH1.** $$E = 9$$ thì cột 4 nhỏ hơn $$20$$ do $$(1)$$, từ $$(3)$$ có $$I = 21 - 18 = 3$$ và từ $$(5)$$ thì $$W$$ chỉ có thể là $$5$$ hoặc $$7$$, dẫn đến $$(S, W)$$ bằng $$(7, 5)$$ hoặc $$(8, 7)$$.
  - Với $$S = 7, W = 5$$ thì ở cột 4 có $$2V + 7 + 2 = 10 + N$$ do $$(1)$$ và $$(3)$$, hay là $$2V = 1 + N$$, suy ra số $$N$$ lẻ, không tồn tại.
  - Với $$S = 8, W = 7$$ thì ở cột 4 có $$2V + 8 + 2 = 10 + N$$ do $$(1)$$ và $$(3)$$, hay là $$2V = N$$, mà $$2N + X = Y$$ và $$N < 5$$ do $$(4)$$ nên $$V = 2, N = 4$$, nhưng không tồn tại $$X, Y$$.
- **TH2.** $$E = 8$$ thì cột 4 không nhỏ hơn $$20$$ do $$(2)$$, từ $$(3)$$ có $$I = 21 - 16 = 5$$ và từ $$(5)$$ thì $$W$$ chỉ có thể là $$3$$ (chú ý $$S$$ khác $$8$$), lúc đó $$(S, W)$$ bằng $$(6, 3)$$.
  - Với $$S = 6, W = 3$$ thì ở cột 4 có $$2V + 6 + 2 = 20 + N$$ do $$(2)$$ và $$(3)$$, hay là $$2V = 12 + N$$, từ $$(4)$$ vì $$N < 5$$ (chú ý $$V$$ khác $$8$$), nên $$N = 2$$ và $$V = 7$$. Từ $$(4)$$ có $$2 \cdot 2 + X = Y$$ hay là $$4 + X = Y$$, suy ra $$X = 0$$ và $$Y = 4$$.

Vậy bài toán chỉ có một nghiệm là

$$68782 + 68782 + 650 = 138214.$$

---

**Nhận xét.** Phần thưởng kì này dành cho hai bạn giải đúng, có lập luận: *Bùi Xuân Dưỡng*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Lê Đức Thái*, 9A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**.
