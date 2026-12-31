---
layout: ttt_article
title: Số cạnh của một hình sao & Kết quả Chia đôi diện tích tam giác (TTT2 số 116)
issue: 118
section: Com pa vui tính
pages: '15'
author: Thái Nhật Phượng & Anh Com pa
permalink: /ttt/118/12-compa-so-canh-cua-mot-hinh-sao/
---

### Kì này: Số cạnh của một hình sao
Trên một đường tròn lấy 2012 điểm phân biệt là $$A_1, A_2, \dots, A_{2012}$$ theo thứ tự chiều kim đồng hồ. Ta thực hiện nối các điểm với nhau: bắt đầu từ $$A_1$$ nối với $$A_{11}$$, tiếp theo nối $$A_{11}$$ với $$A_{21}$$, cứ tiếp tục như thế (luôn bỏ qua 9 điểm theo chiều kim đồng hồ) tới $$A_{2001}$$ với $$A_{2011}$$, rồi $$A_{2011}$$ với $$A_9$$, $$A_9$$ với $$A_{19}\dots$$ Sau một số bước ta nối $$A_{2003}$$ với $$A_1$$. Hỏi hình sao này có bao nhiêu cạnh?

---

### Kết quả Chia đôi diện tích tam giác (TTT2 số 116)
![Chia đôi diện tích tam giác](/public/ttt/118/figures/chia-doi-dien-tich-tam-giac-116.svg)

**Phân tích & Dựng hình.** Giả sử dựng được đường thẳng $$d$$ qua $$I$$ khác $$AM$$ chia tam giác $$ABC$$ thành hai phần cùng diện tích. Xét trường hợp $$d$$ cắt $$BC$$ tại $$P$$ và $$CA$$ tại $$Q$$.
Vì $$M$$ là trung điểm $$BC$$ nên $$S_{ABM} = S_{AMC}$$, kết hợp $$S_{ABPQ} = S_{CPQ}$$ suy ra $$S_{AMQ} = S_{PMQ}$$, nên $$AP \parallel MQ$$.
Theo định lí Talét: $$\frac{CQ}{CA} = \frac{MQ}{AP} = \frac{IM}{IA} \Rightarrow CQ = \frac{IM}{IA} \cdot CA$$.
- **Cách dựng:** Dựng điểm $$Q$$ trên tia $$CA$$ thỏa mãn $$CQ = \frac{IM}{IA} \cdot CA$$; dựng $$P$$ thuộc $$AB$$ (hoặc $$BC$$) sao cho $$AP \parallel MQ$$. Đường thẳng $$PQ$$ đi qua $$I$$ là đường thẳng cần dựng.
- Bài toán luôn dựng được và có 2 nghiệm hình.

**Phần thưởng kì này:** Phí Thị Nhung (9A, THCS Hàn Thuyên, Lương Tài, Bắc Ninh); Trần Thị Bích Ngọc (9A, THCS Lê Lợi, TX. Tam Điệp, Ninh Bình).
