---
layout: ttt_article
title: "Số học và những chú thỏ"
issue: "180-181"
section: "Toán học & đời sống"
author: "PGS. TS. Lê Quốc Hán (Khoa Toán, Đại học Vinh, Nghệ An)"
pages: "59–60"
order: 59
---

**1.** Leonardo Fibonacci (1170 – 1250) là nhà toán học thiên tài Italia thời trung cổ. Ông đã để lại nhiều tác phẩm giá trị cho kho tàng toán học nhân loại. Nổi bật nhất là tác phẩm *Liber Abaci* được hoàn thành vào năm 1202. Trong tác phẩm này ông trình bày nhiều kết quả sâu sắc về số học và đại số sơ cấp, vượt quá tầm hiểu biết của các học giả cùng thời.

**2.** Một trong những bài toán được trình bày trong tác phẩm *Liber Abaci* là bài toán sau đây về những chú thỏ.

**Bài toán 1.** *Một cặp thỏ mỗi tháng sinh một lần, cho một cặp thỏ con (một đực, một cái). Mỗi cặp thỏ con mới sinh ra sau hai tháng lại bắt đầu sinh một cặp thỏ con nữa..., và giả sử tất cả các thỏ sinh ra đều sống. Hỏi nếu một cặp thỏ con nuôi từ tháng giêng và đẻ con vào tháng hai thì cuối năm sẽ có bao nhiêu cặp thỏ tất cả?*

Sử dụng ngôn ngữ toán học ngày nay, có thể trình bày lời giải của Fibonacci như sau.

Kí hiệu $$f_n$$ là cặp thỏ có được sau tháng thứ $$n$$ kể từ đầu năm.

Trong tháng giêng có một cặp thỏ, $$f_1 = 1$$. Vào đầu tháng hai, cặp thỏ này đẻ ra một cặp thỏ mới. Vậy trong tháng hai có hai cặp thỏ, $$f_2 = 2$$. Vào đầu tháng thứ ba, cặp thỏ đầu tiên đẻ ra cặp thỏ thứ ba, còn cặp thỏ thứ hai mới một tháng tuổi nên chưa đẻ được. Vậy $$f_3 = 3$$. Sau tháng thứ $$n + 1$$ sẽ có $$f_n$$ cặp thỏ ban đầu cộng thêm $$f_{n-1}$$ số cặp thỏ sau tháng thứ $$n - 1$$ đẻ ra, vậy $$f_{n+1} = f_n + f_{n-1}$$. $$(1)$$

Dùng công thức $$(1)$$, tính được: $$f_4 = f_3 + f_2 = 3 + 2 = 5$$, $$f_5 = f_4 + f_3 = 5 + 3 = 8$$, $$f_6 = 13$$, $$f_7 = 21$$, $$f_8 = 34$$, $$f_9 = 55$$, $$f_{10} = 89$$, $$f_{11} = 144$$, $$f_{12} = 233$$.

Như vậy cuối năm có tất cả $$233$$ cặp thỏ.

**3.** Từ lời giải bài toán trên, ta đưa ra định nghĩa:

Dãy số $$f_n$$ thỏa mãn các điều kiện $$f_0 = f_1 = 1$$, $$f_2 = 2$$, $$f_{n+1} = f_n + f_{n-1}$$ với $$n \ge 2$$ được gọi là *dãy số Fibonacci*.

Bằng phương pháp quy nạp theo $$n$$ ta chứng minh dãy Fibonacci được cho bởi công thức

$$f_n = \frac{1}{\sqrt{5}} \left[ \left( \frac{1 + \sqrt{5}}{2} \right)^n - \left( \frac{1 - \sqrt{5}}{2} \right)^n \right], \quad n \ge 1. \quad (2)$$

Sử dụng công thức $$(1)$$ hoặc $$(2)$$, ta chứng minh được nhiều tính chất thú vị của dãy Fibonacci: Chẳng hạn, giả sử $$f_n$$ là dãy Fibonacci.

Chứng minh rằng $$f_0^2 + f_1^2 + \dots + f_n^2 = f_n f_{n+1}$$.

- Chú ý rằng từ công thức $$(2)$$ ta nhận được công thức $$\frac{f_{n+1}}{f_n} = \frac{1 + \sqrt{5}}{2} \approx 1{,}61803398$$. Với giả thiết như ở bài toán, các thế hệ của loài thỏ tăng lên theo mỗi cặp thỏ là $$\varphi \approx 1{,}618$$ bố mẹ, chứ không phải là $$\frac{3}{2} = 1{,}5$$ như nhiều người nghĩ!
- Những kết quả nghiên cứu khoa học gần đây cho thấy dãy Fibonacci xuất hiện khá nhiều trong các bí mật của tự nhiên. Chẳng hạn thông thường một tế bào tự phân đôi thành hai tế bào giống nhau. Tuy nhiên cũng có ngoại lệ. Các thí nghiệm của Amar Klar làm ở Trung tâm nghiên cứu y học Maryland Hoa Kỳ cho thấy đối với loài giun tròn, hai tế bào đó không giống nhau. Một tế bào cái phải mất một thời gian lâu hơn mới có khả năng tự phân chia ra so với tế bào cái kia. Và số tế bào ở những thế hệ khác nhau của loài giun tròn này là $$f_n$$.

**4.** Dãy Fibonacci xuất hiện khá nhiều trong tự nhiên.

- Các nhà sinh vật học đã lập luận về sự sinh trưởng của các cành trên một cây non như sau: Một cây non sau hai năm mọc ra một cành mới, năm thứ ba cành mới chưa sinh trưởng còn cành cũ đâm chồi, sau đó cành cũ đâm chồi cùng với cành đã “nghỉ ngơi” một năm để sinh trưởng, cành mới sinh năm sau đó thì năm sau nghỉ ngơi để sau đó sinh trưởng... Quy luật này trong sinh học gọi là *Định luật Lut Weige*. Căn cứ vào quy luật này, số lượng của một cành cây qua các năm chính là dãy số Fibonaci: $$1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, \dots$$
- Một bài toán khác liên quan đến “Dòng họ của loài ong”: *Ong cái có cả bố, mẹ. Ong đực chỉ có mẹ. Vậy một con ong đực có bao nhiêu tổ tiên ở đời thứ 10?*

Một con ong đực chỉ có $$1$$ ong mẹ, $$2$$ ong ông bà ($$1$$ ong đực, $$1$$ ong cái), $$3$$ ong cụ cố ($$1$$ ong đực, $$2$$ ong cái), $$5$$ ong cụ kị ($$2$$ ong đực, $$3$$ ong cái)... Gọi $$n$$ là thế hệ thứ $$n$$ về trước và $$f_n$$ là số tổ tiên thì ta có $$f_1 = 1$$, $$f_2 = 2$$, $$f_3 = 3$$, $$f_4 = 5$$. Nếu quy ước $$f_0 = 1$$ thì ta nhận được công thức truy hồi $$f_0 = 1$$, $$f_1 = 2$$, $$f_n = f_{n-1} + f_{n-2}$$ với $$n = 2, 3, \dots$$ Đây chính là dãy Fibonacci đề cập ở trên. Nói riêng, $$f_{10} = 89$$. Như vậy một con ong đực đến đời thứ 10 có $$89$$ tổ tiên (!).

**5.** Dãy Fibonacci liên quan chặt chẽ với số $$\frac{\sqrt{5} - 1}{2}$$. Số này được gọi là *Tỉ số vàng* và được kí hiệu bởi $$\varphi$$; $$\varphi = \frac{\sqrt{5} - 1}{2} \approx 0{,}618$$.

Ngoài ra, $$\varphi$$ cũng là số đo cạnh của thập giác đều nội tiếp đường tròn bán kính bằng $$1$$.

- Trong kiến trúc người ta cho rằng hình chữ nhật có tỉ số chiều rộng và chiều dài bằng $$\varphi$$ là hình chữ nhật cân đối nhất. Nó được gọi là “hình chữ nhật vàng”.
- Một vài ví dụ khác: Điện thờ Parthenon ở thành phố Athens (Hy Lạp) hay Kim tự tháp vĩ đại ở Giza (Ai Cập) được xây dựng từ khoảng 4000 năm trước Công nguyên đều có tỉ số giữa chiều cao của một mặt với nửa cạnh đáy là tỉ số vàng.

Dãy Fibonacci có nhiều ứng dụng đến nỗi năm 1963 một *Hiệp hội Fibonacci* được thành lập và xuất bản Tập san *Fibonacci Quarterly* ra ba tháng một kì và đang duy trì đến tận bây giờ.
