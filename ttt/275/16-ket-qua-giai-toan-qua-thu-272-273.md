---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 272+273)"
issue: "275"
order: 160
pages: "16–17"
section: "Giải toán qua thư"
author: "Nhiều tác giả"
permalink: /ttt/275/16-ket-qua-giai-toan-qua-thu-272-273/
---

## Bài 1(272+273)

Tìm tất cả các số tự nhiên có bốn chữ số dạng $$\overline{abcd}$$ sao cho $$\overline{abcd} = (a + b + c + d)^3$$.

**Lời giải.** Đặt $$a + b + c + d = s$$.

Ta có

$$s^3 = (a + b + c + d)^3 = \overline{abcd} = 1000a + 100b + 10c + d = (a + b + c + d) + 9(111a + 11b + c) = s + 9(111a + 11b + c).$$

Suy ra $$s^3 - s = 9(111a + 11b + c) \;\vdots\; 9$$ nên $$s(s - 1)(s + 1) \;\vdots\; 3^2$$.

Trong ba số tự nhiên liên tiếp chỉ có một số chia hết cho $$3$$ và hai số còn lại không chia hết cho $$3$$ nên số chia hết cho $$3$$ phải chia hết cho $$9$$. Hơn nữa $$s^3 = \overline{abcd}$$ nên $$10 \le s \le 21$$, do đó ta có các trường hợp sau:

- Nếu $$s$$ chia hết cho $$9$$ thì $$s = 18$$ thỏa mãn do $$18^3 = 5832$$ và $$5 + 8 + 3 + 2 = 18$$.
- Nếu $$s + 1$$ chia hết cho $$9$$ thì $$s = 17$$ thỏa mãn do $$17^3 = 4913$$ và $$4 + 9 + 1 + 3 = 17$$.
- Nếu $$s - 1$$ chia hết cho $$9$$ thì $$s = 10$$ hoặc $$s = 19$$ đều không thỏa mãn do $$10^3 = 1000$$ và $$1 + 0 + 0 + 0 \ne 10$$ còn do $$19^3 = 6859$$ và $$6 + 8 + 5 + 9 \ne 19$$.

Vậy có hai số thỏa mãn bài toán là $$4913$$ và $$5832$$.

**Nhận xét.** Nhiều bạn làm bài dài dòng khi thử 12 trường hợp với $$s$$ lần lượt bằng $$10; 11; \ldots; 21$$. Các bạn sau có lời giải đúng: *Nguyễn Duy Hưng*, 7A4, THCS Tam Dương, Tam Dương; *Nguyễn Hoàng Tùng*, 6A6, THCS Yên Lạc, Tam Hồng, **Phú Thọ**; *Nguyễn Gia Vĩnh*, 6A1, THCS Phú Đô, Từ Liêm; *Hoàng Nam Anh*, 7A3, THCS Thanh Xuân, Thanh Xuân, **Hà Nội**; *Đoàn Bảo Yến*, 6A4, THCS Lê Văn Thịnh, Gia Bình; *Nguyễn Nam Phong*, 6A4, *Nguyễn Trung Dũng, Nguyễn Yến Oanh, Nguyễn Hoàng Bảo Quyên, Nguyễn Duy Gia Hưng, Trương Hoàng Phố, Nguyễn Khánh Chi, Nguyễn Phương Thảo*, 7A1, *Trương Thị Yến*, 7A2, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Phan Công Minh, Nguyễn Hà Vy, Nguyễn Việt Anh, Nguyễn Phúc Hưng, Đặng Văn Hoàng, Nguyễn Đình Lộc*, 7A1, *Đoàn Anh Quân*, 7A3, THCS Quán Hành, Nghi Lộc; *Nguyễn Quang Anh*, 6A, *Đặng Phương Chi*, 7B, THCS Đặng Thai Mai, Trường Vinh; *Thái Khắc Tuấn Bách, Nguyễn Tất Trí Dũng, Đinh Bùi Nguyên Giáp*, 6A, THCS Lý Nhật Quang, Đô Lương; **Nghệ An**; *Trần Lâm Dũng, Nguyễn Chí Quân*, 7C, *Nguyễn Linh Đan, Nguyễn Anh Thư*, 7D, THCS Xuân Diệu, Can Lộc, **Hà Tĩnh**.

*NGUYỄN VIỆT HẢI*

## Bài 2(272+273)

Cho tập hợp $$T$$ gồm các số tự nhiên viết được dưới dạng tổng $$4a + 9b + 14c$$, trong đó $$a, b, c$$ là các số tự nhiên. Gọi $$K$$ là tập hợp các số tự nhiên không nằm trong tập hợp $$T$$.

a) Số $$101$$ thuộc tập hợp $$T$$ hay tập hợp $$K$$? Vì sao?

b) Tập hợp $$K$$ có bao nhiêu phần tử? Vì sao?

**Lời giải.**

a) Ta có $$101 = 4 \cdot 23 + 9 \cdot 1 + 14 \cdot 0$$ nên số $$101 \in T$$.

b) Giả sử $$m \in T$$ thì tồn tại các số tự nhiên $$a, b, c$$ sao cho $$m = 4a + 9b + 14c$$.

Với $$m < 20$$ thì dễ thấy $$m \notin \{1; 2; 3; 5; 6; 7; 10; 11; 15; 19\}$$.

Với $$m \ge 20$$ thì khi đó:

- Nếu $$m = 4k$$ ($$k \in \mathbb{N}, k \ge 5$$) thì dễ thấy $$m \in T$$ do $$m = 4k + 9 \cdot 0 + 14 \cdot 0$$.
- Nếu $$m = 4k + 1$$ ($$k \in \mathbb{N}, k \ge 5$$) thì dễ thấy $$m \in T$$ do $$m = 4(k - 2) + 9 \cdot 1 + 14 \cdot 0$$.
- Nếu $$m = 4k + 2$$ ($$k \in \mathbb{N}, k \ge 5$$) thì dễ thấy $$m \in T$$ do $$m = 4(k - 3) + 9 \cdot 0 + 14 \cdot 1$$.
- Nếu $$m = 4k + 3$$ ($$k \in \mathbb{N}, k \ge 5$$) thì dễ thấy $$m \in T$$ do $$m = 4(k - 5) + 9 \cdot 1 + 14 \cdot 1$$.

Như vậy với mọi $$m \ge 20$$ thì $$m \in T$$.

Do đó $$K = \{1; 2; 3; 5; 6; 7; 10; 11; 15; 19\}$$.

Vậy tập hợp $$K$$ có đúng $$10$$ phần tử.

**Nhận xét.** Đây là bài toán số học hay nhưng không khó. Các bạn sau có lời giải tốt: *Hoàng Nam Anh*, 7A3, THCS Thanh Xuân, Thanh Xuân, **Hà Nội**; *Đoàn Bảo Yến*, 6A4, THCS Lê Văn Thịnh, Gia Bình, **Bắc Ninh**.

*NGUYỄN NGỌC HÂN*

## Bài 3(272+273)

Một lớp có $$40$$ học sinh, mỗi em tham gia đúng một câu lạc bộ. Biết rằng nếu chọn ra $$12$$ học sinh bất kì thì luôn có ít nhất $$4$$ học sinh thuộc cùng một câu lạc bộ. Chứng minh rằng tồn tại một câu lạc bộ có ít nhất $$11$$ học sinh.

**Lời giải.** Giả sử tất cả các câu lạc bộ đều không có quá $$10$$ học sinh tham gia.

Gọi $$n$$ là số câu lạc bộ mà có nhiều hơn $$2$$ học sinh tham gia.

- Nếu $$n > 3$$ thì từ $$4$$ câu lạc bộ trong số các câu lạc bộ này, ta chọn ra mỗi câu lạc bộ $$3$$ học sinh khi đó $$12$$ học sinh này sẽ không thỏa mãn điều kiện bài toán.
- Nếu $$n < 3$$ thì tổng số học sinh tham gia các câu lạc bộ này không quá $$2 \cdot 10 = 20$$ học sinh, nghĩa là còn ít nhất $$40 - 20 = 20$$ học sinh ở các câu lạc bộ, mà mỗi câu lạc bộ này chỉ có $$1$$ hoặc $$2$$ học sinh. Chọn $$12$$ học sinh trong $$20$$ học sinh này sẽ không thỏa mãn điều kiện bài toán.
- Nếu $$n = 3$$ thì tổng số học sinh tham gia các câu lạc bộ này không quá $$3 \cdot 10 = 30$$ học sinh, nên còn $$40 - 30 = 10$$ học sinh, ở các câu lạc bộ mà mỗi câu lạc bộ này chỉ có $$1$$ hoặc $$2$$ học sinh. Chọn $$10$$ học sinh này và chọn $$2$$ học sinh trong $$3$$ câu lạc bộ thì $$12$$ học sinh này không thỏa mãn đề bài.

Vậy điều giả sử là sai, tức là có một câu lạc bộ có ít nhất $$11$$ học sinh tham gia.

**Nhận xét.** Các bạn sau có lời giải đúng: *Nguyễn Gia Vĩnh*, 6A1, THCS Phú Đô, Từ Liêm, **Hà Nội**; *Nguyễn Khánh Chi, Trương Thùy Chi, Nguyễn Trung Dũng, Nguyễn Yến Oanh, Nguyễn Hoàng Bảo Quyên, Nguyễn Phương Thảo*, 7A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Duy Nghĩa*, 6C, THCS Lý Tự Trọng, Bình Nguyên, **Phú Thọ**; *Đặng Văn Hoàng*, 7A1, THCS Quán Hành, Nghi Lộc, **Nghệ An**; *Nguyễn Anh Thư*, 7D, THCS Xuân Diệu, Can Lộc; *Phạm Hà Quyên*, 7A, THCS Bình Thịnh, Đức Thọ, **Hà Tĩnh**.

*ĐÀO VĂN NAM*

## Bài 4(272+273)

Cho tam giác $$ABC$$ bất kì. Trên tia đối của tia $$BA$$ lấy điểm $$D$$ sao cho $$BD = AC$$. Trên tia đối của tia $$CA$$ lấy điểm $$E$$ sao cho $$CE = AB$$. Chứng minh rằng $$S_{ABE} + S_{ACD} \ge 4S_{ABC}$$.

**Lời giải.** Đặt $$BD = AC = b$$, $$CE = AB = c$$ thì $$AD = AE = b + c$$.

<figure class="ttt-figure">
  <img src="/public/ttt/275/figures/ket-qua-giai-toan-qua-thu-272-273-fig1.svg" alt="Tam giác ABC với điểm D trên tia đối tia BA và điểm E trên tia đối tia CA">
  <figcaption>Hình vẽ Bài 4(272+273): Đặt \(BD = AC = b\) và \(CE = AB = c\).</figcaption>
</figure>

Các tam giác $$ABE$$ và $$ABC$$ có chung đường cao hạ từ đỉnh $$B$$ nên ta có

$$\frac{S_{ABE}}{S_{ABC}} = \frac{AE}{AC} = \frac{b + c}{b} = 1 + \frac{c}{b}.$$

Các tam giác $$ACD$$ và $$ABC$$ có chung đường cao hạ từ đỉnh $$C$$ nên ta có

$$\frac{S_{ACD}}{S_{ABC}} = \frac{AD}{AB} = \frac{b + c}{c} = 1 + \frac{b}{c}.$$

Từ đó ta có

$$\frac{S_{ABE} + S_{ACD}}{S_{ABC}} = 2 + \frac{b}{c} + \frac{c}{b} \ge 2 + 2 = 4.$$

Suy ra $$S_{ABE} + S_{ACD} \ge 4S_{ABC}$$.

Dấu đẳng thức xảy ra khi $$b = c$$ hay tam giác $$ABC$$ cân tại $$A$$.

**Nhận xét.** Các bạn sau có lời giải tốt: *Hoàng Nam Anh*, 7A3, THCS Thanh Xuân, Thanh Xuân, **Hà Nội**; *Đoàn Bảo Yến*, 6A4, THCS Lê Văn Thịnh, Gia Bình; *Nguyễn Hoàng Bảo Quyên*, *Nguyễn Quang Vinh*, 7A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Hoàng Tùng*, 6A6, THCS Yên Lạc, Tam Hồng; *Nguyễn Duy Hưng*, 7A4, THCS Tam Dương, Tam Dương, **Phú Thọ**; *Đặng Văn Hoàng*, 7A1, THCS Quán Hành, Nghi Lộc; *Thái Bùi Hà Anh*, 7E, THCS Lý Nhật Quang, Đô Lương; *Trần Khôi*, 7B, *Đinh Hữu Gia Bảo*, 7C, THCS Đặng Thai Mai, Trường Vinh; *Lê Ngọc Hoàng Bảo*, 7A, THCS Tôn Quang Phiệt, **Nghệ An**; *Đinh Trung Đức*, 7A, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**.

*QUANG ANH*

## Bài 5(272+273)

Giả sử số $$N$$ là tích của 10 số nguyên dương đôi một phân biệt lớn hơn 1. Hỏi số $$N$$ có ít nhất bao nhiêu ước nguyên dương?

**Lời giải.** Giả sử $$N = a_1 a_2 \ldots a_{10}$$ với $$1 < a_1 < a_2 < \cdots < a_{10}$$ là 10 số nguyên dương.

Dễ thấy các ước sau đây là ước của $$N$$:

- $$1$$, $$a_1 < a_2$$, $$a_1 a_2 < a_1 a_3 < a_2 a_3$$,
- $$a_1 a_2 a_3 < a_1 a_2 a_4 < a_1 a_3 a_4 < a_2 a_3 a_4$$,
- $$a_1 a_2 a_3 a_4 < a_1 a_2 a_3 a_5 < a_1 a_2 a_4 a_5 < a_1 a_3 a_4 a_5 < a_2 a_3 a_4 a_5$$, $$\ldots$$
- $$a_1 a_2 \ldots a_9 < a_1 a_2 \ldots a_8 a_{10} < \cdots < a_2 a_3 \ldots a_9 a_{10}$$,
- $$a_1 a_2 a_3 \ldots a_9 a_{10}$$.

Số ước dương của $$N$$ không nhỏ hơn $$1 + 2 + \cdots + 10 + 1 = 56$$.

Hơn nữa nếu xét $$N = 2 \times 2^2 \times 2^3 \times \cdots \times 2^{10} = 2^{55}$$ thì $$N$$ có 56 ước nguyên dương.

**Nhận xét.** Có nhiều bạn tham gia giải bài toán này, tuy nhiên có ít bạn đưa ra lời giải đúng, bên cạnh đó một số bạn lập luận chưa chặt chẽ. Lưu ý với những bài toán thế này tốt hơn hết, các bạn lấy một ví dụ cho một trường hợp đơn giản hơn, chẳng hạn $$N = abc$$ là tích của ba số nguyên dương đôi một phân biệt lớn hơn 1. Khi đó hiển nhiên $$N$$ có các ước phân biệt là $$1, a, b, c, ab, bc, ca, abc$$ (tức là có ít nhất 8 ước). Từ đó dự đoán cho các trường hợp với $$N$$ lớn hơn. Các bạn sau có lời giải đúng: *Võ Hoàng Phúc*, 8A, *Thái Hải Nam*, 8C, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**.

*NGUYỄN TIẾN LÂM*

## Bài 6(272+273)

Tìm tất cả các cặp số nguyên dương $$(x, y)$$ và số nguyên tố $$p$$ thỏa mãn

$$x^p + y^p = (p + 2)! + p^2 - p.$$

**Lời giải.** Trước hết, ta chứng minh một nhận xét: Với mọi số nguyên $$n \ge 5$$ thì $$n! < n^{n - 2}$$.

Thật vậy, kiểm tra trực tiếp với $$n = 5$$ thì khẳng định đúng.

Với $$n \ge 6$$ thì

$$n! = 1 \cdot 2 \cdot 3 \cdot (4 \cdot 5 \cdots n) < n \cdot n^{n - 3} = n^{n - 2}.$$

Xét $$p \ge 5$$. Dễ thấy vế phải chia hết cho $$p$$ nên vế trái cũng chia hết cho $$p$$. Lại theo định lí Fermat nhỏ thì $$x^p + y^p \equiv x + y \pmod{p}$$, suy ra $$x + y$$ chia hết cho $$p$$.

Lưu ý là vế phải chẵn nên vế trái cũng chẵn, từ đó $$x$$, $$y$$ cùng tính chẵn-lẻ. Do vậy $$x + y$$ chẵn và là bội của $$p$$ nên $$x + y \ge 2p$$.

Lại theo bất đẳng thức quen thuộc $$\frac{x^p + y^p}{2} \ge \left(\frac{x + y}{2}\right)^p$$ ta được

$$x^p + y^p \ge 2p^p. \quad (1)$$

Mặt khác, theo nhận xét thì

$$(p + 2)! + p^2 - p < (p + 2)! + p! = p!(p^2 + 3p + 3) < p! \cdot 2p^2 < p^{p - 2} \cdot 2p^2 = 2p^p. \quad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$(p + 2)! + p^2 - p < x^p + y^p$$.

Từ các lập luận trên ta phải có $$p \in \{2; 3\}$$.

- Với $$p = 2$$ thì $$x^2 + y^2 = 26$$. Thử trực tiếp tìm được $$(x, y, p)$$ tương ứng là $$(5, 1, 2)$$ và $$(1, 5, 2)$$.
- Với $$p = 3$$ thì $$x^3 + y^3 = 126 = 5^3 + 1^3 < 6^3$$ nên $$x, y < 6$$. Thử trực tiếp tìm được $$(x, y, p)$$ tương ứng là $$(5, 1, 3)$$ và $$(1, 5, 3)$$.

Vậy có bốn bộ $$(x, y, p)$$ thỏa mãn là $$(5, 1, 2)$$, $$(1, 5, 2)$$, $$(5, 1, 3)$$, $$(1, 5, 3)$$.

**Nhận xét.** Đa số các bạn tham gia giải bài đều đúng. Một số bạn sử dụng định lí Wilson $$(p - 1)! + 1$$ chia hết cho $$p$$ để chỉ ra $$p = 3$$. Tuyên dương các bạn sau có lời giải tốt: *Tạ Minh Hằng*, *Nguyễn Hữu Đức Trí*, 8A6, THCS Yên Lạc, Tam Hồng, **Phú Thọ**; *Nguyễn Khôi Nguyên*, 9A1, THCS Yên Phong, Yên Phong; *Đào Duy Thành Công*, 9A1, THCS Lê Văn Thịnh, Gia Bình, **Bắc Ninh**; *Võ Hoàng Phúc*, 8A, *Thái Hải Nam*, 8C, THCS Đặng Thai Mai, Trường Vinh; *Trần Ngọc Thiết*, 8B, THCS Hồ Xuân Hương, Quỳnh Lưu, **Nghệ An**; *Nguyễn Quý Đức*, 9D, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**.

*NGUYỄN TIẾN LÂM*

## Bài 7(272+273)

Chứng minh rằng số $$(p^4 + 3)(p^4 + 4)$$ có ít nhất bốn ước nguyên tố phân biệt với mọi số nguyên tố $$p$$ lẻ.

**Lời giải.** Ta có

$$(p^4 + 3)(p^4 + 4) = (p^4 + 3)(p^2 - 2p + 2)(p^2 + 2p + 2).$$

Giả sử $$q$$ là một ước nguyên tố chung của $$p^2 - 2p + 2$$ và $$p^2 + 2p + 2$$.

Khi đó

$$4p = (p^2 + 2p + 2) - (p^2 - 2p + 2) \equiv 0 \pmod{q}.$$

Mặt khác, do $$p^2 - 2p + 2$$ là số lẻ với $$p$$ lẻ nên $$q$$ là số nguyên tố lẻ, suy ra $$(4, q) = 1$$.

Từ $$4p \equiv 0 \pmod{q}$$, suy ra $$p \equiv 0 \pmod{q}$$, dẫn đến $$p = q$$ (do $$p$$, $$q$$ là các số nguyên tố).

Từ đó $$p^2 - 2p + 2 \equiv 0 \pmod{p}$$, suy ra $$2 \equiv 0 \pmod{p}$$, suy ra $$p = 2$$ (vô lí do $$p$$ là số nguyên tố lẻ).

Do đó $$p^2 - 2p + 2$$ và $$p^2 + 2p + 2$$ không có ước chung là số nguyên tố.

Giả sử $$m$$ là một ước nguyên tố chung của $$p^2 - 2p + 2$$ và $$p^4 + 3$$.

Khi đó

$$p^4 + 3 = (p^2 - 2p + 2)(p^2 + 2p + 2) - 1 \equiv 0 \pmod{m},$$

suy ra $$m = 1$$ (vô lí do $$m$$ là số nguyên tố).

Do đó $$p^2 - 2p + 2$$ và $$p^4 + 3$$ không có ước chung là số nguyên tố.

Chứng minh tương tự thì $$p^2 + 2p + 2$$ và $$p^4 + 3$$ không có ước chung là số nguyên tố.

Vậy cả ba số $$p^4 + 3$$; $$p^2 - 2p + 2$$; $$p^2 + 2p + 2$$ không có ước chung là số nguyên tố.

Giả sử $$p^4 + 3$$ khi phân tích ra thừa số nguyên tố chỉ có ước nguyên tố duy nhất là $$2$$, tức $$p^4 + 3$$ có dạng $$2^k$$.

Do $$p \ge 3$$ nên $$2^k \ge 84$$, kéo theo $$k \ge 7$$.

Khi đó $$p^4 + 3 = 2^k \equiv 0 \pmod{8}$$, suy ra $$p^4 \equiv 5 \pmod{8}$$, điều này vô lí do $$p^4 \equiv 0, 1 \pmod{8}$$.

Do đó $$p^4 + 3$$ khi phân tích ra thừa số nguyên tố thì có ít nhất một ước nguyên tố là $$2$$ và một ước nguyên tố lẻ khác.

Ta thấy khi phân tích các biểu thức $$p^2 - 2p + 2$$; $$p^2 + 2p + 2$$ mỗi biểu thức đều chứa ít nhất một ước là số nguyên tố lẻ. Kết hợp với $$p^4 + 3$$ có ít nhất một ước nguyên tố là $$2$$ và một ước nguyên tố lẻ khác, do đó tích $$(p^4 + 3)(p^2 - 2p + 2)(p^2 + 2p + 2)$$ chứa ít nhất bốn thừa số nguyên tố phân biệt.

**Nhận xét.** Đây là bài toán hay về suy luận số học liên quan đến số nguyên tố. Đa số các lời giải gửi về tòa soạn đều có hướng làm đúng, một số bạn lập luận còn vắn tắt. Các bạn sau có lời giải đúng, ngắn gọn: *Nguyễn Khôi Nguyên*, 9A1, THCS Yên Phong, Yên Phong; *Nguyễn Tuấn Thành*, 8A1, THCS Nguyễn Đăng Đạo, Kinh Bắc, **Bắc Ninh**; *Tạ Minh Hằng*, 8A6, THCS Yên Lạc, Tam Hồng, **Phú Thọ**; *Võ Hoàng Phúc*, 8A, *Lê Hoàng Quân*, 8B, *Thái Hải Nam*, 8C, THCS Đặng Thai Mai, Trường Vinh; *Đặng Văn Hoàng*, *Nguyễn Phúc Hưng*, 7A1, THCS Quán Hành, Nghi Lộc; *Thái Tùng Quân*, *Cao Phúc*, 8B, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Hoàng Lê Anh Tuấn*, 9A, THCS Hoàng Xuân Hãn, Đức Thọ; *Lê Thị Thanh Bình*, 8A3, *Trần Đình Toại*, 9A2, THCS Lê Văn Thiêm, Thành Sen, **Hà Tĩnh**; *Nguyễn Quý Đức*, 9D, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**.

*HOÀNG LÊ NHẬT TÙNG*

## Bài 8(272+273)

Cho tam giác $$ABC$$ cân tại $$A$$. Trên cạnh $$BC$$ lấy điểm $$D$$ sao cho $$BD : DC = 2 : 1$$. Trên đoạn $$AD$$ lấy điểm $$P$$ sao cho $$\widehat{BPD} = \widehat{BAC}$$. Chứng minh rằng

$$\widehat{DPC} = \frac{1}{2}\widehat{BAC}.$$

**Lời giải.** Kẻ đường thẳng qua $$D$$ song song với $$AC$$ cắt $$AB$$ tại $$M$$. Đường thẳng qua $$M$$ song song với $$BC$$ cắt $$AC$$ tại $$N$$. Gọi $$Q$$ là trung điểm của $$NC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/275/figures/cont-20-fig1.svg" alt="Tam giác cân ABC, D trên BC với BD:DC = 2:1, đường tròn (BMPD) và (CDPN)" loading="lazy">
  <figcaption>Hình vẽ Bài 8(272+273): Kẻ \(DM \parallel AC\), \(MN \parallel BC\) và \(Q\) là trung điểm \(NC\).</figcaption>
</figure>

Ta có $$\frac{AN}{AC} = \frac{AM}{AB} = \frac{DC}{BC} = \frac{1}{3}$$, suy ra $$AN = NQ = QC$$.

Do đó $$\frac{QC}{CA} = \frac{1}{3} = \frac{DC}{BC}$$, dẫn đến $$QD \parallel AB$$.

Lại có $$\widehat{BPD} = \widehat{BAC} = \widehat{BMD}$$ nên tứ giác $$BMPD$$ nội tiếp, dẫn đến $$\widehat{APM} = \widehat{ABC} = \widehat{ACB} = \widehat{ANM}$$, suy ra tứ giác $$AMPN$$ nội tiếp.

Vì các tứ giác $$BMPD$$ và $$AMPN$$ nội tiếp nên tứ giác $$CDPN$$ nội tiếp. Hơn nữa do $$QD = QC = QN$$ nên $$Q$$ là tâm đường tròn ngoại tiếp tứ giác $$CDPN$$.

Do đó ta có

$$\widehat{DPC} = \frac{1}{2}\widehat{DQC} = \frac{1}{2}\widehat{BAC}.$$

**Nhận xét.** Bài toán này không khó nên các bạn tham gia đều đưa ra lời giải đúng. Các bạn sau cho lời giải tốt: *Tạ Minh Hằng*, *Nguyễn Hữu Đức Trí*, 8A6, THCS Yên Lạc, Tam Hồng, **Phú Thọ**; *Đào Duy Thành Công*, *Lê Nguyễn Ngọc Diệp*, 9A1, THCS Lê Văn Thịnh, Gia Bình, **Bắc Ninh**; *Võ Hoàng Phúc*, 8A, *Thái Hải Nam*, 8C, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**; *Trần Đình Toại*, 9A2, THCS Lê Văn Thiêm, Thành Sen, **Hà Tĩnh**; *Nguyễn Gia Hưng*, *Nguyễn Bá Tùng Long*, 9A, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**.

*LƯU CÔNG ĐÔNG*

## Được thưởng kì này — Thi giải toán qua thư

*Nguyễn Duy Hưng*, 7A4, THCS Tam Dương, Tam Dương, **Phú Thọ**; *Đặng Văn Hoàng*, 7A1, THCS Quán Hành, Nghi Lộc; *Thái Hải Nam*, 8C, *Võ Hoàng Phúc*, 8A, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**; *Nguyễn Anh Thư*, 7D, THCS Xuân Diệu, Can Lộc; *Trần Đình Toại*, 9A2, THCS Lê Văn Thiêm, Thành Sen, **Hà Tĩnh**; *Hoàng Nam Anh*, 7A3, THCS Thanh Xuân, Thanh Xuân; *Nguyễn Gia Vĩnh*, 6A1, THCS Phú Đô, Từ Liêm, **Hà Nội**; *Đoàn Bảo Yến*, 6A4, *Đào Duy Thành Công*, 9A1, THCS Lê Văn Thịnh, Gia Bình; *Nguyễn Hoàng Bảo Quyên*, *Nguyễn Trung Dũng*, *Nguyễn Phương Thảo*, *Nguyễn Khánh Chi*, 7A1, *Nguyễn Khôi Nguyên*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**.
