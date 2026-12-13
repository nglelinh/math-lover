---
layout: ttt_article
title: "Có mấy cách kiểm phiếu?"
issue: "192-193"
section: "Toán quanh ta"
author: "Thái Nhật Phượng (GV. THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)"
pages: "15-16"
order: 150
---

Giả sử có 5 ứng cử viên là $$A, B, C, D, E$$ và có 50 người bầu, tương ứng có 50 phiếu. Mỗi phiếu ghi tên 5 ứng cử viên đó và người bầu chọn ra 3 người và gạch bỏ 2 người.

Giả sử 50 phiếu bầu đều hợp lệ. Để cho gọn mỗi phiếu chỉ ghi 3 ứng cử viên được chọn, ví dụ $$A, B, C$$ viết gọn là $$ABC$$.

Kết quả 50 phiếu bầu được ghi lại như sau:

ABC; CDE; ABC; BDE; ACE; ABC; ADE; ACD; BCD; BCE; CDE; ABC; BCE; ABD; BDE; ADE; ABD; BCD; ABE; ACE; BCE; CDE; ADE; BCE; ABC; ACE; ACD; BDE; CDE; BCD; BDE; ACD; ABE; ACE; BCE; ABD; ABC; BCD; ACD; ADE; ABD; BDE; BCE; BDE; ACD; BCD; ADE; ABC; ABD; ABE.

Ta có 4 cách kiểm phiếu bầu:

**Cách 1.** Đếm số lần được bầu của mỗi ứng cử viên (thường gạch một gạch mỗi lần tên người được bầu theo ô vuông, gạch mỗi ô đến 5 gạch).

Số lần được bầu của 5 ứng cử viên là:

$$A: 29;\ B: 32;\ C: 31;\ D: 30;\ E: 28.$$

*Ghi chú.* Tổng số lần được bầu của 5 ứng cử viên là $$50 \cdot 3 = 150$$, nên để kiểm tra đếm có nhầm hay không ta có thể tính tổng $$29 + 32 + 31 + 30 + 28$$ có bằng 150 không.

**Cách 2.** Đếm số lần không được bầu của mỗi ứng cử viên (mỗi phiếu có 2 người không được bầu). Từ đó số lần được bầu của mỗi người bằng hiệu của 50 và số lần không được bầu.

Số lần không được bầu của mỗi ứng cử viên là: $$A: 21;\ B: 18;\ C: 19;\ D: 20;\ E: 22$$. Từ đó tính được số lần được bầu của mỗi ứng cử viên có kết quả như cách 1.

*Ghi chú.*
- Tổng số lần không được bầu của 5 ứng cử viên là $$50 \cdot 2 = 100$$ nên để kiểm tra đếm có nhầm hay không ta có thể tính tổng $$21 + 18 + 19 + 20 + 22$$ có bằng 100 không.
- Cách đếm này sẽ nhanh hơn khi số ứng cử viên bị gạch bỏ ít hơn nhiều so với ứng cử viên được chọn.

**Cách 3.** Đếm số phiếu được bầu theo nhóm 3 người gồm có 10 nhóm là $$ABC, ABD, ABE, ACD, ACE, ADE, BCD, BCE, BDE, CDE$$.

Số phiếu của nhóm 3 người được bầu là

$$ABC: 7,\ ABD: 5,\ ABE: 3,\ ACD: 5,\ ACE: 4,\ ADE: 5,\ BCD: 5,\ BCE: 6,\ BDE: 6,\ CDE: 4.$$

Từ đó số lần được bầu của mỗi ứng cử viên là:

- $$A: 7 + 5 + 3 + 5 + 4 + 5 = 29.$$
- $$B: 7 + 5 + 3 + 5 + 6 + 6 = 32.$$
- $$C: 7 + 5 + 4 + 5 + 6 + 4 = 31.$$
- $$D: 5 + 5 + 5 + 5 + 6 + 4 = 30.$$
- $$E: 3 + 4 + 5 + 6 + 6 + 4 = 28.$$

*Ghi chú.*
- Tổng số phiếu là 50 nên để kiểm tra đếm có nhầm hay không ta có thể tính tổng $$7 + 5 + 3 + 5 + 4 + 5 + 5 + 6 + 6 + 4$$ có bằng 50 không.
- Kiểm tra số lần bầu của mỗi ứng cử viên như cách 1.

**Cách 4.** Đếm số phiếu không được bầu theo nhóm 2 người, gồm có 10 nhóm là $$AB, AC, AD, AE, BC, BD, BE, CD, CE, DE$$.

Số phiếu của nhóm 2 người không được bầu là $$AB: 4,\ AC: 6,\ AD: 6,\ AE: 5,\ BC: 5,\ BD: 4,\ BE: 5,\ CD: 3,\ CE: 5,\ DE: 7$$.

Từ đó số lần không được bầu của mỗi ứng cử viên là

- $$A: 4 + 6 + 6 + 5 = 21.$$
- $$B: 4 + 5 + 4 + 5 = 18.$$
- $$C: 6 + 5 + 3 + 5 = 19.$$
- $$D: 6 + 4 + 3 + 7 = 20.$$
- $$E: 5 + 5 + 5 + 7 = 22.$$

Từ đó tính được số lần được bầu của mỗi ứng cử viên có kết quả như cách 1.

*Ghi chú.*
- Tổng số phiếu là 50 nên để kiểm tra đếm có nhầm hay không ta có thể tính tổng $$4 + 6 + 6 + 5 + 5 + 4 + 5 + 3 + 5 + 7$$ có bằng 50 không.
- Cách đếm thứ tư nhanh hơn cách đếm thứ ba khi số ứng cử viên gạch bỏ ít hơn nhiều so với ứng cử viên được chọn.

Cuối cùng các bạn thử thực hành kiểm phiếu bầu của một hội đồng gồm 100 người, có 10 ứng cử viên, mỗi phiếu chọn 7 người và gạch bỏ 3 người.
