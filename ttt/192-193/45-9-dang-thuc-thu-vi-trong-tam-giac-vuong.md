---
layout: ttt_article
title: "9 đẳng thức thú vị trong tam giác vuông"
issue: "192-193"
section: "Dành cho các nhà toán học nhỏ"
author: "Nguyễn Đức Huấn (GV. THCS Phan Bội Châu, Tứ Kỳ, Hải Dương)"
pages: "45-46"
order: 450
---

Cho tam giác $$ABC$$ vuông tại $$A$$, đường cao $$AH$$ ($$AC > AB$$). Gọi $$M, N$$ lần lượt là hình chiếu vuông góc của $$H$$ trên $$AB, AC$$. Gọi $$K$$ là trung điểm của $$BC$$, $$I$$ là giao điểm của $$AK$$ và $$MN$$. Khi đó ta có 9 đẳng thức sau:

1. $$BM \cdot AC + CN \cdot AB = AH \cdot BC$$;
2. $$AM \cdot MB + AN \cdot NC = BH \cdot HC$$;
3. $$\sqrt[3]{\frac{MB}{NC}} = \frac{AB}{AC}$$;
4. $$BC^2 = 3AH^2 + BM^2 + CN^2$$;
5. $$BM^2 + CN^2 = BH^2 + CH^2 - AH^2$$;
6. $$\frac{KH}{BH} = 2\left(\frac{BK}{AB}\right)^2 - 1$$;
7. $$AB^2 + AC^2 = 2AK^2 + \frac{BC^2}{2}$$;
8. $$CN\sqrt{BH} + BM\sqrt{CH} = AH\sqrt{BC}$$;
9. $$\frac{1}{AI} = \frac{1}{HB} + \frac{1}{HC}$$.

*Ta sẽ chứng minh các đẳng thức trên*

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/9-dang-thuc-thu-vi-trong-tam-giac-vuong-fig1.svg" alt="Tam giác ABC vuông tại A, đường cao AH, hình chiếu M, N, trung điểm K, giao điểm O và I" />
  <figcaption>Hình vẽ minh họa cho 9 đẳng thức trong tam giác vuông \(ABC\)</figcaption>
</figure>

**1)** Ta có $$HM \perp AB, CA \perp AB \Rightarrow HM \parallel AC$$.

Tương tự $$HN \parallel AB$$.

Áp dụng định lí Thales cho tam giác $$ABC$$ ta có:

$$
\frac{BM}{BA} = \frac{BH}{BC}; \quad \frac{CN}{CA} = \frac{CH}{CB}.
$$

Suy ra

$$
\frac{BM}{AB} + \frac{CN}{AC} = \frac{BH}{BC} + \frac{CH}{BC} = \frac{BH + CH}{BC} = \frac{BC}{BC} = 1
$$

$$
\Rightarrow \frac{BM \cdot AC + CN \cdot AB}{AB \cdot AC} = 1 \Rightarrow BM \cdot AC + CN \cdot AB = AB \cdot AC = AH \cdot BC.
$$

**2)** Ta có tứ giác $$AMHN$$ là hình chữ nhật, suy ra $$AH = MN$$. (1)

Áp dụng hệ thức về cạnh và đường cao trong các tam giác vuông $$AHB, AHC$$ ta có $$AM \cdot MB = HM^2, AN \cdot NC = HN^2$$.

$$\Rightarrow AM \cdot MB + AN \cdot NC = HM^2 + HN^2 = MN^2$$. (2)

Từ (1) và (2) suy ra

$$
AM \cdot MB + AN \cdot NC = AH^2 = BH \cdot HC.
$$

**3)** Áp dụng hệ thức về cạnh và đường cao trong các tam giác vuông $$ABC, AHB, AHC$$ ta có $$AB^2 = BH \cdot BC; AC^2 = CH \cdot BC$$

$$
\Rightarrow \frac{AB^2}{AC^2} = \frac{BH}{CH} \Rightarrow \frac{AB^4}{AC^4} = \frac{BH^2}{CH^2} = \frac{BM \cdot AB}{CN \cdot AC}
$$

$$
\Rightarrow \frac{MB}{NC} = \left(\frac{AB}{AC}\right)^3 \Rightarrow \sqrt[3]{\frac{MB}{NC}} = \frac{AB}{AC}.
$$

**4)** Áp dụng định lí Pythagoras vào các tam giác vuông $$ABC, AMN, MHN$$ ta có

$$
BC^2 = AB^2 + AC^2 = (BM + AM)^2 + (AN + CN)^2
$$

$$
\Rightarrow BC^2 = BM^2 + CN^2 + MN^2 + 2(AM \cdot BM + AN \cdot CN) = BM^2 + CN^2 + MN^2 + 2(MH^2 + NH^2)
$$

$$
\Rightarrow BC^2 = BM^2 + CN^2 + 3MN^2 = BM^2 + CN^2 + 3AH^2.
$$

**5)** Theo phần 4 ta có

$$
BC^2 = BM^2 + CN^2 + 3AH^2 \Rightarrow (BH + CH)^2 = BM^2 + CN^2 + 3AH^2
$$

$$
\Rightarrow BM^2 + CN^2 = (BH + CH)^2 - 3AH^2 \Rightarrow BM^2 + CN^2 = BH^2 + CH^2 - AH^2.
$$

**6)** Trong tam giác vuông $$ABC$$ có

$$
BH = \frac{AB^2}{BC} = \frac{AB^2}{2BK}.
$$

Vì $$AC > AB \Rightarrow BK = \frac{BC}{2} > \frac{AB^2}{BC} = BH$$.

Suy ra

$$
KH = BK - BH = BK - \frac{AB^2}{2BK} = \frac{2BK^2 - AB^2}{2BK}
$$

$$
\Rightarrow \frac{KH}{BH} = \frac{2BK^2 - AB^2}{2BK} \cdot \frac{2BK}{AB^2} = 2\left(\frac{BK}{AB}\right)^2 - 1.
$$

**7)** Áp dụng định lí Pythagoras vào các tam giác vuông $$AHB, AHC$$ ta có

$$
AB^2 = AH^2 + HB^2, \quad AC^2 = AH^2 + HC^2.
$$

Suy ra $$AB^2 + AC^2 = 2AH^2 + HB^2 + HC^2$$. (3)

Thay $$HB = BK - HK$$ và $$HC = CK + HK$$ vào (3) ta được

$$
AB^2 + AC^2 = 2AH^2 + BK^2 + CK^2 + 2HK^2 - 2HK \cdot BK + 2CK \cdot HK.
$$

Suy ra

$$
AB^2 + AC^2 = 2AK^2 + \frac{BC^2}{2}.
$$

**8)** Ta có $$AB^2 = BH \cdot BC \Rightarrow AB = \sqrt{BH \cdot BC}$$.

Tương tự ta có $$AC = \sqrt{CH \cdot BC}$$.

Mặt khác $$\frac{BM}{AB} + \frac{CN}{AC} = 1$$ (theo phần 1)

$$
\Rightarrow CN \cdot AB + BM \cdot AC = AB \cdot AC = AH \cdot BC
$$

$$
\Rightarrow CN\sqrt{BH \cdot BC} + BM\sqrt{CH \cdot BC} = AH \cdot BC
$$

$$
\Rightarrow CN\sqrt{BH} + BM\sqrt{CH} = AH\sqrt{BC}.
$$

**9)** Gọi $$O$$ là giao điểm của $$AH$$ và $$MN$$.

Vì tứ giác $$AMHN$$ là hình chữ nhật nên tam giác $$OAM$$ cân tại $$O$$.

Suy ra $$\widehat{AMN} = \widehat{MAH}$$. (4)

Vì $$AK$$ là đường trung tuyến ứng với cạnh huyền trong tam giác vuông $$ABC$$ nên $$AK = KB = KC$$.

Suy ra $$\widehat{KAB} = \widehat{KBA}$$. (5)

Từ (4) và (5) suy ra

$$
\widehat{KAB} + \widehat{AMN} = \widehat{KBA} + \widehat{MAH}
$$

$$
\Rightarrow \widehat{IAM} + \widehat{AMN} = \widehat{HBA} + \widehat{MAH} = 90^\circ
$$

$$
\Rightarrow AK \perp MN \Rightarrow \triangle AIO \sim \triangle AHK \text{ (g.g)}.
$$

Suy ra $$\frac{AO}{AK} = \frac{AI}{AH}$$.

Mà $$AO = \frac{1}{2}AH, AK = \frac{1}{2}BC$$

$$
\Rightarrow \frac{AH}{BC} = \frac{AO}{AK} = \frac{AI}{AH}
$$

$$
\Rightarrow \frac{1}{AI} = \frac{BC}{AH^2} = \frac{BH + CH}{BH \cdot HC} = \frac{1}{BH} + \frac{1}{HC}.
$$
