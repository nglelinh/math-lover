---
layout: ttt_article
title: "Bài toán hay về phần nguyên của một số"
issue: "185-186"
section: "Nhìn ra thế giới"
author: "Trương Quang An (GV. THCS Nghĩa Thắng, Tư Nghĩa, Quảng Ngãi)"
pages: "44"
order: 440
---

*Sau đây chúng tôi xin giới thiệu bài toán hay có chứa phần nguyên của một số trong kì thi Olympic toán học của Canada năm 1999. Kí hiệu $$[x]$$ là các số nguyên lớn nhất không vượt quá $$x$$.*

**Bài toán.** Giải phương trình $$4x^2 - 40[x] + 51 = 0$$.

**Lời giải.**

**Cách 1.** Đặt $$[x] = y$$ ($$y \in \mathbb{Z}$$).

Khi đó ta có $$40y = 4x^2 + 51 > 0$$.

Lại có $$y \le x < y + 1 \Rightarrow y^2 \le x^2 < (y + 1)^2$$

$$\Rightarrow 4y^2 + 51 \le 4x^2 + 51 < 4y^2 + 8y + 55$$

$$\Rightarrow 4y^2 + 51 \le 40y < 4y^2 + 8y + 55$$

$$\Rightarrow \begin{cases} 4y^2 - 40y + 51 \le 0 \\ 4y^2 - 32y + 55 > 0 \end{cases} \Leftrightarrow \begin{cases} 1,5 \le y \le 8,5 \\ \left[\begin{array}{l} y < 2,5 \\ y > 5,5 \end{array}\right. \end{cases}$$

$$\Rightarrow y \in \{2;\; 6;\; 7;\; 8\}.$$

- TH1. $$\begin{cases} [x] = 2 \\ x^2 = \frac{29}{4} \end{cases} \Leftrightarrow \begin{cases} 2 \le x < 3 \\ x = \pm \frac{\sqrt{29}}{2} \end{cases} \Leftrightarrow x = \frac{\sqrt{29}}{2}$$.

- TH2. $$\begin{cases} [x] = 6 \\ x^2 = \frac{189}{4} \end{cases} \Leftrightarrow \begin{cases} 6 \le x < 7 \\ x = \pm \frac{3\sqrt{21}}{2} \end{cases} \Leftrightarrow x = \frac{3\sqrt{21}}{2}$$.

- TH3. $$\begin{cases} [x] = 7 \\ x^2 = \frac{229}{4} \end{cases} \Leftrightarrow \begin{cases} 7 \le x < 8 \\ x = \pm \frac{\sqrt{229}}{2} \end{cases} \Leftrightarrow x = \frac{\sqrt{229}}{2}$$.

- TH4. $$\begin{cases} [x] = 8 \\ x^2 = \frac{269}{4} \end{cases} \Leftrightarrow \begin{cases} 8 \le x < 9 \\ x = \pm \frac{\sqrt{269}}{2} \end{cases} \Leftrightarrow x = \frac{\sqrt{269}}{2}$$.

Vậy phương trình có tập nghiệm là

$$S = \left\{\frac{\sqrt{29}}{2};\; \frac{3\sqrt{21}}{2};\; \frac{\sqrt{229}}{2};\; \frac{\sqrt{269}}{2}\right\}.$$

**Cách 2.** Đặt $$[x] = n \in \mathbb{Z}$$, $$\{x\} = \alpha \in [0;\; 1)$$ thì $$x = [x] + \{x\} = n + \alpha$$.

Phương trình đã cho trở thành

$$4(n + \alpha)^2 - 40n + 51 = 0 \Leftrightarrow 4\alpha^2 + 8n\alpha + 4n^2 - 40n + 51 = 0. \quad (2)$$

Phương trình (2) có nghiệm khi

$$\Delta' = 16n^2 - 4(4n^2 - 40n + 51) = 160n - 204 = 16\left(10n - \frac{51}{4}\right) \ge 0$$

$$\Leftrightarrow n \ge \frac{51}{4} \Rightarrow n \ge 2.$$

Do $$\alpha \ge 0$$ nên với $$n \ge 2$$ thì (2) có nghiệm

$$\alpha = -n + \sqrt{10n - \frac{51}{4}}.$$

Vì $$0 \le \alpha < 1$$ nên ta có

$$\begin{cases} -n + \sqrt{10n - \frac{51}{4}} \ge 0 \\ -n + \sqrt{10n - \frac{51}{4}} < 1 \end{cases} \Rightarrow \begin{cases} 10n - \frac{51}{4} \ge n^2 \\ 10n - \frac{51}{4} < (n + 1)^2 \end{cases}$$

$$\Rightarrow \begin{cases} n^2 - 10n + \frac{51}{4} \le 0 \\ n^2 - 8n + \frac{55}{4} > 0 \end{cases} \Rightarrow \begin{cases} \frac{3}{2} \le n \le \frac{17}{2} \\ \left[\begin{array}{l} n < \frac{5}{2} \\ n > \frac{11}{2} \end{array}\right. \end{cases}$$

$$\Rightarrow \begin{cases} 2 \le n \le 8 \\ \left[\begin{array}{l} n \le 2 \\ n \ge 6 \end{array}\right. \end{cases} \Leftrightarrow n \in \{2;\; 6;\; 7;\; 8\}.$$

Từ đẳng thức $$x = [x] + \{x\} = n + \alpha = \sqrt{10n - \frac{51}{4}}$$, thay $$n$$ bằng 4 giá trị trên ta tìm được các nghiệm của phương trình như ở cách 1.
