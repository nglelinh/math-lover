---
layout: ttt_article
title: "Kết quả: Trận đấu thứ hai trăm hai mươi (TTT2 số 272+273)"
issue: "275"
section: "Kết quả Thách đấu"
author: "Võ Quốc Bá Cẩn"
pages: "21"
order: 215
month: 1
year: 2026
lang: vi
permalink: /ttt/275/21b-ket-qua-tran-dau-220/
---

**Đề bài.** Cho số nguyên dương lẻ $$n \ge 3$$ và các số thực dương $$x_1, x_2, \ldots, x_n$$. Gọi $$A$$ là số nhỏ nhất trong các số

$$\frac{1}{x_1} + \frac{1}{x_2},\; \frac{1}{x_2} + \frac{1}{x_3},\; \ldots,\; \frac{1}{x_n} + \frac{1}{x_1}$$

và $$B$$ là số lớn nhất trong các số

$$\frac{1}{\sqrt{x_1^2 + x_2^2}},\; \frac{1}{\sqrt{x_2^2 + x_3^2}},\; \ldots,\; \frac{1}{\sqrt{x_n^2 + x_1^2}}.$$

Chứng minh rằng $$A \le 2\sqrt{2}\,B$$.

**Lời giải.** Giả sử ngược lại $$A > 2\sqrt{2}\,B$$. Không mất tính tổng quát, giả sử $$x_1 = \max\{x_1, x_2, \ldots, x_n\}$$.

Ta có

$$\frac{2}{x_2} \ge \frac{1}{x_1} + \frac{1}{x_2} \ge A > 2\sqrt{2}\,B \ge \frac{2\sqrt{2}}{\sqrt{x_2^2 + x_3^2}},$$

do đó $$\sqrt{x_2^2 + x_3^2} > \sqrt{2}\,x_2$$, suy ra $$x_3 > x_2$$.

Từ đây, ta có

$$\frac{1}{x_3} + \frac{1}{x_4} \ge A > 2\sqrt{2}\,B \ge \frac{2\sqrt{2}}{\sqrt{x_2^2 + x_3^2}} > \frac{2\sqrt{2}}{\sqrt{x_3^2 + x_3^2}} = \frac{2}{x_3},$$

suy ra $$x_3 > x_4$$.

Tiếp tục, ta có

$$\frac{2}{x_4} > \frac{1}{x_3} + \frac{1}{x_4} \ge A > 2\sqrt{2}\,B \ge \frac{2\sqrt{2}}{\sqrt{x_4^2 + x_5^2}},$$

do đó $$x_5 > x_4$$.

Thực hiện đánh giá liên tục như vậy, ta chứng minh được

$$x_1 > x_2 < x_3 > x_4 < x_5 > \cdots > x_{n-1} < x_n > x_1,$$

mâu thuẫn.

Vậy, ta có điều phải chứng minh.

**Nhận xét.** Bài toán này khó, các võ sĩ tham gia chưa cho lời giải đúng. Phần thưởng đành gác lại cho kì sau.
