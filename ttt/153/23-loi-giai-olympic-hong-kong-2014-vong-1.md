---
layout: ttt_article
title: "Lời giải đề thi chọn đội tuyển dự thi Olympic Toán Quốc tế của Hồng Kông năm 2014 (Vòng 1) (Tiếp theo kì trước)"
slug: "23-loi-giai-olympic-hong-kong-2014-vong-1"
section: "Nhìn ra thế giới"
author: "ThS. Phùng Kim Dung, TS. Nguyễn Việt Hải (Sưu tầm, dịch và giới thiệu)"
issue: 153
month: 11
year: 2015
magazine_pages: "23"
lang: vi
permalink: /ttt/153/23-loi-giai-olympic-hong-kong-2014-vong-1/
---

*ThS. Phùng Kim Dung, TS. Nguyễn Việt Hải (Hà Nội) (Sưu tầm, dịch và giới thiệu)*

*(Tiếp theo kì trước)*

**13.** Theo đề bài có $$a_1 + a_2 + a_3 + \dots + a_{24} = 0$$ $$(1)$$ và $$\lvert a_i \rvert \le i$$ với $$1 \le i \le 24$$. Xét một cặp số $$(m, n)$$ thỏa mãn $$1 \le m < n \le 24$$ trong tổng $$M = a_1 + 2a_2 + 3a_3 + \dots + 24a_{24}$$. Nếu $$a_m > -m$$ và $$a_n < n$$ thì ta thay $$a_m$$ bởi $$a_m - 1$$ và thay $$a_n$$ bởi $$a_n + 1$$, lúc đó ta vẫn có $$(1)$$ nhưng giá trị của $$M$$ tăng thêm $$(n - m)$$. Từ đó suy ra $$M$$ đạt giá trị lớn nhất khi tồn tại các số nguyên $$s$$ và $$t$$ ($$s < t$$) sao cho $$a_m = -m$$ với $$1 \le m \le s$$ và $$a_n = n$$ với $$t \le n \le 24$$. Chỉ có thể $$t = s + 1$$ hoặc $$t = s + 2$$ (Nếu khác đi thì xảy ra $$m = s + 1$$ và $$n = t - 1$$).

- Nếu $$t = s + 1$$, ta có $$-(1 + 2 + 3 + \dots + s) + [(s + 1) + (s + 2) + \dots + 24] = 0$$. Từ đó

$$1 + 2 + 3 + \dots + s = \frac{1 + 2 + 3 + \dots + 24}{2} = 150.$$

Suy ra $$s(s + 1) = 300$$ (vô lí).

- Nếu $$t = s + 2$$ thì $$s(s + 1)$$ lớn nhất mà nhỏ hơn $$300$$ khi $$s = 8$$. Ta có $$1 + 2 + 3 + \dots + 16 = 136$$ và $$18 + 19 + 20 + \dots + 24 = 147$$. Do đó $$a_{17} = -11$$. Khi đó giá trị lớn nhất của $$M$$ là $$-(1^2 + 2^2 + \dots + 16^2) + 17(-11) + (18^2 + 19^2 + \dots + 24^2) = 1432$$.

**14.**

$$\begin{aligned}
x &= \sqrt[3]{\sqrt{5} + 2} + \sqrt[3]{\sqrt{5} - 2} \\
&\Rightarrow x^3 = \sqrt{5} + 2 + \sqrt{5} - 2 + 3\sqrt[3]{(\sqrt{5} + 2)(\sqrt{5} - 2)} \cdot x \\
&\Rightarrow x^3 = 2\sqrt{5} + 3x \\
&\Rightarrow (x - \sqrt{5})(x^2 + \sqrt{5}x + 2) = 0 \\
&\Rightarrow x = \sqrt{5}.
\end{aligned}$$

Do đó

$$\left[\left(\sqrt[3]{\sqrt{5} + 2} + \sqrt[3]{\sqrt{5} - 2}\right)^{2014}\right] = \left[\sqrt{5}^{2014}\right] = 5^{1007}.$$

**15.** Gọi $$a_i$$ là số người bắt tay $$i$$ người khác ($$0 \le i \le 35$$) thì $$a_i \le 36 - i$$. Khi đó tổng số lần bắt tay (hai người bắt tay nhau chỉ kể một lần) là

$$T = \frac{0 \cdot a_0 + 1 \cdot a_1 + 2 \cdot a_2 + 3 \cdot a_3 + \dots + 35 \cdot a_{35}}{2}$$

hay

$$2T = \frac{a_{35} + (a_{35} + a_{34}) + \dots + (a_{35} + a_{34} + \dots + a_1)}{2}.$$

Do tổng số người được đếm ở trong ngoặc không lớn hơn $$36$$ và $$1 + 2 + \dots + 7 = 28$$, $$1 + 2 + \dots + 8 = 36$$ nên ta có

$$2T \le 1 + (1 + 2) + (1 + 2 + 3) + \dots + (1 + 2 + \dots + 7) + 36 \cdot 28 = 1 + 3 + 6 + 10 + 15 + 21 + 28 + 36 \cdot 28 = 1092,$$

tức là $$T \le 546$$.

Đẳng thức xảy ra khi chia $$36$$ người thành $$8$$ nhóm $$A_1, A_2, \dots, A_8$$, với nhóm $$A_n$$ có $$n$$ người ($$1 \le n \le 8$$) sao cho hai người ở khác nhóm thì bắt tay với nhau, hai người ở cùng một nhóm thì không bắt tay với nhau. Do đó giả thiết "hai người có cùng số cái bắt tay thì không bắt tay với nhau" được thỏa mãn. Số cái bắt tay của $$m$$ người mà hai người đều bắt tay nhau là $$C_m^2$$. Với cách chia nhóm như trên thì số cái bắt tay là

$$C_{36}^2 - C_2^2 - C_3^2 - \dots - C_8^2 = 630 - 1 - 3 - 6 - 10 - 15 - 21 - 28 = 546.$$

**16.** Ta có $$60^{60} = 2^{120} \cdot 3^{60} \cdot 5^{60}$$, ước của $$60^{60}$$ có dạng $$2^a \cdot 3^b \cdot 5^c$$ với $$0 \le a \le 120$$ và $$0 \le b, c \le 60$$. Giả sử số của tất cả các sinh viên đều có dạng $$2^a \cdot 3^b \cdot 5^c$$. Vì $$b$$ có $$61$$ cách chọn và $$c$$ có $$61$$ cách chọn nên ta có thể đánh số khác nhau cho $$61^2 = 3721$$ sinh viên. Từ đó chọn $$a + b + c = 120$$.

Giả sử hai sinh viên $$X$$ và $$Y$$ nào đó mà bội chung nhỏ nhất của số của họ bằng số của sinh viên $$Z$$. Nếu sinh viên $$X$$ có số là $$2^m \cdot 3^n \cdot 5^p$$ và sinh viên $$Z$$ có số là $$2^x \cdot 3^y \cdot 5^z$$ thì có $$120 = m + n + p < x + y + z = 120$$ (vô lí).

Trong trường hợp có $$3722$$ sinh viên. Số cách chọn cặp số $$(b, c)$$ là $$61^2 = 3721$$. Do đó có hai sinh viên nào đó có cặp $$(b, c)$$ giống nhau nên số của sinh viên này là bội của số của sinh viên kia (mâu thuẫn với đề bài).

Vậy giá trị lớn nhất có thể của $$n$$ là $$3721$$.
