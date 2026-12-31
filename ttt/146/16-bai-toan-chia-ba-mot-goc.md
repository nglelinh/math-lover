---
layout: ttt_article
title: "Bài toán chia ba một góc"
slug: "16-bai-toan-chia-ba-mot-goc"
section: "Lịch sử Toán học"
author: "Hoàng Trọng Hảo"
issue: 146
month: 4
year: 2015
magazine_pages: "27"
lang: vi
permalink: /ttt/146/16-bai-toan-chia-ba-mot-goc/
---

<p class="ttt-author">HOÀNG TRỌNG HẢO</p>

Trong thời Hy Lạp cổ đại, chia ba một góc là một trong ba bài toán cổ điển ảnh hưởng lớn đến sự phát triển của hình học. Bài toán đặt ra là với một góc cho trước bất kì, **dùng thước kẻ và com pa** để chia góc đó ra làm ba góc có cùng số đo.

Việc chia ba một góc vuông đã được thực hiện từ lâu. Bằng cách vẽ hai tam giác đều $$ADE$$ và $$ACF$$, ta được $$\angle CAD = \angle DAF = \angle FAE = 30^\circ$$.

<figure class="ttt-fig">
  <img src="{{ '/public/ttt/146/figures/chia-ba-goc-1-vuong.svg' | relative_url }}" alt="Hình minh họa cách chia ba góc vuông bằng hai tam giác đều ADE và ACF">
  <figcaption>Cách chia ba góc vuông bằng hai tam giác đều \(ADE\) và \(ACF\).</figcaption>
</figure>

Người ta đã thực hiện được việc chia ba góc $$27^\circ$$. Bạn có làm được không?

Người Hy Lạp cổ đại khi phát triển hình học luôn mong muốn chia đều một góc bất kì để dựng những đa giác đều. Đó là mục tiêu lớn của toán học Hy Lạp cổ đại.

Việc chia đôi một góc được thực hiện dễ dàng bằng cách vẽ tia phân giác của góc. Chia đôi tiếp hai góc nhỏ vừa dựng được thì góc ban đầu được chia làm $$4$$ góc bằng nhau. Cứ tiếp tục như vậy, góc ban đầu có thể chia thành $$8, 16, \dots, 2^n$$ góc bằng nhau.

Nhà toán học người Hy Lạp Hippocrates ($$470$$ – $$410$$ TCN) đã đưa ra một lời giải cơ học chia ba một góc nhọn $$BAC$$ như sau. Dựng $$CD \perp AB$$. Dựng hình chữ nhật $$CDAF$$. Kéo dài $$FC$$ lấy điểm $$E$$. $$AE$$ cắt $$CD$$ tại $$H$$. Di chuyển $$E$$ để $$EH = 2AC$$. Khi đó $$\angle CAH = 2\angle HAD$$.

<figure class="ttt-fig">
  <img src="{{ '/public/ttt/146/figures/chia-ba-goc-2-hippocrates.svg' | relative_url }}" alt="Hình minh họa lời giải cơ học chia ba một góc của Hippocrates">
  <figcaption>Lời giải cơ học của Hippocrates.</figcaption>
</figure>

Thật vậy, gọi $$G$$ là trung điểm $$EH$$ thì các tam giác $$ACG$$, $$CGE$$ cân lần lượt tại $$C$$, $$G$$.

Từ đó $$\angle CAH = \angle CGA = 2\angle CEG = 2\angle HAD$$.

Nhà toán học vĩ đại người Hy Lạp Archimedes ($$287$$ – $$213$$ TCN) cũng đưa ra một lời giải cơ học cho bài toán này như sau. Với góc $$BAC$$ nhọn và $$AB = AC$$, vẽ đường tròn tâm $$A$$ bán kính $$AB$$. Lấy điểm $$E$$ thuộc tia $$BA$$ và $$E$$ nằm ngoài đường tròn. $$CE$$ cắt $$(A)$$ tại $$F$$. Vẽ $$AX \parallel CE$$. Di chuyển $$E$$ để $$EF = AB$$. Khi đó $$\angle CAX = 2\angle XAB$$.

<figure class="ttt-fig">
  <img src="{{ '/public/ttt/146/figures/chia-ba-goc-3-archimedes.svg' | relative_url }}" alt="Hình minh họa lời giải cơ học chia ba một góc của Archimedes">
  <figcaption>Lời giải cơ học của Archimedes.</figcaption>
</figure>

Thật vậy, vì $$AC = AF = FE$$ nên $$\angle CAX = \angle ACF = \angle AFC = 2\angle FEA = 2\angle XAB$$.

Nhà toán học người Hy Lạp Nicomedes, người sống cùng thời với Archimedes lại đưa ra một lời giải khác cho bài toán này dựa trên đường cong conic. Giả sử cần chia ba góc $$AOB$$, với $$OA = OB$$. Với hai điểm $$A, B$$, quỹ tích những điểm $$P$$ thỏa mãn $$\angle PBA = 2\angle PAB$$ là một hypebol. Dựng hypebol này và lấy giao điểm của nó với đường tròn tâm $$O$$ bán kính $$OA$$.

Khi đó $$\angle POA = 2\angle PBA = 4\angle PAB = 2\angle POB$$.

<figure class="ttt-fig">
  <img src="{{ '/public/ttt/146/figures/chia-ba-goc-4-nicomedes.svg' | relative_url }}" alt="Hình minh họa lời giải chia ba một góc bằng hypebol của Nicomedes">
  <figcaption>Lời giải bằng đường hypebol của Nicomedes.</figcaption>
</figure>

Vấn đề chia ba một góc dậm chân tại chỗ trong một thời gian dài mà không đạt được thành tựu mới nào. Đến thế kỉ XIX, nhà toán học Gauss ($$1777$$ – $$1855$$) vẽ được đa giác đều có số cạnh là số nguyên tố lớn hơn (như $$17$$). Ông đã tuyên bố rằng hai bài toán: Tăng gấp đôi thể tích khối lập phương và chia ba một góc, hai trong ba bài toán cổ điển của hình học thời Hy Lạp cổ đại, là không thể giải được bằng thước kẻ và com pa. Năm $$1837$$, Wantzel ($$1814$$ – $$1848$$), người Pháp, đã đăng trên một tạp chí chứng minh khẳng định bài toán chia ba một góc là không giải được. Sau đó, việc chứng minh được cải thiện hơn bởi nhà toán học người Pháp Starm ($$1803$$ – $$1855$$).
