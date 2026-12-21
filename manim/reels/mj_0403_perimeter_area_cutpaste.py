"""Mathalon-style reel: Chu vi va Dien tich bang phep cat ghep (math-junior)."""
import math
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, p3, glow_orb, make_point_badge, glow_line,
    glow_dashed_line, right_angle_mark,
    ICE_BLUE, INDIGO, CYAN, SKY_BLUE, EMERALD, GOLD,
)

VO_CUES = [
    (0.5, "Cùng một cuộn lưới dài hai mươi bốn mét, liệu diện tích mảnh đất quây được có luôn như nhau?"),
    (7.2, "Khi kéo thành hình chữ nhật dài mười một mét, rộng một mét, diện tích chỉ là mười một mét vuông. Nhưng khi nắn thành hình vuông cạnh sáu mét, diện tích tăng vọt lên ba mươi sáu mét vuông."),
    (18.0, "Còn vì sao diện tích hình bình hành bằng đáy nhân chiều cao? Hãy cắt tam giác vuông bên trái rồi trượt sang ghép khít vào cạnh phải."),
    (26.2, "Ta thu được ngay một hình chữ nhật kích thước a nhân h, diện tích không hề thay đổi."),
    (32.5, "Với hình thoi, hai đường chéo m và n chia hình thành bốn tam giác vuông. Xoay ghép hai mảnh dưới lên trên, ta được hình chữ nhật có diện tích bằng một nửa m nhân n."),
    (43.2, "Tương tự, ghép hai hình thang giống hệt nhau ngược chiều lại, ta có một hình bình hành đáy a cộng b, cao h."),
    (50.5, "Chia đôi diện tích hình bình hành đó, ta thu ngay công thức diện tích hình thang: tổng hai đáy nhân chiều cao chia hai."),
]


class PerimeterAreaCutPasteReel(MathalonScene):
    def construct(self):
        self.setup_layout("Cắt Ghép Để Thấy Diện Tích", "bất biến dưới phép trượt và xoay")

        # --- ACT 1: Same Perimeter = 24m, Changing Area ---
        self.set_top_info("bài toán 24 m lưới rào: cùng chu vi, khác diện tích")
        self.set_caption("Cùng chu vi 24 m, nhưng diện tích thay đổi rất mạnh!")

        # w + h = 12 (scaled by 0.52)
        w_tr = ValueTracker(11.0)

        def dyn_fence():
            w = w_tr.get_value()
            h = 12.0 - w
            sc = 0.56
            rw, rh = w * sc, h * sc
            area = w * h
            rect = RoundedRectangle(
                corner_radius=0.04, width=rw, height=rh,
                stroke_color=GOLD, stroke_width=3.2,
                fill_color=CYAN, fill_opacity=0.26,
            )
            lbl_w = Text(f"dài = {w:.1f} m", font="Noto Sans", weight=BOLD, font_size=22, color=ICE_BLUE).next_to(rect, DOWN, buff=0.22)
            lbl_h = Text(f"rộng = {h:.1f} m", font="Noto Sans", weight=BOLD, font_size=22, color=ICE_BLUE).next_to(rect, RIGHT, buff=0.22)
            if lbl_h.get_right()[0] > 3.85:
                lbl_h.next_to(rect, UP, buff=0.22)
            lbl_s = Text(f"S = {area:.1f} m²", font="Noto Sans", weight=BOLD, font_size=30, color=GOLD).move_to(rect.get_center())
            if rh < 0.75:
                lbl_s.next_to(rect, UP, buff=0.25)
            return VGroup(rect, lbl_w, lbl_h, lbl_s)

        fence = always_redraw(dyn_fence)
        self.add(fence)
        self.set_pill("chu vi giữ nguyên: C = 24.0 m", color=GOLD)
        self.wait(2.2)

        self.set_caption("11 × 1 = 11 m²  →  8 × 4 = 32 m²  →  6 × 6 = 36 m²!")
        self.play(w_tr.animate.set_value(8.0), run_time=3.2, rate_func=EASE)
        self.wait(1.0)
        self.play(w_tr.animate.set_value(6.0), run_time=3.2, rate_func=EASE)
        self.set_pill("cùng C = 24 m · hình vuông đạt S max = 36 m²", color=GOLD)
        self.wait(2.4)
        self.remove(fence)

        # --- ACT 2: Parallelogram Cut & Slide -> Rectangle ---
        self.set_top_info("hình bình hành → cắt & trượt thành hình chữ nhật")
        self.set_caption("Cắt tam giác vuông bên trái, trượt sang ghép vào bên phải.")

        # Parallelogram vertices: A=(-2.9,-1.3), B=(1.7,-1.3), C=(2.9,1.3), D=(-1.7,1.3)
        # Base a = 4.6, height h = 2.6, overhang = 1.2
        A = np.array([-2.9, -1.3, 0.0])
        B = np.array([1.7, -1.3, 0.0])
        C = np.array([2.9, 1.3, 0.0])
        D = np.array([-1.7, 1.3, 0.0])
        H_pt = np.array([-1.7, -1.3, 0.0])

        main_body = Polygon(H_pt, B, C, D, stroke_color=ICE_BLUE, stroke_width=2.8, fill_color=INDIGO, fill_opacity=0.26)
        cut_tri = Polygon(A, H_pt, D, stroke_color=CYAN, stroke_width=2.8, fill_color=CYAN, fill_opacity=0.40)
        h_line = glow_dashed_line(D, H_pt, GOLD, width=2.8, opacity=0.95)
        ra_h = right_angle_mark(H_pt, D, B, GOLD, size=0.26)
        lbl_h = Text("h", font="Noto Sans", weight=BOLD, font_size=26, color=GOLD).next_to(h_line, RIGHT, buff=0.14)
        lbl_a = Text("đáy a", font="Noto Sans", weight=BOLD, font_size=24, color=ICE_BLUE).move_to([-0.5, -1.72, 0])

        self.play(FadeIn(main_body, cut_tri), Create(h_line), Create(ra_h), FadeIn(lbl_h, lbl_a), run_time=2.4, rate_func=EASE)
        self.set_pill("biến thiên diện tích: 0.00000", color=GOLD)
        self.wait(1.2)

        # Slide cut_tri rightward by a = 4.6
        self.set_caption("Ghép khít thành hình chữ nhật a × h → S = a · h.")
        self.play(cut_tri.animate.shift(RIGHT * 4.6), run_time=3.2, rate_func=EASE)
        rect_glow = Rectangle(width=4.6, height=2.6, stroke_color=GOLD, stroke_width=3.2).move_to([0.6, 0.0, 0.0])
        self.play(Create(rect_glow), run_time=1.4, rate_func=EASE)
        self.set_pill("S hình bình hành = a · h", color=GOLD)
        self.wait(2.2)

        self.play(FadeOut(main_body, cut_tri, h_line, ra_h, lbl_h, lbl_a, rect_glow), run_time=1.0, rate_func=EASE)

        # --- ACT 3: Rhombus Cut & Rotate -> Rectangle m x (n/2) ---
        self.set_top_info("hình thoi → cắt 4 mảnh ghép thành hình chữ nhật")
        self.set_caption("Hai đường chéo m, n chia hình thoi thành 4 tam giác vuông.")

        hm, hn = 2.6, 1.75
        L = np.array([-hm, 0.0, 0.0])
        R = np.array([hm, 0.0, 0.0])
        T = np.array([0.0, hn, 0.0])
        Bo = np.array([0.0, -hn, 0.0])

        t_ul = Polygon(L, ORIGIN, T, stroke_color=ICE_BLUE, stroke_width=2.6, fill_color=INDIGO, fill_opacity=0.28)
        t_ur = Polygon(ORIGIN, R, T, stroke_color=ICE_BLUE, stroke_width=2.6, fill_color=INDIGO, fill_opacity=0.28)
        t_bl = Polygon(L, ORIGIN, Bo, stroke_color=CYAN, stroke_width=2.6, fill_color=CYAN, fill_opacity=0.40)
        t_br = Polygon(ORIGIN, R, Bo, stroke_color=CYAN, stroke_width=2.6, fill_color=CYAN, fill_opacity=0.40)

        diag_m = glow_line(L, R, GOLD, width=2.8)
        diag_n = glow_line(Bo, T, GOLD, width=2.8)
        ra_rh = right_angle_mark(ORIGIN, R, T, GOLD, size=0.24)
        lbl_m = Text("m", font="Noto Sans", weight=BOLD, font_size=26, color=GOLD).move_to([1.3, -0.32, 0])
        lbl_n = Text("n", font="Noto Sans", weight=BOLD, font_size=26, color=GOLD).move_to([0.32, 0.85, 0])

        self.play(FadeIn(t_ul, t_ur, t_bl, t_br), Create(diag_m), Create(diag_n), Create(ra_rh), FadeIn(lbl_m, lbl_n), run_time=2.4, rate_func=EASE)
        self.wait(1.0)

        # Rotate bottom-left around midpoint of LT? Simply rotate 180 deg around (-hm/2, 0) & move up -> wait:
        # Target for t_bl (L, O, Bo): upper-left outer corner (-hm, hn), L(-hm,0), T(0, hn)
        # Rotate t_bl by pi around midpoint of (L, T) -> wait: L=(-hm,0), O=(0,0), Bo=(0,-hn) ->
        # Rotate by pi around (-hm/2, 0) gives O=(0,0)->(-hm,0)=L, L->O, Bo=(0,-hn)->(-hm, hn)! Exact match!
        # Let's shift up by hn then? No, rotate(PI, about_point=(-hm/2, 0)) maps:
        #   (-hm, 0) -> (0, 0), (0, 0) -> (-hm, 0), (0, -hn) -> (-hm, hn) -> fills triangle (-hm,0)-(0,0)-(-hm,hn) -> overlaps t_ul?
        # Wait: t_ul is (-hm,0)-(0,0)-(0,hn). Complementary triangle to make rectangle [-hm,0]x[0,hn] is (-hm,0)-(-hm,hn)-(0,hn)!
        # Check reflection/rotation of t_bl (L=(-hm,0), O=(0,0), Bo=(0,-hn)):
        # Rotate 180 deg around midpoint of L and T? Midpoint of L(-hm,0) and T(0,hn) is (-hm/2, hn/2):
        #   L(-hm,0) -> (0, hn)=T
        #   O(0,0) -> (-hm, hn) = top-left corner!
        #   Bo(0,-hn) -> (-hm, 2*hn) -> NO!
        # Translation of t_br (O=(0,0), R=(hm,0), Bo=(0,-hn)) by (-hm, +hn):
        #   O -> (-hm, hn) (top-left!), R -> (0, hn) = T, Bo -> (-hm, 0) = L! EXACT MATCH without even rotating!
        # And translation of t_bl (L=(-hm,0), O=(0,0), Bo=(0,-hn)) by (+hm, +hn):
        #   L -> (0, hn) = T, O -> (hm, hn) (top-right!), Bo -> (hm, 0) = R! EXACT MATCH!
        self.set_caption("Trượt hai mảnh dưới lên ghép khít → hình chữ nhật m × (n/2).")
        self.play(
            t_br.animate.shift(np.array([-hm, hn, 0.0])),
            t_bl.animate.shift(np.array([hm, hn, 0.0])),
            FadeOut(diag_n, lbl_n),
            run_time=3.2,
            rate_func=EASE,
        )
        rh_rect = Rectangle(width=2 * hm, height=hn, stroke_color=GOLD, stroke_width=3.2).move_to([0, hn / 2, 0])
        lbl_halfn = Text("n / 2", font="Noto Sans", weight=BOLD, font_size=24, color=GOLD).next_to(rh_rect, RIGHT, buff=0.2)
        self.play(Create(rh_rect), FadeIn(lbl_halfn), run_time=1.4, rate_func=EASE)
        self.set_pill("S hình thoi = 1/2 · m · n", color=GOLD)
        self.wait(2.2)

        self.play(FadeOut(t_ul, t_ur, t_bl, t_br, diag_m, ra_rh, lbl_m, rh_rect, lbl_halfn), run_time=1.0, rate_func=EASE)

        # --- ACT 4: Two Identical Trapezoids -> Parallelogram ---
        self.set_top_info("hình thang → nhân đôi & xoay 180° thành hình bình hành")
        self.set_caption("Lấy hai hình thang giống hệt nhau, xoay ngược một hình ghép lại.")

        # Trapezoid 1: bottom a=3.0 (from -2.8 to 0.2), top b=1.6 (from -2.2 to -0.6), h=2.2 (y from -1.1 to 1.1)
        P1 = np.array([-2.8, -1.1, 0.0])
        P2 = np.array([0.2, -1.1, 0.0])
        P3 = np.array([-0.6, 1.1, 0.0])
        P4 = np.array([-2.2, 1.1, 0.0])
        mid_side = 0.5 * (P2 + P3)  # (-0.2, 0.0, 0.0)

        trap1 = Polygon(P1, P2, P3, P4, stroke_color=ICE_BLUE, stroke_width=2.8, fill_color=INDIGO, fill_opacity=0.30)
        trap2 = Polygon(P1, P2, P3, P4, stroke_color=CYAN, stroke_width=2.8, fill_color=CYAN, fill_opacity=0.35)
        h_tr_line = glow_dashed_line(P4, [P4[0], P1[1], 0], GOLD, width=2.6)
        ra_tr = right_angle_mark([P4[0], P1[1], 0], P4, P2, GOLD, size=0.24)
        lbl_a2 = Text("a", font="Noto Sans", weight=BOLD, font_size=24, color=ICE_BLUE).move_to([-1.3, -1.48, 0])
        lbl_b2 = Text("b", font="Noto Sans", weight=BOLD, font_size=24, color=ICE_BLUE).move_to([-1.4, 1.48, 0])
        lbl_h2 = Text("h", font="Noto Sans", weight=BOLD, font_size=24, color=GOLD).next_to(h_tr_line, RIGHT, buff=0.12)

        self.play(FadeIn(trap1), Create(h_tr_line), Create(ra_tr), FadeIn(lbl_a2, lbl_b2, lbl_h2), run_time=2.2, rate_func=EASE)
        self.add(trap2)
        self.play(Rotate(trap2, angle=PI, about_point=mid_side), run_time=3.2, rate_func=EASE)

        lbl_b_bot = Text("+ b", font="Noto Sans", weight=BOLD, font_size=24, color=CYAN).move_to([1.0, -1.48, 0])
        self.set_top_info("Cắt Ghép Hình Học · Bất Biến Diện Tích", color=WHITE, bold=True)
        self.set_caption("Hình bình hành đáy (a + b), cao h → chia đôi ra diện tích hình thang!")
        self.play(FadeIn(lbl_b_bot), run_time=1.0, rate_func=EASE)
        self.set_pill("S hình thang = (a + b) · h / 2", color=GOLD)
        self.wait(3.8)
