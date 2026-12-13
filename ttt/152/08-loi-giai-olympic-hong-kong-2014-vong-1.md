---
layout: ttt_article
title: "Lời giải đề thi chọn đội tuyển dự thi Olympic Toán quốc tế Hồng Kông năm 2014 (Vòng 1)"
slug: "08-loi-giai-olympic-hong-kong-2014-vong-1"
section: "Nhìn ra thế giới"
author: "ThS. Phùng Kim Dung (Tổ trưởng Toán THPT chuyên Hà Nội - Amsterdam, sưu tầm, dịch và giới thiệu)"
issue: 152
month: 10
year: 2015
magazine_pages: "8–9"
lang: vi
permalink: /ttt/152/08-loi-giai-olympic-hong-kong-2014-vong-1/
---

*(Tiếp theo kì trước)*

**6.** Ta kí hiệu $$R$$, $$Y$$ và $$G$$ thứ tự là các quả bóng màu đỏ, vàng và xanh lá cây. Gọi một nhóm là "đồng màu" nếu tất cả các quả bóng trong nhóm đó cùng màu. Ta chia làm các trường hợp sau:

- Có ba nhóm đồng màu: Có một cách chia.
- Có hai nhóm đồng màu: Trường hợp này không xảy ra (vì nếu có hai nhóm đồng màu thì nhóm thứ ba cũng là nhóm đồng màu).
- Có một nhóm đồng màu: Có ba cách chia, chính là số cách chọn ra một màu làm nhóm đồng màu, với mỗi cách chọn đó chỉ có một cách chia các quả bóng có hai màu còn lại.
- Không có nhóm đồng màu nào: Có hai cách chia mà mỗi nhóm chỉ có một quả bóng màu $$R$$ ($$\{RYG, RYG, RYG\}$$; $$\{RYG, RYY, RGG\}$$). Các cách chia nhóm có dạng $$\{RRX, RXX, XXX\}$$ với $$X$$ là $$Y$$ hoặc $$G$$; $$RRX$$ thì có hai cách chọn $$X$$; $$RXX$$ có hai cách chọn $$XX$$ (vì sau khi chọn $$RRY$$ chúng ta có thể chọn $$RYG$$ hoặc $$RGG$$ mà không chọn $$RYY$$). Do đó trong trường hợp này có $$2 + 2 \cdot 2 = 6$$ cách.

Vậy số cách chia nhóm là $$1 + 0 + 3 + 6 = 10$$.

**7.**

<figure class="ttt-figure"><img src="/public/ttt/152/figures/p08-fig1.svg" alt="Tam giác ABC với điểm P nằm trong và D là tâm đường tròn ngoại tiếp tam giác BPC"><figcaption>Hình vẽ bài 7: \(D\) là tâm đường tròn ngoại tiếp tam giác \(BPC\).</figcaption></figure>

Gọi $$D$$ là tâm đường tròn ngoại tiếp tam giác $$BPC$$.

Ta có $$\widehat{PDB} = 2\widehat{PCB} = 60^\circ$$ và $$DB = DP$$.

Tam giác $$BDP$$ đều nên ta có

$$\widehat{APD} = 360^\circ - 150^\circ - 60^\circ = 150^\circ = \widehat{APB}.$$

Mặt khác $$PB = PD$$ nên $$\triangle APB = \triangle APD$$.

Hơn nữa, từ $$AD = AB = AC$$ và $$DB = DC$$, ta có $$\triangle ABD = \triangle ACD$$.

Từ đó suy ra $$\widehat{BAP} = \widehat{DAP}$$ và $$\widehat{BAD} = \widehat{CAD}$$.

Do đó $$\widehat{BAP} = \dfrac{1}{3}\widehat{CAP} = 13^\circ$$.

**8.** Trước hết ta có nhận xét nếu trong các số chọn ra có cặp số $$\{\overline{AB}, \overline{BA}\}$$ với $$1 \le A < B \le 9$$ hoặc có một trong $$9$$ số $$11, 22, 33, \dots, 99$$ thì ta luôn chọn ra được một dãy "con rồng".

Có tất cả $$C_9^2 = 45$$ số có hai chữ số mà chữ số hàng chục lớn hơn chữ số hàng đơn vị, giả sử trong các số đó có $$n$$ số nào đó lập thành một dãy "con rồng" là $$\{\overline{A_1A_2}, \overline{A_2A_3}, \overline{A_3A_4}, \dots, \overline{A_nA_1}\}$$ với $$A_1 > A_2 > A_3 > \dots > A_n > A_1$$ (vô lí).

Vậy ta phải chọn ra ít nhất $$46$$ số có hai chữ số để tồn tại hai số $$\overline{AB}$$ và $$\overline{BA}$$, có thể thành lập một dãy "con rồng".

**9.** Chú ý rằng $$2^n$$ chia cho $$3$$ dư $$1$$ khi $$n$$ chẵn và dư $$2$$ khi $$n$$ lẻ.

Do đó $$\left[\dfrac{2^n}{3}\right] = \dfrac{2^n - 1}{3}$$ khi $$n$$ chẵn và $$\left[\dfrac{2^n}{3}\right] = \dfrac{2^n - 2}{3}$$ khi $$n$$ lẻ.

Do đó

$$\begin{aligned}
S &= \left[\dfrac{1}{3}\right] + \left[\dfrac{2}{3}\right] + \left[\dfrac{2^2}{3}\right] + \dots + \left[\dfrac{2^{2014}}{3}\right] \\
&= 0 + \left(\dfrac{2 - 2}{3} + \dfrac{2^2 - 1}{3}\right) + \left(\dfrac{2^3 - 2}{3} + \dfrac{2^4 - 1}{3}\right) + \dots + \left(\dfrac{2^{2013} - 2}{3} + \dfrac{2^{2014} - 1}{3}\right) \\
&= \left(\dfrac{2}{3} + \dfrac{2^2}{3} - 1\right) + \left(\dfrac{2^3}{3} + \dfrac{2^4}{3} - 1\right) + \dots + \left(\dfrac{2^{2013}}{3} + \dfrac{2^{2014}}{3} - 1\right) \\
&= \left(\dfrac{2}{3} + \dfrac{2^2}{3} + \dfrac{2^3}{3} + \dots + \dfrac{2^{2014}}{3}\right) - 1007 = \dfrac{2^{2015} - 2}{3} - 1007.
\end{aligned}$$

Hai chữ số tận cùng của một lũy thừa của $$2$$ chỉ có thể là $$02, 04, 08, 16, 32, 64, 28, 56, 12, 24, 48, 96, 92, 84, 68, 36, 72, 44, 88, 76, 52, 04, 08, \dots$$ Dãy số trên lặp đi lặp lại với chu kì là $$20$$. Do đó hai chữ số tận cùng của $$2^{2015}$$ giống hai chữ số tận cùng của $$2^{15}$$ và là $$68$$.

Đặt $$2^{2015} - 2 = 100k + 66$$. Vì $$\dfrac{2^{2015} - 2}{3}$$ là số nguyên, $$k$$ là bội số của $$3$$ hay $$k = 3m$$.

Vậy hai chữ số cuối cần tìm là hai chữ số cuối của $$100m + 22 - 7$$ và bằng $$15$$.

**10.**

<figure class="ttt-figure"><img src="/public/ttt/152/figures/p09-fig1.svg" alt="Tam giác ABC với đường tròn ngoại tiếp tam giác CBD và các điểm E1, E2 trên cạnh AC"><figcaption>Hình vẽ bài 10: Đường tròn ngoại tiếp tam giác \(CBD\) cắt cạnh \(AC\) tại \(E_2\).</figcaption></figure>

- Nếu $$ED = EC$$, ta gọi $$E_1$$ là điểm trên $$AC$$ thỏa mãn $$E_1D = E_1C$$. Khi đó $$BE_1$$ là đường trung trực của $$DC$$. Vì $$BE_1$$ là tia phân giác của $$\widehat{CBA}$$ nên ta có

$$\dfrac{AE_1}{E_1C} = \dfrac{AB}{BC} = \dfrac{13}{7} \quad \text{hay} \quad \dfrac{AE_1}{AC} = \dfrac{AE_1}{AE_1 + E_1C} = \dfrac{13}{20}.$$

Đặt $$AC = b$$ thì $$AE_1 = \dfrac{13b}{20}$$.

- Nếu $$ED \ne EC$$ thì $$EB$$ là tia phân giác của $$\widehat{DEC}$$ nên tia $$EB$$ cắt đường tròn ngoại tiếp tam giác $$CED$$ tại điểm nằm trên đường trung trực của $$CD$$, đó chính là điểm $$B$$. Do đó $$E$$ là giao điểm của đường tròn ngoại tiếp tam giác $$CBD$$ và cạnh $$AC$$. Gọi $$E_2$$ là giao điểm của đường tròn ngoại tiếp tam giác $$CBD$$ và cạnh $$AC$$.

Ta có $$\triangle ABE_2 \backsim \triangle ACD$$ nên $$AE_2 \times AC = AD \times AB$$ và

$$AE_2 = \dfrac{AD \times AB}{AC} = \dfrac{(13 - 7) \cdot 13}{b} = \dfrac{78}{b}.$$

Vậy tích cần tìm là $$\dfrac{13b}{20} \times \dfrac{78}{b} = \dfrac{507}{10}$$.

**11.** Ta có $$2013 \times 2014 = 2 \times 3 \times 11 \times 19 \times 53 \times 61$$. Đây là tích của $$6$$ số nguyên tố khác nhau và ta chia các số đó thành $$3$$ nhóm. Ví dụ $$\{2, 3, 11\}$$, $$\{19, 53\}$$ và $$\{61\}$$ là một cách chia nhóm có dạng ($$3$$ số, $$2$$ số, $$1$$ số), tương ứng ta được tích các số trong nhóm là $$66, 1007$$ và $$61$$. Ta có $$a = 61$$, $$b = 66$$ và $$c = 1007$$. Ta xét các trường hợp sau:

- TH1. Các số nguyên tố được chia thành ba nhóm ($$4$$ số, $$1$$ số, $$1$$ số). Số cách chọn hai số ở hai nhóm có $$1$$ phần tử là $$C_6^2 = 15$$.
- TH2. Các số nguyên tố được chia thành ba nhóm ($$3$$ số, $$2$$ số, $$1$$ số). Có $$6$$ cách chọn một số và có $$C_5^2 = 10$$ cách chọn $$2$$ số trong $$5$$ số còn lại, do đó trường hợp này có $$6 \cdot 10 = 60$$ cách chọn.
- TH3. Các số nguyên tố được chia thành ba nhóm ($$2$$ số, $$2$$ số, $$2$$ số). Có $$5$$ cách để chọn một số cùng nhóm với $$2$$, có $$3$$ cách để chọn hai nhóm còn lại. Do đó trường hợp này có $$3 \cdot 5 = 15$$ cách chọn.

Vậy số cách chọn là $$15 + 60 + 15 = 90$$.

**12.** Ta có $$x^3 - 1 = (x - 1)(x^2 + x + 1)$$ chia hết cho $$x^2 + x + 1$$. Ta xét các trường hợp sau:

- TH1. $$n = 3k$$, ta có $$x^{2n} + x^n + 1 = (x^3)^{2k} - 1 + (x^3)^k - 1 + 3$$ chia cho $$x^2 + x + 1$$ dư $$3$$.
- TH2. $$n = 3k + 1$$, ta có $$x^{2n} + x^n + 1 = x^2\left[(x^3)^{2k} - 1\right] + x\left[(x^3)^k - 1\right] + (x^2 + x + 1)$$ chia hết cho $$x^2 + x + 1$$.
- TH2. $$n = 3k + 2$$, ta có $$x^{2n} + x^n + 1 = x^4\left[(x^3)^{2k} - 1\right] + x^2\left[(x^3)^k - 1\right] + (x^4 + x^2 + 1)$$ chia hết cho $$x^2 + x + 1$$ vì $$x^4 + x^2 + 1 = (x^2 + x + 1)(x^2 - x + 1)$$.

Vậy tổng các số $$n$$ thỏa mãn điều kiện đề bài là

$$(1 + 2 + \dots + 2014) - (3 + 6 + \dots + 2013) = \dfrac{(1 + 2014) \times 2014}{2} - \dfrac{(3 + 2013) \times 671}{2} = 1352737.$$

*(Kì sau đăng tiếp)*
