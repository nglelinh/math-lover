---
layout: ttt_article
title: "Mở rộng định lí Napoléon"
slug: "09-mo-rong-dinh-li-napoleon"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "Đào Thanh Oai (Kiến Xương, Thái Bình)"
issue: 146
month: 4
year: 2015
magazine_pages: "22–23"
lang: vi
permalink: /ttt/146/09-mo-rong-dinh-li-napoleon/
---

Tam giác đều và hình vuông là những hình có nhiều điều thú vị để khám phá. Bài viết này sẽ giới thiệu đến các bạn một số định lí xoay quanh hai hình này. Đầu tiên phải kể đến là định lí được đặt theo tên Hoàng đế Napoléon Bonaparte (1769 – 1821) của nước Pháp.

**Định lí Napoléon.** *Dựng ra phía ngoài (hoặc vào trong) $$\triangle ABC$$ ba tam giác đều $$ABC_0, BCA_0, CAB_0$$. Khi đó tâm ba tam giác vừa dựng được là các đỉnh của một tam giác đều, gọi là tam giác Napoléon ngoài (hoặc trong).*

**Lưu ý.** $$\triangle ABC_0$$ gọi là dựng ra ngoài (hoặc vào trong) $$\triangle ABC$$ nếu $$C_0, C$$ nằm khác phía (hoặc cùng phía) với $$AB$$.

<figure class="ttt-fig"><img src="{{ '/public/ttt/146/figures/napoleon-theorem.svg' | relative_url }}" alt="Định lí Napoléon"><figcaption>Định lí Napoléon: tâm ba tam giác đều dựng ra phía ngoài \(\triangle ABC\) tạo thành một tam giác đều.</figcaption></figure>

Đây là một trong những định lí đẹp trong hình học cổ điển. Nó thu hút được sự quan tâm nghiên cứu của nhiều người và đã có nhiều cách chứng minh. Một số định lí nổi tiếng khác đã được lấy cảm hứng từ định lí Napoléon như **định lí Van Aubel** với nội dung là: *Dựng ra ngoài một tứ giác bất kì các hình vuông thì đoạn thẳng nối tâm của hai hình vuông trên hai cạnh đối diện vuông góc và bằng nhau*, hay **định lí Thébault** với nội dung là: *Dựng ra ngoài một hình bình hành các hình vuông thì tâm của các hình vuông này là các đỉnh của một hình vuông*.

<figure class="ttt-fig"><img src="{{ '/public/ttt/146/figures/van-aubel-theorem.svg' | relative_url }}" alt="Định lí Van Aubel"><figcaption>Định lí Van Aubel: hai đoạn thẳng nối tâm các cặp hình vuông đối diện bằng nhau và vuông góc với nhau.</figcaption></figure>

<figure class="ttt-fig"><img src="{{ '/public/ttt/146/figures/thebault-theorem.svg' | relative_url }}" alt="Định lí Thébault"><figcaption>Định lí Thébault: tâm bốn hình vuông dựng ra ngoài một hình bình hành là bốn đỉnh của một hình vuông.</figcaption></figure>

Một nghiên cứu khác có lẽ cũng được lấy cảm hứng từ định lí này do Ludwig Kiepert đề xuất.

**Định lí Kiepert.** *Dựng ra phía ngoài (hoặc vào trong) $$\triangle ABC$$ ba tam giác $$ABC_0, BCA_0, CAB_0$$ tương ứng cân tại $$C_0, A_0, B_0$$ và đồng dạng với nhau. Khi đó $$AA_0, BB_0, CC_0$$ đồng quy tại điểm $$K$$, gọi là điểm Kiepert.*

Khi $$\triangle ABC_0$$ vuông cân hoặc đều thì điểm $$K$$ tương ứng gọi là điểm Vecten, điểm Fermat.

Khi các đỉnh $$A_0, B_0, C_0$$ thay đổi, ta có các điểm Kiepert tương ứng. Tập hợp các điểm Kiepert gọi là đường hyperbol Kiepert. Đây là một đường cong có thể biểu diễn bởi phương trình $$y = m/x$$.

<figure class="ttt-fig"><img src="{{ '/public/ttt/146/figures/kiepert-hyperbola.svg' | relative_url }}" alt="Định lí Kiepert và đường hyperbol Kiepert"><figcaption>Đường hyperbol Kiepert đi qua ba đỉnh \(A, B, C\), điểm Fermat \(F\) và điểm Vecten \(V\).</figcaption></figure>

Từ định lí Kiepert, ta thấy các đường thẳng nối các đỉnh của $$\triangle ABC$$ và các đỉnh tương ứng của tam giác Napoléon đồng quy. Điểm đồng quy này gọi là điểm Napoléon. Hai điểm Napoléon của $$\triangle ABC$$ tất nhiên nằm trên đường hyperbol Kiepert. Ta cũng thấy các đỉnh $$A_0, B_0, C_0$$ tương ứng nằm trên các đường trung trực của $$BC, CA, BA$$. Nếu vẽ hình và quan sát, ta có thể nhận thấy điểm Napoléon ngoài, điểm Fermat ngoài và tâm đường tròn ngoại tiếp $$\triangle ABC$$ thẳng hàng. Tương tự, điểm Napoléon trong, điểm Fermat trong và tâm đường tròn ngoại tiếp $$\triangle ABC$$ cũng thẳng hàng. Các tính chất liên quan đến các điểm Napoléon và điểm Fermat, các bạn có thể xem tại [5] [6] [7] [8].

Từ các quan sát trên, tác giả tìm ra một vấn đề mở rộng định lí Napoléon như sau.

**Vấn đề 1.** *Cho $$\triangle ABC$$. $$F$$ là điểm Fermat, $$K$$ là điểm Kiepert. $$P$$ là điểm nằm trên đường thẳng $$FK$$. $$A_1$$ là giao điểm của $$AK$$ và đường thẳng qua $$P$$ vuông góc với $$BC$$. Định nghĩa $$B_1, C_1$$ tương tự. Khi đó tam giác $$A_1B_1C_1$$ đều.*

<figure class="ttt-fig"><img src="{{ '/public/ttt/146/figures/napoleon-problem-1.svg' | relative_url }}" alt="Minh họa Vấn đề 1"><figcaption>Vấn đề 1: Với \(P \in FK\), tam giác \(A_1B_1C_1\) là tam giác đều.</figcaption></figure>

## Hai vấn đề của mở rộng định lí Napoléon

Ta biết rằng, với mỗi $$\triangle ABC$$ và một điểm $$P$$ thì tam giác tạo bởi các hình chiếu của $$P$$ trên ba cạnh của $$\triangle ABC$$ gọi là tam giác bàn đạp của điểm $$P$$, tam giác tạo bởi các giao điểm của đường thẳng nối $$P$$ với đỉnh và cạnh đối diện gọi là tam giác Cevian của điểm $$P$$.

Người ta tìm được hai điểm $$P$$ thỏa mãn tính chất tam giác bàn đạp của điểm đó là một tam giác đều, gọi là điểm Isodynamic. Các điểm này là điểm liên hợp đẳng giác của điểm Fermat. Nghĩa là điểm $$I$$ và $$F$$ đối xứng nhau qua các đường phân giác của $$\triangle ABC$$.

Việc dựng điểm $$P$$ sao cho tam giác Cevian của nó là một tam giác đều thì khó hơn. Nó được giới thiệu tại Problem 10358 của tạp chí *American Mathematical Monthly*, được đề xuất bởi Jiang Huanxin và David Goering.

Tác giả đặt câu hỏi là tìm một điểm sao cho điểm đối xứng của nó qua ba cạnh của $$\triangle ABC$$ là một tam giác đều. Tác giả tìm được điểm đó chính là hai điểm Isodynamic. Việc chứng minh điều này dựa vào tính chất tam giác này là vị tự của tam giác đều bàn đạp của hai điểm đó. Nếu như dừng lại ở đây thì kết quả trở nên hết sức bình thường. Nhưng điều đặc biệt là: *Các đường thẳng nối các đỉnh của tam giác đều bàn đạp này với các đỉnh tương ứng của $$\triangle ABC$$ lại đồng quy tại điểm Fermat.* Do các đỉnh của tam giác đều này được xác định là đối xứng của điểm Isodynamic qua ba cạnh của $$\triangle ABC$$. Suy ra: *Các đường thẳng nối điểm Isodynamic với ba đỉnh của tam giác đều đó vuông góc với ba cạnh tương ứng của $$\triangle ABC$$.*

**Vấn đề 2.** *Cho $$\triangle ABC$$. $$F$$ là điểm Fermat. $$I$$ là điểm liên hợp đẳng giác của $$F$$. $$P$$ là điểm nằm trên đường thẳng $$FI$$. $$A_2$$ là giao điểm của $$AF$$ với đường thẳng qua $$P$$ vuông góc với $$BC$$. Định nghĩa $$B_2, C_2$$ tương tự. Khi đó $$\triangle A_2B_2C_2$$ đều.*

<figure class="ttt-fig"><img src="{{ '/public/ttt/146/figures/napoleon-problem-2.svg' | relative_url }}" alt="Minh họa Vấn đề 2"><figcaption>Vấn đề 2: Với \(P \in FI\), tam giác \(A_2B_2C_2\) là tam giác đều.</figcaption></figure>

Hai vấn đề trên đã được tác giả đăng tại [10][11].

## Tham khảo

1. Coxeter, H. S. M.; Greitzer, S. L. (1967). *Geometry Revisited*. New Mathematical Library 19. Washington, D.C.: Mathematical Association of America, pp. 60–65. ISBN 978-0-88385-619-2.
2. H. S. M. Coxeter, *Introduction to Geometry*, John Wiley & Sons, NY, 1961.
3. J. Baker, *Napoleon's Theorem and Beyond*, Spreadsheets in Education.
4. D. Gale, *Tracking the Automatic Ant*, Springer-Verlag, 1998.
5. `http://faculty.evansville.edu/ck6/encyclopedia/ETC.html#X13`
6. `http://faculty.evansville.edu/ck6/encyclopedia/ETC.html#X14`
7. `http://faculty.evansville.edu/ck6/encyclopedia/ETC.html#X17`
8. `http://faculty.evansville.edu/ck6/encyclopedia/ETC.html#X18`
9. Jiang Huanxin and David Goering, Problem 10358 and Solution, "Equilateral cevian triangles," *American Mathematical Monthly* 104 (1997) 567–570 [proposed 1994].
10. T. O. Dao, *Advanced Plane Geometry*, message 2261, January 24, 2014.
11. T. O. Dao, *Advanced Plane Geometry*, message 2267, January 25, 2014.
