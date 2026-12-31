---
layout: ttt_article
title: "Công thức Ơle và ứng dụng"
slug: "15-cong-thuc-ole-va-ung-dung"
section: "Dành cho các nhà toán học nhỏ"
author: "PGS.TS. Lê Quốc Hán (Đại học Vinh)"
issue: 107
month: 1
year: 2012
magazine_pages: "22–23"
lang: vi
permalink: /ttt/107/15-cong-thuc-ole-va-ung-dung/
---

## 1. Công thức Ơle
Kí hiệu $$\varphi(m)$$ là số các số nguyên dương nhỏ hơn $$m$$ và nguyên tố cùng nhau với $$m$$ (quy ước $$\varphi(1) = 1$$). Nếu $$m = p_1^{k_1} p_2^{k_2} \dots p_n^{k_n}$$ là dạng phân tích tiêu chuẩn thì:
$$\varphi(m) = m\left(1 - \frac{1}{p_1}\right)\left(1 - \frac{1}{p_2}\right)\dots\left(1 - \frac{1}{p_n}\right) = \prod_{i=1}^n \left(p_i^{k_i} - p_i^{k_i - 1}\right).$$

## 2. Một số hệ quả
- **Tính chất nhân:** Nếu $$(m_1, m_2) = 1$$ thì $$\varphi(m_1 m_2) = \varphi(m_1)\varphi(m_2)$$.
- Nếu $$p$$ nguyên tố thì $$\varphi(p^n) = p^n - p^{n-1}$$.
- $$\sum_{d \mid m} \varphi(d) = m$$.

## 3. Định lí Ơle
Nếu $$(a, m) = 1$$ thì $$a^{\varphi(m)} \equiv 1 \pmod{m}$$.
Từ định lí này, phương trình đồng dư $$ax \equiv b \pmod{m}$$ có nghiệm khi và chỉ khi $$d = (a, m) \mid b$$; khi $$(a, m) = 1$$ thì một nghiệm là $$x_0 = a^{\varphi(m)-1}b$$.

## Bài tập áp dụng
1. Xác định $$m$$ biết: a) $$m = 3^p 5^q 7^r$$ và $$\varphi(m) = 3600$$; b) $$m = pq$$ với $$p, q$$ là hai số nguyên tố sinh đôi ($$q = p+2$$) và $$\varphi(m) = 20$$.
2. Chứng minh: a) $$\varphi(4m) = 2\varphi(m)$$; b) $$\varphi(4m+2) = \varphi(2m+1)$$.
3. Chứng minh nếu $$m > 2$$ thì $$\varphi(m) > 1$$, từ đó suy ra định lí Ơclit về vô số số nguyên tố.
4. Chứng minh định lí Ơle không dùng định lí Phécma nhỏ, rồi suy ra định lí Phécma nhỏ.
5. Với $$m > 1$$, chứng minh $$\sum_{1 \le n < m, (n,m)=1} n = \dfrac{1}{2}m\varphi(m)$$.
