from manim import *
import numpy as np


class DeterminanteGeometrico(Scene):
    def _fit_content(self, title, content):
        safe_w = config.frame_width - 1.2
        safe_h = config.frame_height - 1.0
        slide = VGroup(title, content)

        if slide.width > safe_w:
            slide.scale_to_fit_width(safe_w)
        if slide.height > safe_h:
            slide.scale_to_fit_height(safe_h)

        title.to_edge(UP, buff=0.35)
        content.next_to(title, DOWN, buff=0.45)
        content.move_to([0, content.get_center()[1], 0])

        # Final clamp to safe area after positioning.
        if slide.width > safe_w:
            content.scale_to_fit_width(safe_w)
            content.next_to(title, DOWN, buff=0.45)
            content.move_to([0, content.get_center()[1], 0])
        if slide.height > safe_h:
            content.scale_to_fit_height(safe_h - title.height - 0.8)
            content.next_to(title, DOWN, buff=0.45)
            content.move_to([0, content.get_center()[1], 0])

        return VGroup(title, content)

    def _show_slide(self, title_text, content, wait_time=2.0):
        title = Text(title_text, font_size=40, weight=BOLD)
        slide = self._fit_content(title, content)

        if hasattr(self, "_current_slide") and self._current_slide is not None:
            self.play(FadeOut(self._current_slide, shift=DOWN * 0.15), run_time=0.5)

        self.play(FadeIn(slide, shift=UP * 0.15), run_time=0.7)
        self._current_slide = slide
        self.wait(wait_time)

    def _bullets(self, lines, font_size=28, line_spacing=0.55):
        items = [Text(f"- {line}", font_size=font_size) for line in lines]
        group = VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=line_spacing)
        return group

    def _line_intersection_demo(self, eq1, eq2, x_range, y_range, p1, p2):
        axes = Axes(
            x_range=x_range,
            y_range=y_range,
            x_length=6.0,
            y_length=4.0,
            axis_config={"include_numbers": True, "font_size": 20},
        )
        axes_labels = axes.get_axis_labels(Text("x", font_size=24), Text("y", font_size=24))

        line1 = axes.plot(eq1, color=YELLOW)
        line2 = axes.plot(eq2, color=BLUE)
        label1 = Text("reta 1", font_size=22, color=YELLOW).next_to(line1, UP)
        label2 = Text("reta 2", font_size=22, color=BLUE).next_to(line2, DOWN)

        A = np.array([[p1[0], p1[1]], [p2[0], p2[1]]], dtype=float)
        b = np.array([p1[2], p2[2]], dtype=float)
        x_sol, y_sol = np.linalg.solve(A, b)
        point = Dot(axes.c2p(x_sol, y_sol), color=RED, radius=0.06)
        point_label = Text(f"({x_sol:.2f}, {y_sol:.2f})", font_size=22, color=RED).next_to(point, RIGHT)

        chart = VGroup(axes, axes_labels, line1, line2, label1, label2, point, point_label)
        chart.scale(0.95)
        return chart

    def _build_cloud(self, plane, pts, color):
        return VGroup(
            *[
                Dot(plane.c2p(px, py), radius=0.013, color=color)
                for px, py in pts.T
            ]
        )

    def construct(self):
        self._current_slide = None

        abertura = Text("Determinante: veja acontecendo", font_size=44, weight=BOLD)
        subtitulo = Text("menos teoria, mais visual", font_size=28, color=GRAY_B)
        subtitulo.next_to(abertura, DOWN, buff=0.25)
        self.play(FadeIn(abertura, shift=UP * 0.2), FadeIn(subtitulo, shift=UP * 0.2), run_time=0.8)
        self.wait(0.8)
        self.play(FadeOut(VGroup(abertura, subtitulo), shift=UP * 0.2), run_time=0.6)

        # Cena 1: demonstracao visual do determinante (area + orientacao).
        plano = NumberPlane(
            x_range=[-2, 2, 1],
            y_range=[-2, 2, 1],
            x_length=6.8,
            y_length=4.6,
            background_line_style={"stroke_opacity": 0.4},
        ).to_edge(LEFT, buff=0.7)

        unit_pts = [(0, 0), (1, 0), (1, 1), (0, 1)]
        quadrado = Polygon(*[plano.c2p(x, y) for x, y in unit_pts], color=BLUE, fill_opacity=0.35)
        label_unit = MathTex(r"\text{area inicial}=1", color=BLUE).scale(0.75).next_to(plano, DOWN, buff=0.25)

        painel = VGroup(
            MathTex(r"\det\left(\begin{bmatrix}a & b\\ c & d\end{bmatrix}\right)=ad-bc").scale(0.9),
            MathTex(r"\det>0:\ \text{preserva orientacao}", color=YELLOW).scale(0.72),
            MathTex(r"\det<0:\ \text{inverte orientacao}", color=RED).scale(0.72),
            MathTex(r"\det=0:\ \text{achata e perde inversa}", color=GRAY_B).scale(0.72),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        painel.next_to(plano, RIGHT, buff=0.6).shift(UP * 0.35)

        det_note = MathTex(r"\det(A)=2.50", color=YELLOW).scale(0.95).next_to(painel, DOWN, buff=0.35)

        self.play(Create(plano), run_time=0.8)
        self.play(FadeIn(quadrado), FadeIn(label_unit), FadeIn(painel, shift=UP * 0.1), run_time=0.9)

        A = np.array([[2.0, 1.0], [0.5, 1.5]])
        pts_A = [tuple((A @ np.array([x, y])).tolist()) for x, y in unit_pts]
        para_A = Polygon(*[plano.c2p(x, y) for x, y in pts_A], color=YELLOW, fill_opacity=0.35)
        self.play(TransformFromCopy(quadrado, para_A), FadeIn(det_note), run_time=1.0)
        self.wait(0.6)

        B = np.array([[1.2, 0.8], [1.1, 0.2]])
        det_B = float(np.linalg.det(B))
        pts_B = [tuple((B @ np.array([x, y])).tolist()) for x, y in unit_pts]
        para_B = Polygon(*[plano.c2p(x, y) for x, y in pts_B], color=RED, fill_opacity=0.35)
        det_note_B = MathTex(rf"\det(B)={det_B:.2f}", color=RED).scale(0.95).move_to(det_note)
        self.play(Transform(para_A, para_B), Transform(det_note, det_note_B), run_time=1.0)
        self.wait(0.5)

        C = np.array([[1.0, 2.0], [0.5, 1.0]])
        pts_C = [tuple((C @ np.array([x, y])).tolist()) for x, y in unit_pts]
        flat = Polygon(*[plano.c2p(x, y) for x, y in pts_C], color=GRAY_B, fill_opacity=0.45)
        det_note_C = MathTex(r"\det(C)=0.00", color=GRAY_B).scale(0.95).move_to(det_note)
        self.play(Transform(para_A, flat), Transform(det_note, det_note_C), run_time=1.0)
        self.wait(0.9)

        bloco_demo = VGroup(plano, quadrado, para_A, label_unit, painel, det_note)
        self.play(FadeOut(bloco_demo, shift=DOWN * 0.15), run_time=0.6)

        # Cena 2: regra com revelacao gradual e estilo de codigo.
        title_rule = Text("Regra em 20 segundos", font_size=40, weight=BOLD)
        formula_rule = MathTex(r"\det\left(\begin{bmatrix}a & b\\ c & d\end{bmatrix}\right)=ad-cb").scale(0.95)
        inv_rule = MathTex(r"\text{Se }\det(A)=0,\ A^{-1}\ \text{nao existe.}").scale(0.95)
        code_line = Text("detA = np.linalg.det(A)", font="Consolas", font_size=30, color=BLUE_B)
        code_box = RoundedRectangle(corner_radius=0.12, width=code_line.width + 0.6, height=code_line.height + 0.42)
        code_box.set_stroke(BLUE_D, width=2)
        code_box.set_fill(BLUE_E, opacity=0.2)
        code_tag = Text("python", font="Consolas", font_size=18, color=BLUE_A)
        code_tag.next_to(code_box, UP, buff=0.08).align_to(code_box, LEFT)

        code_group = VGroup(code_box, code_line, code_tag)
        code_line.move_to(code_box.get_center())
        rule_content = VGroup(formula_rule, inv_rule, code_group).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        rule_slide = self._fit_content(title_rule, rule_content)

        formula_rule.set_opacity(0)
        inv_rule.set_opacity(0)
        code_box.set_opacity(0)
        code_tag.set_opacity(0)
        code_line.set_opacity(0)

        self.play(FadeIn(rule_slide, shift=UP * 0.1), run_time=0.7)
        self._current_slide = rule_slide
        formula_rule.set_opacity(1)
        inv_rule.set_opacity(1)
        self.play(Write(formula_rule), run_time=0.9)
        self.play(FadeIn(inv_rule, shift=UP * 0.1), run_time=0.7)
        code_box.set_opacity(1)
        code_tag.set_opacity(1)
        self.play(Create(code_box), FadeIn(code_tag, shift=UP * 0.05), run_time=0.45)
        code_line.set_opacity(1)
        self.play(AddTextLetterByLetter(code_line), run_time=1.0)
        self.wait(1.0)

        # Cena 3: interseccao de retas com transicao para caso paralelo.
        axes = Axes(
            x_range=[0, 3, 0.5],
            y_range=[0, 10, 1],
            x_length=6.0,
            y_length=4.0,
            axis_config={"include_numbers": True, "font_size": 18},
        )
        line_fast = axes.plot(lambda x: 5 * x + 3, color=YELLOW)
        line_slow = axes.plot(lambda x: 2 * x + 5, color=BLUE)
        point_hit = Dot(axes.c2p(2 / 3, 19 / 3), color=RED, radius=0.06)

        eqs = VGroup(
            MathTex(r"y=5x+3").set_color(YELLOW),
            MathTex(r"y=2x+5").set_color(BLUE),
            MathTex(r"\text{ponto de encontro}=\text{solucao do sistema}", color=RED).scale(0.7),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)

        intersec_content = VGroup(VGroup(axes, line_fast, line_slow, point_hit), eqs).arrange(RIGHT, buff=0.55, aligned_edge=UP)
        self._show_slide("Interseccao de Retas", intersec_content, wait_time=1.2)

        paralelo = axes.plot(lambda x: 5 * x + 1, color=GREEN)
        sem_sol = MathTex(r"\text{mesma inclinacao}\Rightarrow\text{paralelas}\Rightarrow\det=0", color=GREEN).scale(0.72)
        sem_sol_box = SurroundingRectangle(sem_sol, buff=0.15, color=GREEN, stroke_width=2)
        sem_sol_group = VGroup(sem_sol_box, sem_sol).to_edge(DOWN, buff=0.35)
        seta = Arrow(sem_sol_group.get_top() + UP * 0.05, axes.c2p(1.6, 9.0), buff=0.1, color=GREEN)
        self.play(
            Transform(line_slow, paralelo),
            Transform(eqs[1], MathTex(r"y=5x+1").set_color(GREEN).move_to(eqs[1])),
            FadeOut(eqs[2]),
            FadeOut(point_hit),
            run_time=1.1,
        )
        self.play(FadeIn(sem_sol_group, shift=UP * 0.08), GrowArrow(seta), run_time=0.8)
        self.wait(1.0)
        self.play(FadeOut(sem_sol_group), FadeOut(seta), run_time=0.4)

        # Cena 4: problema dos corredores com animacao de encontro.
        eixo_tempo = Axes(
            x_range=[0, 1.2, 0.2],
            y_range=[2, 8, 1],
            x_length=6.2,
            y_length=3.9,
            axis_config={"include_numbers": True, "font_size": 18},
        )
        eixos_label = eixo_tempo.get_axis_labels(Text("tempo (h)", font_size=22), Text("km", font_size=22))
        reta_1 = eixo_tempo.plot(lambda t: 5 * t + 3, color=YELLOW)
        reta_2 = eixo_tempo.plot(lambda t: 2 * t + 5, color=BLUE)
        eq_runner = VGroup(
            MathTex(r"y_1=5x+3").set_color(YELLOW),
            MathTex(r"y_2=2x+5").set_color(BLUE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)

        runner_content = VGroup(VGroup(eixo_tempo, eixos_label, reta_1, reta_2), eq_runner).arrange(RIGHT, buff=0.5, aligned_edge=UP)
        self._show_slide("Corredores: Onde Se Encontram?", runner_content, wait_time=0.8)

        t_tracker = ValueTracker(0.0)
        ponto_1 = Dot(color=YELLOW, radius=0.065)
        ponto_2 = Dot(color=BLUE, radius=0.065)
        ponto_1.add_updater(lambda m: m.move_to(eixo_tempo.c2p(t_tracker.get_value(), 5 * t_tracker.get_value() + 3)))
        ponto_2.add_updater(lambda m: m.move_to(eixo_tempo.c2p(t_tracker.get_value(), 2 * t_tracker.get_value() + 5)))

        self.add(ponto_1, ponto_2)
        self.play(t_tracker.animate.set_value(2 / 3), run_time=2.4, rate_func=linear)
        ponto_1.clear_updaters()
        ponto_2.clear_updaters()

        ponto_encontro = Dot(eixo_tempo.c2p(2 / 3, 19 / 3), color=RED, radius=0.08)
        txt_encontro = MathTex(r"\text{encontro: }x=\frac{2}{3}\,h,\ y=\frac{19}{3}\,km", color=RED).scale(0.85).to_edge(DOWN, buff=0.38)
        self.play(FadeIn(ponto_encontro), Flash(ponto_encontro, color=RED), FadeIn(txt_encontro, shift=UP * 0.08), run_time=0.9)
        self.wait(1.1)
        self.play(FadeOut(VGroup(ponto_1, ponto_2, ponto_encontro, txt_encontro), shift=DOWN * 0.08), run_time=0.5)

        # Cena 5: nuvem de pontos e escala de area.
        np.random.seed(7)
        X = np.random.uniform(-0.5, 0.5, size=(2, 420))
        plane_cloud = NumberPlane(
            x_range=[-2, 2, 1],
            y_range=[-2, 2, 1],
            x_length=6.6,
            y_length=4.2,
            background_line_style={"stroke_opacity": 0.45},
        )
        cloud_x = self._build_cloud(plane_cloud, X, RED)
        info_cloud = MathTex(r"\text{vermelho: original}", color=RED).scale(0.72)
        info_cloud_2 = MathTex(r"\text{azul: transformado}", color=BLUE).scale(0.72).next_to(info_cloud, DOWN, buff=0.15)
        info_group = VGroup(info_cloud, info_cloud_2)
        content_cloud = VGroup(VGroup(plane_cloud, cloud_x), info_group).arrange(DOWN, buff=0.3)
        self._show_slide("Area e Determinante", content_cloud, wait_time=1.2)

        A2 = np.array([[2.0, 0.0], [0.0, 2.0]])
        cloud_y2 = self._build_cloud(plane_cloud, A2 @ X, BLUE)
        note_det4 = MathTex(r"\det=4\Rightarrow\text{area quadruplica}", color=YELLOW).scale(0.78).next_to(info_group, DOWN, buff=0.3)
        self.play(FadeIn(cloud_y2), FadeIn(note_det4), run_time=0.9)

        d_values = [1.5, 2.0, 0.0]
        current_cloud = cloud_y2
        current_note = note_det4
        for d in d_values:
            A_d = np.array([[1.0, 0.0], [0.0, d]]) if d != 0 else np.array([[0.0, 0.0], [0.0, 0.0]])
            det_d = float(np.linalg.det(A_d))
            next_cloud = self._build_cloud(plane_cloud, A_d @ X, BLUE) if d != 0 else Dot(plane_cloud.c2p(0, 0), radius=0.09, color=BLUE)
            note_tex = (
                rf"A=\begin{{bmatrix}}1&0\\0&{d:g}\end{{bmatrix}},\ \det={det_d:.2f}"
                if d != 0
                else r"A=\begin{bmatrix}0&0\\0&0\end{bmatrix},\ \det=0.00\Rightarrow\text{vira um ponto}"
            )
            next_note = MathTex(
                note_tex,
                color=YELLOW if det_d > 0 else GRAY_B,
            ).scale(0.78).move_to(current_note)
            self.play(ReplacementTransform(current_cloud, next_cloud), Transform(current_note, next_note), run_time=0.9)
            self.wait(0.55)
            current_cloud = next_cloud

        # Cena final curta.
        resumo = self._bullets(
            [
                "det controla area e orientacao.",
                "det=0 significa sem inversa.",
                "na pratica: interseccao de retas e escala de formas.",
            ],
            font_size=30,
            line_spacing=0.45,
        )
        self._show_slide("Resumo", resumo, wait_time=2.5)
