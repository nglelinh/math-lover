---
layout: ttt_article
title: "Kết quả: Lời giải như thế đã đúng chưa? (TTT2 số 183)"
issue: "185-186"
section: "Sai ở đâu? Sửa cho đúng"
author: "Anh Kính Lúp"
pages: "47–48"
order: 475
---

Cho $$x, y, z$$ là các số thực dương và $$x + y + z \le \frac{5}{2}$$. Sử dụng phương pháp biến đổi tương đương ta có bất đẳng thức

$$\sqrt{a^2 + b^2} + \sqrt{c^2 + d^2} \ge \sqrt{(a + c)^2 + (b + d)^2} \quad (1)$$

với $$a, b, c, d$$ là các số thực dương.

Đẳng thức xảy ra ở (1) khi và chỉ khi $$ad = bc$$.

Áp dụng bất đẳng thức (1) ta được

$$A = \sqrt{x^2 + \frac{1}{y^2}} + \sqrt{y^2 + \frac{1}{z^2}} + \sqrt{z^2 + \frac{1}{x^2}} \ge \sqrt{(x + y + z)^2 + \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2}. \quad (2)$$

Đẳng thức xảy ra ở (2) khi và chỉ khi $$x = y = z$$. Biến đổi đến đây là đúng.

Áp dụng bất đẳng thức AM-GM ở vế phải của (2) và sử dụng bất đẳng thức

$$(x + y + z)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) \ge 9 \quad (3)$$

ta được

$$\sqrt{(x + y + z)^2 + \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2} \ge \sqrt{2(x + y + z)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)} \ge \sqrt{2 \cdot 9} = 3\sqrt{2}. \quad (4)$$

Đẳng thức ở (4) xảy ra khi và chỉ khi

$$x + y + z = \frac{1}{x} + \frac{1}{y} + \frac{1}{z}.$$

Kết luận $$A \ge 3\sqrt{2}$$ sẽ đúng nếu hai lần biến đổi ở (2) và (4) các đẳng thức đều xảy ra, tức là $$x = y = z$$ và $$3x = \frac{3}{x}$$, dẫn đến $$x = y = z = 1$$, nhưng lúc đó $$x + y + z = 3 > \frac{5}{2}$$, không thỏa mãn đề bài. Như vậy biến đổi ở (4) đúng và $$A > 3\sqrt{2}$$, nhưng không tồn tại các giá trị $$x, y, z$$ để $$A = 3\sqrt{2}$$.

Chú ý rằng bất đẳng thức (3) luôn đúng với các số dương $$x, y, z$$ tùy ý (bạn đọc tự chứng minh bất đẳng thức (3) khi khai triển vế trái và áp dụng bất đẳng thức AM-GM cho từng cặp số hạng), do đó ta vẫn có thể áp dụng bất đẳng thức AM-GM ở vế phải của (2) nhưng cần thêm hệ số $$m$$ nào đó vào thừa số dạng phân số ở vế trái của (4).

Đặt $$x + y + z = a \le \frac{5}{2}$$ thì

$$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} \ge \frac{9}{x + y + z} = \frac{9}{a}.$$

Từ (2) ta biến đổi tiếp như sau

$$B = \sqrt{(x + y + z)^2 + \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2} = \sqrt{(x + y + z)^2 + m^2\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2 + (1 - m^2)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2}$$

$$\ge \sqrt{2m(x + y + z)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) + (1 - m^2)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2} \ge \sqrt{18m + (1 - m^2)\frac{81}{a^2}}. \quad (5)$$

Đẳng thức xảy ra ở (5) khi và chỉ khi $$x + y + z = m\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)$$ và trong lần biến đổi thứ nhất thì đẳng thức xảy ra khi $$x = y = z = \frac{a}{3}$$ nên có $$3x = m \cdot \frac{3}{x}$$, hay là $$m = x^2 = \frac{a^2}{9}$$.

Thay giá trị của $$m$$ vào (5) ta được

$$B \ge \sqrt{18m + (1 - m^2)\frac{81}{a^2}} = \sqrt{18 \cdot \frac{a^2}{9} + \left(1 - \frac{a^4}{81}\right)\frac{81}{a^2}} = \sqrt{a^2 + \frac{81}{a^2}}.$$

Đặt $$t = a^2$$ ta cần tìm giá trị nhỏ nhất của hàm số $$f(t) = t + \frac{81}{t}$$ với $$0 < t \le \frac{25}{4} = 6,25$$.

Giả sử $$0 < t_1 < t_2 \le 6,25 < 7$$. Xét

$$f(t_1) - f(t_2) = t_1 + \frac{81}{t_1} - t_2 - \frac{81}{t_2} = (t_1 - t_2) - 81\left(\frac{1}{t_2} - \frac{1}{t_1}\right) = (t_1 - t_2) - 81 \frac{t_1 - t_2}{t_1 t_2} = (t_1 - t_2)\left(1 - \frac{81}{t_1 t_2}\right) > 0$$

(vì $$0 < t_1 < t_2$$ và $$0 < t_1 t_2 < 7 \cdot 7 = 49 < 81$$).

Như vậy với $$0 < t \le 6,25$$ khi $$t$$ tăng thì hàm số $$f(t)$$ luôn giảm, suy ra hàm số $$f(t)$$ đạt giá trị nhỏ nhất khi $$t = \frac{25}{4}$$, lúc đó

$$B \ge \sqrt{\frac{25}{4} + \frac{324}{25}} = \frac{\sqrt{1921}}{10}.$$

Từ đó và (2) ta có $$A \ge B \ge \frac{\sqrt{1921}}{10}$$.

Giá trị của $$A = \frac{\sqrt{1921}}{10}$$ đạt được khi $$x + y + z = a = \frac{5}{2}$$ và $$x = y = z = \frac{a}{3} = \frac{5}{6}$$.

Vậy giá trị nhỏ nhất của $$A$$ là $$\frac{\sqrt{1921}}{10}$$.

**Nhận xét.** Đây là bài khó, chỉ có bạn *Vũ Huyền Trang*, 8H, THCS Văn Lang, TP. Việt Trì, **Phú Thọ** đã phân tích đúng là các bất đẳng thức ở (2) và ở (4) không đồng thời xảy ra.

*Anh Kính Lúp*
