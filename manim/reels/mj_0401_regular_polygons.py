"""Mathalon-style reel: Tam giac deu, Hinh vuong, Luc giac deu (math-junior)."""
import math
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, p3, glow_orb, make_point_badge, glow_line,
    right_angle_mark, streaming_particles,
    ICE_BLUE, INDIGO, CYAN, SKY_BLUE, EMERALD, GOLD, GOLD_SOFT,
)

VO_CUES = [
    (0.5, "Bắt đầu bằng đoạn thẳng A B. Mở compa đúng bằng độ dài cạnh, vẽ hai cung tròn tâm A và tâm B."),
    (7.2, "Hai cung tròn cắt nhau tại đỉnh C, tạo thành tam giác đều với ba cạnh bằng nhau và mỗi góc đúng sáu mươi độ."),
    (14.5, "Bây giờ, đặt sáu tam giác đều giống hệt nhau xoay quanh một tâm O chung."),
    (21.5, "Sáu góc sáu mươi độ khép kín trọn vẹn ba trăm sáu mươi độ, tự động tạo ra một lục giác đều hoàn hảo."),
    (28.8, "Ba đường chéo chính đi qua tâm O luôn dài gấp đôi cạnh, còn mỗi góc ở đỉnh bằng đúng một trăm hai mươi độ."),
    (36.2, "Tương tự, với hình vuông, hai đường chéo bằng nhau và cắt nhau vuông góc ngay tại trung điểm O."),
    (43.2, "Bốn hình vuông xếp quanh một đỉnh tạo tổng góc bốn lần chín mươi bằng ba trăm sáu mươi độ, lát kín mặt phẳng."),
    (50.2, "Dù phóng to hay xoay theo mọi góc, các tỷ lệ cạnh và góc của ba hình đều luôn bất biến tuyệt đối."),
]


class RegularPolygonsReel(MathalonScene):
    def construct(self):
        self.setup_layout("Ba Hình Đều, Một Vòng Tròn", "xoay quanh tâm 360°")

        # --- ACT 1: Construct Equilateral Triangle with Compass Arcs ---
        R = 2.35
        A = np.array([-R / 2.0, -0.75, 0.0])
        B = np.array([R / 2.0, -0.75, 0.0])
        C = np.array([0.0, -0.75 + R * math.sqrt(3) / 2.0, 0.0])

        self.set_top_info("dựng tam giác đều bằng thước & compa")
        self.set_caption("Mở compa bằng cạnh AB, vẽ hai cung tròn tâm A và B.")

        seg_AB = glow_line(A, B, ICE_BLUE, width=3.0, opacity=0.95)
        orb_A = glow_orb(A, CYAN)
        orb_B = glow_orb(B, CYAN)
        lbl_A = make_point_badge("A", A, [-0.32, -0.26], CYAN)
        lbl_B = make_point_badge("B", B, [0.32, -0.26], CYAN)

        self.play(Create(seg_AB), FadeIn(orb_A, orb_B, lbl_A, lbl_B), run_time=2.0, rate_func=EASE)

        arc_A = Arc(radius=R, start_angle=-0.12, angle=1.35, arc_center=A, stroke_color=INDIGO, stroke_width=2.4, stroke_opacity=0.88)
        arc_B = Arc(radius=R, start_angle=math.pi - 1.23, angle=1.35, arc_center=B, stroke_color=SKY_BLUE, stroke_width=2.4, stroke_opacity=0.88)
        self.play(Create(arc_A), Create(arc_B), run_time=2.4, rate_func=EASE)

        orb_C = glow_orb(C, GOLD)
        lbl_C = make_point_badge("C", C, [0.0, 0.36], GOLD)
        seg_AC = glow_line(A, C, ICE_BLUE, width=3.0, opacity=0.95)
        seg_BC = glow_line(B, C, ICE_BLUE, width=3.0, opacity=0.95)
        ang_A = Arc(radius=0.48, start_angle=0, angle=math.pi / 3, arc_center=A, stroke_color=GOLD, stroke_width=2.2)
        ang_txt = Text("60°", font="Noto Sans", weight=BOLD, font_size=22, color=GOLD).move_to(A + np.array([0.74, 0.36, 0]))

        self.set_caption("Giao điểm C tạo tam giác đều: 3 cạnh bằng nhau, góc 60°.")
        self.play(FadeIn(orb_C, scale=0.6), FadeIn(lbl_C), Create(seg_AC), Create(seg_BC), run_time=2.1, rate_func=EASE)
        self.play(Create(ang_A), FadeIn(ang_txt), run_time=1.0, rate_func=EASE)
        self.set_pill("3 cạnh bằng nhau · mỗi góc = 60.000°", color=GOLD)
        self.wait(2.2)

        act1_grp = VGroup(seg_AB, seg_AC, seg_BC, arc_A, arc_B, orb_A, orb_B, orb_C, lbl_A, lbl_B, lbl_C, ang_A, ang_txt)
        self.play(FadeOut(act1_grp), run_time=1.1, rate_func=EASE)

        # --- ACT 2: 6 Equilateral Triangles -> Regular Hexagon ---
        self.set_top_info("6 tam giác đều quanh tâm O → lục giác đều")
        self.set_caption("Xếp 6 tam giác đều quanh tâm O: 6 × 60° = 360°.")

        O = np.array([0.0, 0.1, 0.0])
        R_hex = 2.65
        circ = Circle(radius=R_hex, stroke_color=SKY_BLUE, stroke_width=2.0, stroke_opacity=0.65).move_to(O)
        orb_O = glow_orb(O, GOLD)
        lbl_O = make_point_badge("O", O, [0.0, -0.36], GOLD)
        self.play(Create(circ), FadeIn(orb_O, lbl_O), run_time=1.8, rate_func=EASE)

        hex_pts = [O + np.array([R_hex * math.cos(k * math.pi / 3), R_hex * math.sin(k * math.pi / 3), 0.0]) for k in range(6)]
        tri_colors = [INDIGO, CYAN, SKY_BLUE, INDIGO, CYAN, SKY_BLUE]
        tris = VGroup()
        spokes = VGroup()
        edges = VGroup()
        vert_orbs = VGroup()
        vert_lbls = VGroup()
        names = ["A", "B", "C", "D", "E", "F"]

        for k in range(6):
            p1, p2 = hex_pts[k], hex_pts[(k + 1) % 6]
            tri = Polygon(O, p1, p2, stroke_width=0, fill_color=tri_colors[k], fill_opacity=0.22)
            tris.add(tri)
            spokes.add(glow_line(O, p1, INDIGO, width=2.0, opacity=0.78))
            edges.add(glow_line(p1, p2, ICE_BLUE, width=2.9, opacity=0.95))
            vert_orbs.add(glow_orb(p1, CYAN))
            out_dir = (p1 - O) / np.linalg.norm(p1 - O)
            vert_lbls.add(make_point_badge(names[k], p1, out_dir[:2] * 0.36, CYAN))

        for k in range(6):
            self.play(
                FadeIn(tris[k]), Create(spokes[k]), Create(edges[k]),
                FadeIn(vert_orbs[k], scale=0.6), FadeIn(vert_lbls[k]),
                run_time=1.15, rate_func=EASE,
            )

        self.set_pill("tổng góc quanh tâm O: 6 × 60° = 360.000°", color=GOLD)
        self.wait(1.6)

        # Highlight 3 main diagonals AD, BE, CF = 2a
        self.set_caption("Ba đường chéo chính AD, BE, CF cắt nhau tại O và dài 2a.")
        diags = VGroup(
            glow_line(hex_pts[0], hex_pts[3], GOLD, width=3.2, opacity=0.96),
            glow_line(hex_pts[1], hex_pts[4], GOLD, width=3.2, opacity=0.96),
            glow_line(hex_pts[2], hex_pts[5], GOLD, width=3.2, opacity=0.96),
        )
        self.play(Create(diags), run_time=2.2, rate_func=EASE)
        self.set_pill("mỗi góc đỉnh = 120° · đường chéo chính = 2a", color=GOLD)
        self.wait(2.4)

        act2_grp = VGroup(circ, tris, spokes, edges, diags, vert_orbs, vert_lbls, orb_O, lbl_O)
        self.play(FadeOut(act2_grp), run_time=1.1, rate_func=EASE)

        # --- ACT 3: Square + Diagonals + 4-Square Tiling ---
        self.set_top_info("hình vuông: 2 đường chéo bằng nhau & vuông góc")
        self.set_caption("Hình vuông có hai đường chéo bằng nhau, vuông góc tại O.")

        s = 2.0
        sq_pts = [
            np.array([-s, -s, 0.0]),
            np.array([s, -s, 0.0]),
            np.array([s, s, 0.0]),
            np.array([-s, s, 0.0]),
        ]
        sq_edges = VGroup(*[glow_line(sq_pts[i], sq_pts[(i + 1) % 4], ICE_BLUE, width=3.0) for i in range(4)])
        sq_ra = VGroup(*[right_angle_mark(sq_pts[i], sq_pts[(i - 1) % 4], sq_pts[(i + 1) % 4], SKY_BLUE, size=0.26) for i in range(4)])
        sq_orbs = VGroup(*[glow_orb(p, CYAN) for p in sq_pts])
        sq_diag1 = glow_line(sq_pts[0], sq_pts[2], GOLD, width=3.0)
        sq_diag2 = glow_line(sq_pts[1], sq_pts[3], GOLD, width=3.0)
        sq_center_ra = right_angle_mark(ORIGIN, sq_pts[2], sq_pts[3], GOLD, size=0.28)
        sq_O = glow_orb(ORIGIN, GOLD)
        sq_lblO = make_point_badge("O", ORIGIN, [0.0, -0.36], GOLD)

        self.play(Create(sq_edges), Create(sq_ra), FadeIn(sq_orbs), run_time=2.2, rate_func=EASE)
        self.play(Create(sq_diag1), Create(sq_diag2), Create(sq_center_ra), FadeIn(sq_O, sq_lblO), run_time=2.2, rate_func=EASE)
        self.set_pill("AC = BD · góc cắt tại O = 90.000°", color=GOLD)
        self.wait(1.8)

        # 4 Squares tiling around a common vertex
        self.set_top_info("lát phẳng quanh một đỉnh: 4 × 90° = 360°")
        self.set_caption("Bốn hình vuông ghép quanh một đỉnh khép kín 360°.")
        sq_grp = VGroup(sq_edges, sq_ra, sq_orbs, sq_diag1, sq_diag2, sq_center_ra, sq_O, sq_lblO)
        self.play(FadeOut(sq_grp), run_time=0.9, rate_func=EASE)

        tile_s = 1.65
        t_colors = [INDIGO, CYAN, SKY_BLUE, EMERALD]
        offsets = [(-tile_s / 2, tile_s / 2), (tile_s / 2, tile_s / 2), (tile_s / 2, -tile_s / 2), (-tile_s / 2, -tile_s / 2)]
        tiles = VGroup()
        for (ox, oy), col in zip(offsets, t_colors):
            sq = Square(side_length=tile_s, stroke_color=ICE_BLUE, stroke_width=2.6, fill_color=col, fill_opacity=0.26).move_to([ox, oy, 0])
            tiles.add(sq)
        center_orb = glow_orb(ORIGIN, GOLD)
        center_ring = Circle(radius=0.45, stroke_color=GOLD, stroke_width=2.6).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(t, scale=0.85) for t in tiles], lag_ratio=0.35), run_time=3.0, rate_func=EASE)
        self.play(Create(center_ring), FadeIn(center_orb), run_time=1.3, rate_func=EASE)
        self.set_pill("lát kín mặt phẳng: 4 × 90° = 360.000°", color=GOLD)
        self.wait(1.8)

        self.play(FadeOut(tiles, center_ring, center_orb), run_time=0.9, rate_func=EASE)

        # --- ACT 4: Smooth Scaling & Rotation Invariance of Regular Hexagon ---
        self.set_top_info("Đa giác đều · Bất biến tỷ lệ cạnh và góc", color=WHITE, bold=True)
        self.set_caption("Dù phóng to hay xoay, tỷ lệ cạnh và góc luôn bất biến.")

        rad_tr = ValueTracker(2.2)
        ang_tr = ValueTracker(0.0)
        ph_tr = ValueTracker(0.0)

        def dyn_hex():
            r = rad_tr.get_value()
            th = ang_tr.get_value()
            pts = [np.array([r * math.cos(th + k * math.pi / 3), r * math.sin(th + k * math.pi / 3), 0.0]) for k in range(6)]
            g = VGroup(Circle(radius=r, stroke_color=SKY_BLUE, stroke_width=1.8, stroke_opacity=0.55))
            for k in range(6):
                g.add(Line(ORIGIN, pts[k], stroke_color=INDIGO, stroke_width=1.8, stroke_opacity=0.65))
                g.add(glow_line(pts[k], pts[(k + 1) % 6], ICE_BLUE, width=2.8, opacity=0.95))
            g.add(glow_line(pts[0], pts[3], GOLD, width=3.0, opacity=0.95))
            g.add(streaming_particles(pts[0], pts[3], ph_tr.get_value(), color=GOLD_SOFT, seed=7))
            for p in pts:
                g.add(glow_orb(p, CYAN, radius=0.075))
            g.add(glow_orb(ORIGIN, GOLD, radius=0.082))
            return g

        dyn = always_redraw(dyn_hex)
        self.add(dyn)
        self.set_pill("sai số cạnh & góc: 0.00000", color=GOLD)
        self.play(rad_tr.animate.set_value(2.95), ang_tr.animate.set_value(math.pi / 3), ph_tr.animate.set_value(3.0), run_time=3.2, rate_func=EASE)
        self.play(rad_tr.animate.set_value(2.15), ang_tr.animate.set_value(2 * math.pi / 3), ph_tr.animate.set_value(6.0), run_time=3.2, rate_func=EASE)
        self.wait(1.4)
