"""Mathalon-style reel: Chu nhat, Binh hanh, Thoi, Thang can (math-junior)."""
import math
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, p3, glow_orb, make_point_badge, glow_line,
    glow_dashed_line, right_angle_mark, streaming_particles,
    ICE_BLUE, INDIGO, CYAN, SKY_BLUE, EMERALD, GOLD, GOLD_SOFT,
)

VO_CUES = [
    (0.5, "Bác thợ mộc đóng một khung cửa hình chữ nhật: bốn góc vuông và hai đường chéo A C, B D bằng nhau."),
    (7.6, "Khi khung cửa bị xô nghiêng sang bên, nó biến thành hình bình hành. Một đường chéo dài ra, đường kia ngắn lại."),
    (15.2, "Dù nghiêng bao nhiêu, hai đường chéo vẫn luôn cắt nhau ngay tại trung điểm O của mỗi đường."),
    (22.2, "Kéo khung về cho đến khi hai đường chéo bằng nhau trở lại, bốn góc lập tức vuông vắn thành hình chữ nhật."),
    (29.2, "Tương tự, nếu đẩy nghiêng một hình vuông có bốn cạnh bằng nhau, ta thu được hình thoi."),
    (36.0, "Hai đường chéo hình thoi không còn bằng nhau nữa, nhưng luôn cắt nhau vuông góc chín mươi độ tại trung điểm O."),
    (43.2, "Cuối cùng là hình thang cân: chỉ có một cặp đáy song song, hai cạnh bên đối xứng và hai đường chéo bằng nhau."),
    (50.8, "Nhớ bí quyết đường chéo: bằng nhau ở chữ nhật và thang cân, vuông góc ở hình thoi, và cắt tại trung điểm ở cả ba hình bình hành."),
]


class QuadrilateralsDiagonalsReel(MathalonScene):
    def construct(self):
        self.setup_layout("Bốn Tứ Giác, Hai Đường Chéo", "bí quyết chiếc thước cuộn")

        # --- ACT 1 & 2: Rectangle <-> Parallelogram morph ---
        w_tr = ValueTracker(2.4)
        h_tr = ValueTracker(1.55)
        sh_tr = ValueTracker(0.0)
        ph_tr = ValueTracker(0.0)

        def quad_pts():
            w, h, s = w_tr.get_value(), h_tr.get_value(), sh_tr.get_value()
            A = np.array([-w - s * 0.5, -h, 0.0])
            B = np.array([w - s * 0.5, -h, 0.0])
            C = np.array([w + s * 0.5, h, 0.0])
            D = np.array([-w + s * 0.5, h, 0.0])
            return A, B, C, D

        def dyn_para():
            A, B, C, D = quad_pts()
            O = 0.5 * (A + C)
            dAC = float(np.linalg.norm(C - A))
            dBD = float(np.linalg.norm(D - B))
            is_rect = abs(dAC - dBD) < 0.04
            col_d1 = GOLD if is_rect else CYAN
            col_d2 = GOLD if is_rect else INDIGO

            g = VGroup(
                Polygon(A, B, C, D, stroke_width=0, fill_color=SKY_BLUE, fill_opacity=0.14),
                glow_line(A, B, ICE_BLUE, width=3.0),
                glow_line(B, C, ICE_BLUE, width=3.0),
                glow_line(C, D, ICE_BLUE, width=3.0),
                glow_line(D, A, ICE_BLUE, width=3.0),
                glow_line(A, C, col_d1, width=2.8, opacity=0.95),
                glow_line(B, D, col_d2, width=2.8, opacity=0.95),
            )
            if is_rect:
                g.add(
                    right_angle_mark(A, B, D, GOLD, size=0.24),
                    right_angle_mark(B, A, C, GOLD, size=0.24),
                    right_angle_mark(C, B, D, GOLD, size=0.24),
                    right_angle_mark(D, A, C, GOLD, size=0.24),
                    streaming_particles(A, C, ph_tr.get_value(), GOLD_SOFT, seed=11),
                )
            for pt, name, off in [
                (A, "A", [-0.30, -0.28]),
                (B, "B", [0.30, -0.28]),
                (C, "C", [0.30, 0.28]),
                (D, "D", [-0.30, 0.28]),
            ]:
                g.add(glow_orb(pt, SKY_BLUE, radius=0.078))
                g.add(make_point_badge(name, pt, off, SKY_BLUE))
            g.add(glow_orb(O, GOLD, radius=0.085))
            g.add(make_point_badge("O", O, [0.0, -0.36], GOLD))
            return g

        self.set_top_info("hình chữ nhật: 4 góc vuông · AC = BD")
        self.set_caption("Hình chữ nhật có bốn góc vuông và hai đường chéo bằng nhau.")
        para_mob = always_redraw(dyn_para)
        self.add(para_mob)
        self.set_pill("hiệu hai đường chéo |AC − BD| = 0.000", color=GOLD)
        self.play(ph_tr.animate.set_value(2.5), run_time=4.8, rate_func=linear)

        # Shear smoothly into Parallelogram
        self.set_top_info("đẩy nghiêng → hình bình hành (AC ≠ BD)")
        self.set_caption("Đẩy nghiêng thành hình bình hành: một đường chéo dài ra, đường kia ngắn lại.")
        self.play(sh_tr.animate.set_value(1.55), ph_tr.animate.set_value(5.0), run_time=3.2, rate_func=EASE)
        self.set_pill("độ lệch trung điểm O: 0.00000 px", color=GOLD)
        self.wait(1.6)

        self.set_caption("Nhưng giao điểm O vẫn luôn là trung điểm của cả hai đường chéo!")
        self.play(sh_tr.animate.set_value(-1.45), ph_tr.animate.set_value(7.5), run_time=3.4, rate_func=EASE)
        self.play(sh_tr.animate.set_value(1.25), ph_tr.animate.set_value(9.5), run_time=2.8, rate_func=EASE)

        # Snap back to Rectangle
        self.set_top_info("kéo về AC = BD → khung vuông vắn trở lại")
        self.set_caption("Chỉ cần đo AC = BD là chắc chắn khung đã vuông góc!")
        self.play(sh_tr.animate.set_value(0.0), ph_tr.animate.set_value(12.0), run_time=2.8, rate_func=EASE)
        self.set_pill("|AC − BD| = 0.000 → góc vuông 90.000°", color=GOLD)
        self.wait(2.2)

        self.remove(para_mob)

        # --- ACT 3: Square -> Rhombus (Diagonals always perpendicular) ---
        self.set_top_info("hình vuông → đẩy nghiêng thành hình thoi")
        self.set_caption("Đẩy nghiêng hình vuông (4 cạnh bằng nhau) ta được hình thoi.")

        side_L = 2.65
        ang_tr = ValueTracker(math.pi / 2.0)

        def dyn_rhombus():
            th = ang_tr.get_value()
            # Vertices centered at origin with side length side_L
            half_d1 = side_L * math.cos(th / 2.0)
            half_d2 = side_L * math.sin(th / 2.0)
            A = np.array([-half_d1, 0.0, 0.0])
            B = np.array([0.0, -half_d2, 0.0])
            C = np.array([half_d1, 0.0, 0.0])
            D = np.array([0.0, half_d2, 0.0])
            g = VGroup(
                Polygon(A, B, C, D, stroke_width=0, fill_color=CYAN, fill_opacity=0.16),
                glow_line(A, B, ICE_BLUE, width=3.0),
                glow_line(B, C, ICE_BLUE, width=3.0),
                glow_line(C, D, ICE_BLUE, width=3.0),
                glow_line(D, A, ICE_BLUE, width=3.0),
                glow_line(A, C, GOLD, width=3.0),
                glow_line(B, D, GOLD, width=3.0),
                right_angle_mark(ORIGIN, C, D, GOLD, size=0.28),
                streaming_particles(A, C, ph_tr.get_value(), GOLD_SOFT, seed=21),
            )
            for pt, name, off in [
                (A, "A", [-0.34, 0.0]),
                (B, "B", [0.0, -0.34]),
                (C, "C", [0.34, 0.0]),
                (D, "D", [0.0, 0.34]),
            ]:
                g.add(glow_orb(pt, CYAN, radius=0.078))
                g.add(make_point_badge(name, pt, off, CYAN))
            g.add(glow_orb(ORIGIN, GOLD, radius=0.085))
            g.add(make_point_badge("O", ORIGIN, [0.30, -0.30], GOLD))
            return g

        rhomb_mob = always_redraw(dyn_rhombus)
        self.add(rhomb_mob)
        self.set_pill("góc giữa hai đường chéo: 90.000°", color=GOLD)
        self.play(ang_tr.animate.set_value(0.95), ph_tr.animate.set_value(15.0), run_time=3.4, rate_func=EASE)

        self.set_caption("Hai đường chéo hình thoi luôn vuông góc 90° tại trung điểm O.")
        self.play(ang_tr.animate.set_value(2.15), ph_tr.animate.set_value(18.0), run_time=3.4, rate_func=EASE)
        self.play(ang_tr.animate.set_value(1.15), ph_tr.animate.set_value(20.5), run_time=2.8, rate_func=EASE)
        self.wait(1.6)
        self.remove(rhomb_mob)

        # --- ACT 4: Isosceles Trapezoid ---
        self.set_top_info("hình thang cân: 1 cặp đáy song song · AC = BD")
        self.set_caption("Hình thang cân đối xứng qua trục đứng, có hai đường chéo bằng nhau.")

        top_w = ValueTracker(1.45)

        def dyn_trap():
            tw = top_w.get_value()
            bw = 2.85
            hh = 1.65
            A = np.array([-bw, -hh, 0.0])
            B = np.array([bw, -hh, 0.0])
            C = np.array([tw, hh, 0.0])
            D = np.array([-tw, hh, 0.0])
            g = VGroup(
                Polygon(A, B, C, D, stroke_width=0, fill_color=INDIGO, fill_opacity=0.16),
                glow_dashed_line([0, -2.55, 0], [0, 2.55, 0], EMERALD, width=2.2, opacity=0.85),
                glow_line(A, B, ICE_BLUE, width=3.0),
                glow_line(C, D, ICE_BLUE, width=3.0),
                glow_line(A, D, CYAN, width=3.0),
                glow_line(B, C, CYAN, width=3.0),
                glow_line(A, C, GOLD, width=2.9),
                glow_line(B, D, GOLD, width=2.9),
                streaming_particles(A, C, ph_tr.get_value(), GOLD_SOFT, seed=31),
            )
            for pt, name, off in [
                (A, "A", [-0.30, -0.28]),
                (B, "B", [0.30, -0.28]),
                (C, "C", [0.30, 0.28]),
                (D, "D", [-0.30, 0.28]),
            ]:
                g.add(glow_orb(pt, INDIGO, radius=0.078))
                g.add(make_point_badge(name, pt, off, INDIGO))
            return g

        trap_mob = always_redraw(dyn_trap)
        self.add(trap_mob)
        self.set_pill("hai cạnh bên AD = BC · hai đường chéo AC = BD", color=GOLD)
        self.play(top_w.animate.set_value(2.15), ph_tr.animate.set_value(23.5), run_time=3.2, rate_func=EASE)
        self.play(top_w.animate.set_value(1.15), ph_tr.animate.set_value(26.5), run_time=3.2, rate_func=EASE)

        self.set_top_info("Bốn Tứ Giác · Quy Luật Đường Chéo", color=WHITE, bold=True)
        self.set_caption("Ghi nhớ đường chéo: bằng nhau, vuông góc hay cắt tại trung điểm.")
        self.play(top_w.animate.set_value(1.65), ph_tr.animate.set_value(30.0), run_time=4.0, rate_func=EASE)
        self.wait(1.6)
