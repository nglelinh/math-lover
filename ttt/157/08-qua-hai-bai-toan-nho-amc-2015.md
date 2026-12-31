---
layout: ttt_article
title: "Qua hai bài toán nhỏ trong cuộc thi Toán Australia AMC năm 2015"
issue: "157"
order: 80
pages: "8–9"
section: "Nhìn ra thế giới"
author: "Tạ Ngọc Trí"
---

Chúng ta xét hai bài toán sau đây trong các bài thi AMC (Australian Mathematics Competition) năm 2015 cho học sinh các nhóm lớp 7–8 và 9–10. Đối với mỗi bài toán chúng ta sẽ cùng thảo luận về phương pháp dạy và học khi tìm lời giải. Qua đây chúng ta cũng có thể thấy được "dạng" toán mà các cuộc thi tìm kiếm tài năng toán học kiểu như AMC thường sử dụng.

**Bài toán 1** *(Câu hỏi 29, AMC 2015 dành cho lớp 7–8)*

*Zoltan has a list of whole numbers, all larger than 0 but smaller than 1000. He notices that every number in his list is either one-third of another number in the list or three times another number in the list. What is the largest number of different whole numbers that can be on Zoltan's list?*

*Bài dịch sang tiếng Việt:*

*Zoltan có một dãy các số tự nhiên, các số trong dãy đều lớn hơn 0 nhưng nhỏ hơn 1000. Cậu ấy nhận thấy rằng mỗi số trong dãy hoặc là bằng $$\frac{1}{3}$$ của một số khác trong dãy, hoặc là gấp ba lần một số khác trong dãy. Hỏi số lượng nhiều nhất các số tự nhiên trong dãy của Zoltan có thể có là bao nhiêu?*

Qua bài toán này học sinh được rèn luyện, phát triển kĩ năng phân tích, khám phá, suy luận. Chúng tôi xin đề xuất một cách sau đây để thực hiện mục tiêu đó: hãy nghiên cứu từ các trường hợp đơn giản!

- *Trường hợp đơn giản thứ nhất*

Trước hết, chúng ta yêu cầu học sinh nghiên cứu bài toán khi dãy của Zoltan gồm các số lớn hơn 0 *nhưng nhỏ hơn 10*.

Hãy đặt ra các câu hỏi để khám phá: Nếu muốn số 1 nằm trong dãy của Zoltan thì số nào cũng phải (có thể) nằm trong dãy đó? Tương tự như vậy đối với số 2, 3, ..., cụ thể:

Sự xuất hiện của số 1 trong dãy sẽ dẫn đến số 3 phải nằm trong dãy;

Sự xuất hiện của số 2 trong dãy sẽ dẫn đến số 6 phải nằm trong dãy;

Sự xuất hiện của số 3 trong dãy sẽ dẫn đến số 9 có thể nằm trong dãy;

Số 4 không thể nằm trong dãy vì không có số nguyên nào bằng $$\frac{1}{3}$$ của 4 và ba lần của 4 vượt quá 10;

Tương tự số 5, 7, 8 không thể nằm trong dãy.

Số 6, 9 có thể nằm trong dãy (nếu có số 2, 3 nằm trong dãy).

Từ đó đối với trường hợp này dãy số nhiều nhất của Zoltan là 1, 2, 3, 6, và 9. Tức là trong trường hợp này dãy của Zoltan có nhiều nhất là 5 phần tử!

- *Trường hợp đơn giản thứ hai*

Chúng ta yêu cầu học sinh nghiên cứu bài toán khi dãy của Zoltan gồm các số lớn hơn 0 *nhưng nhỏ hơn 100*.

Tương tự như trên đặt ra các câu hỏi để học sinh khám phá: Nếu muốn số 1 nằm trong dãy của Zoltan thì những số nào cũng phải (có thể) nằm trong dãy đó? Tương tự như vậy đối với số 2, ...

Sau mỗi lần trả lời các câu hỏi đó dãy của Zoltan lại được làm "giàu" lên, cụ thể:

Sự xuất hiện của số 1 trong dãy sẽ dẫn đến số 3 phải nằm trong dãy;

Sự xuất hiện của số 2 trong dãy sẽ dẫn đến số 6 phải nằm trong dãy;

Sự xuất hiện của số 3 trong dãy sẽ dẫn đến số 9 có thể nằm trong dãy;

...

Sự xuất hiện của số 33 trong dãy sẽ dẫn đến số 99 có thể nằm trong dãy;

Số 34 không thể nằm trong dãy vì không có số nguyên nào bằng $$\frac{1}{3}$$ của 34 và ba lần của 34 vượt quá 100;

Tương tự số 35 không thể nằm trong dãy;

Tuy nhiên số 36 có thể nằm trong dãy (nếu có số 12 nằm trong dãy);

...

Như vậy các số lớn hơn 33 (từ 34 trở đi) sẽ không thể nằm trong dãy của Zoltan nếu số đó không chia hết cho 3, còn các số chia hết cho 3 có thể nằm trong dãy đó (vì có thể lấy trong dãy số là $$\frac{1}{3}$$ số đó!).

Như vậy dãy của Zoltan nhiều nhất sẽ có các số $$1, 2, 3, \ldots, 33, 36, 39, \ldots, 99$$. Như vậy dãy đó nhiều nhất có $$33 + (99 - 36) : 3 + 1 = 33 + 21 + 1 = 55$$ số.

- *Trở lại bài toán 1*

Từ những gì đã tìm được có thể thấy Zoltan có thể có dãy với các số $$1, 2, 3, 4, \ldots, 333, 336, 339, \ldots, 999$$. Tức là tất cả các số từ 1 đến 333 và các số chia hết cho 3 kể từ số 334.

Trường hợp đó dãy sẽ có $$333 + (999 - 336) : 3 + 1 = 555$$ số.

**Bài toán 2** *(Câu hỏi 27, AMC 2015 dành cho lớp 9–10)*

*How many positive integers $$n$$ less than 2015 have the property that $$\frac{1}{3} + \frac{1}{n}$$ can be simplified to a fraction with denominator less than $$n$$?*

*Bài dịch sang tiếng Việt:*

*Có bao nhiêu số nguyên dương $$n$$ nhỏ hơn 2015 có tính chất là $$\frac{1}{3} + \frac{1}{n}$$ rút gọn được thành một phân số với mẫu số nhỏ hơn $$n$$?*

Ta lại xuất phát từ các trường hợp đơn giản hơn để có hướng giải quyết.

- *Trường hợp đơn giản thứ nhất*

Có bao nhiêu số nguyên dương $$n$$ nhỏ hơn 10 có tính chất là $$\frac{1}{3} + \frac{1}{n}$$ biểu diễn thành một phân số tối giản với mẫu nhỏ hơn $$n$$?

Bằng cách lần lượt xét các số $$1, 2, 3, \ldots, 9$$ chúng ta thấy bài toán chỉ có thể được thỏa mãn khi $$n = 6$$ (khi đó chúng ta được kết quả của phép cộng hai phân số trên là $$\frac{1}{2}$$).

Khi thay như vậy bài toán này được thỏa mãn nếu phân số có dạng $$\frac{n + 3}{3n}$$ và giản ước được cho một thừa số chung lớn hơn 3, tức là tử số và mẫu số có thừa số chung lớn hơn 3. Đối với trường hợp đang xét điều đó xảy ra khi $$n = 6$$ và thừa số chung đó là 9.

- *Trường hợp đơn giản thứ hai*

Có bao nhiêu số nguyên dương $$n$$ nhỏ hơn 30 có tính chất là $$\frac{1}{3} + \frac{1}{n}$$ biểu diễn thành một phân số tối giản với mẫu nhỏ hơn $$n$$?

Đối với trường hợp này chúng ta chỉ cần xét thêm các trường hợp $$n = 10, 11, \ldots, 29$$ và thấy chỉ có được thêm khi $$n = 15$$ và $$n = 24$$. Như vậy trường hợp này chúng ta có 3 đáp số là 6, 15 và 24 và thừa số chung đó cũng là 9.

- *Trở lại bài toán 2*

Đến đây chúng ta đã có thể dự đoán rằng có thể chỉ các giá trị của $$n$$ là $$6, 15, 24, \ldots$$ thì bài toán mới được thỏa mãn và thừa số chung của cả tử số và mẫu số của phân số có dạng nêu trên là 9.

Dãy số $$6, 15, 24, \ldots$$ có tính chất gì? Dễ dàng dự đoán thấy rằng dãy này gồm các số bắt đầu là 6 và mỗi số của dãy kể từ số thứ hai bằng số liền trước nó cộng thêm 9. Do đó đối với bài toán đang xét dãy số mà $$n$$ có thể được sẽ là $$6, 15, 24, \ldots, 2013$$ và kết quả cần tìm có thể là $$(2013 - 6) : 9 + 1 = 224$$ số.

Liệu đây có thể là đáp án của bài toán?

Mấu chốt của vấn đề là chúng ta phải tìm các số $$n$$ để tử số $$(n + 3)$$ và mẫu số $$(3n)$$ có thừa số chung lớn hơn 3 (để giản ước được) thì bài toán mới được thỏa mãn. Do đó chúng ta phải tìm hiểu xem ước chung của $$n + 3$$ và $$3n$$ có thể có là những số nào.

Từ đó chúng ta có thể giải như sau:

Giả sử $$d$$ là ước chung của $$n + 3$$ và $$3n$$. Như vậy thì $$d$$ cũng là ước của $$3(n + 3)$$ và $$3n$$. Do đó $$d$$ là ước của $$3(n + 3) - 3n = 9$$. Do đó $$d$$ chỉ có thể là 1, 3 hoặc 9. Để cho mẫu số của phân số $$\frac{n + 3}{3n}$$ nhỏ hơn $$n$$ thì chúng ta phải giản ước được cả tử và mẫu cho một thừa số chung $$d$$ lớn hơn 3. Vì vậy thừa số chung đó chỉ có thể là 9. Từ đó chúng ta có $$n + 3 = 9k$$, hay $$n = 9k - 3$$, $$k = 1, 2, \ldots$$ Và vì vậy $$n$$ chỉ có thể là các số $$6, 15, 24, \ldots, 2013$$ như chúng ta đã dự đoán được ở trên.

Một ý xin nhấn mạnh ở đây là bài thi AMC chỉ yêu cầu tô vào kết quả là một số từ 0 đến 999 đối với các bài từ 26 đến 30. Do đó trong khi làm bài thi các bạn học sinh chỉ cần nghiên cứu các trường hợp đơn giản thứ nhất và thứ hai là có thể "dự đoán" được kết quả cần tìm (555 với Bài toán 1 và 224 với Bài toán 2). Việc giải chi tiết chỉ để làm rõ tại sao có kết quả đó mà thôi.

Có thể thấy rằng hai bài toán trên không đòi hỏi quá nhiều kiến thức về toán (Bài toán 1 có thể dành cho học sinh Việt Nam lớp 4–5 và Bài toán 2 có thể dành cho học sinh lớp 6) nhưng có thể giúp rèn luyện cho các bạn học sinh tư duy phân tích, dự đoán và suy luận toán học. Đó có lẽ là những kĩ năng quan trọng giúp cho các bạn học sinh sau này trong cuộc sống!
