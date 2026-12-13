---
layout: ttt_article
title: "Chứng minh định lí về tính chất đường phân giác trong tam giác bằng nhiều cách"
slug: "25-chung-minh-dinh-li-ve-tinh-chat-duong-phan-giac-trong-tam-giac"
section: "Bạn đọc phát hiện"
author: "Mai Tuấn Anh (GV. THCS Nga Điền, Nga Sơn, Thanh Hóa)"
issue: 166
month: 12
year: 2016
order: 250
pages: "25"
lang: vi
permalink: /ttt/166/25-chung-minh-dinh-li-ve-tinh-chat-duong-phan-giac-trong-tam-giac/
---

*Sau đây chúng tôi xin giới thiệu một số cách chứng minh một định lí trong sách giáo khoa.*

**Định lí.** Trong một tam giác, đường phân giác trong chia cạnh đối diện thành hai đoạn thẳng tỉ lệ với hai cạnh kề với nó.

Không mất tổng quát ta xét $$\Delta ABC$$ có đường phân giác trong $$AD$$ và $$\widehat{ABC} > \widehat{ACB}$$ và sẽ chứng minh $$\frac{DB}{DC} = \frac{AB}{AC}$$. Khi $$\widehat{ABC} = \widehat{ACB}$$ thì $$AB = AC$$ nên $$DB = DC$$.

## Cách 1

<figure class="ttt-figure">
  <img src="/public/ttt/166/figures/25-chung-minh-dinh-li-ve-tinh-chat-duong-phan-giac-trong-tam-giac-fig1.svg" alt="Hình vẽ Cách 1">
  <figcaption>Hình vẽ minh họa Cách 1 với \(BE \perp AD\) và \(CF \perp AD\).</figcaption>
</figure>

Hạ $$BE \perp AD$$, $$CF \perp AD$$.

Vì $$\Delta AEB \sim \Delta AFC$$ nên $$\frac{EB}{FC} = \frac{AB}{AC}$$. (1)

Vì $$\Delta DEB \sim \Delta DFC$$ nên $$\frac{DB}{DC} = \frac{EB}{FC}$$. (2)

Từ (1) và (2), suy ra $$\frac{DB}{DC} = \frac{AB}{AC}$$.

## Cách 2

<figure class="ttt-figure">
  <img src="/public/ttt/166/figures/25-chung-minh-dinh-li-ve-tinh-chat-duong-phan-giac-trong-tam-giac-fig2.svg" alt="Hình vẽ Cách 2">
  <figcaption>Hình vẽ minh họa Cách 2 với \(AH \perp BC\), \(DM \perp AB\), \(DN \perp AC\).</figcaption>
</figure>

Hạ $$AH \perp BC$$, $$DM \perp AB$$, $$DN \perp AC$$. Ta có

$$\frac{DB}{DC} = \frac{\frac{1}{2} \cdot AH \cdot DB}{\frac{1}{2} \cdot AH \cdot DC} = \frac{S_{ABD}}{S_{ACD}} = \frac{\frac{1}{2} \cdot AB \cdot DM}{\frac{1}{2} \cdot AC \cdot DN} = \frac{AB}{AC}.$$

## Cách 3

<figure class="ttt-figure">
  <img src="/public/ttt/166/figures/25-chung-minh-dinh-li-ve-tinh-chat-duong-phan-giac-trong-tam-giac-fig3.svg" alt="Hình vẽ Cách 3">
  <figcaption>Hình vẽ minh họa Cách 3 với \(BE \parallel AD\).</figcaption>
</figure>

Qua $$B$$ kẻ đường thẳng song song với $$AD$$ cắt tia đối của tia $$AC$$ tại $$E$$.

Ta có $$\widehat{AEB} = \widehat{CAD} = \widehat{BAD} = \widehat{ABE}$$.

Suy ra $$\Delta ABE$$ cân tại $$A$$, từ đó $$AE = AB$$.

Áp dụng định lí Thales ta có

$$\frac{DB}{DC} = \frac{AE}{AC} = \frac{AB}{AC}.$$

## Cách 4

<figure class="ttt-figure">
  <img src="/public/ttt/166/figures/25-chung-minh-dinh-li-ve-tinh-chat-duong-phan-giac-trong-tam-giac-fig4.svg" alt="Hình vẽ Cách 4">
  <figcaption>Hình vẽ minh họa Cách 4 với hình bình hành \(ABDE\).</figcaption>
</figure>

Vẽ hình bình hành $$ABDE$$, ta có $$AE \parallel BC$$, $$DE \parallel BA$$ và $$BD = AE$$.

Ta có $$\widehat{FDA} = \widehat{BAD} = \widehat{FAD}$$.

Suy ra $$\Delta FAD$$ cân tại $$F$$ nên $$FA = FD$$.

Áp dụng hệ quả của định lí Thales ta có

$$\frac{DB}{DC} = \frac{AE}{DC} = \frac{AF}{FC} = \frac{DF}{FC} = \frac{AB}{AC}.$$

*Các bạn hãy tìm thêm các cách chứng minh cho định lí trên nhé.*
