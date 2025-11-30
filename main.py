from manimlib import *
from manimlib.animation import *


class HelloWorld(InteractiveScene):
    def construct(self):
        # Create rectangle
        rect = Rectangle(
            width=3,
            height=4,
        )

        self.play(ShowCreation(rect))
        self.wait(2)

        # Create line
        ur = rect.get_corner(UP + RIGHT)
        ul = rect.get_corner(UP + LEFT)
        dr = rect.get_corner(DOWN + RIGHT)
        dl = rect.get_corner(DOWN + LEFT)

        print(ur)
        offset = 0.5
        line = Line(start=ur + DOWN * offset, end=ur + RIGHT * 2 + DOWN * offset)

        line_r2 = Line(start=dr + UP * offset, end=dr + RIGHT * 2 + UP * offset)

        self.play(ShowCreation(line), ShowCreation(line_r2))

        # Create remaining two lines
        line_l1 = Line(start=ul + DOWN * offset, end=ul + LEFT * 2 + DOWN * offset)
        line_l2 = Line(start=dl + UP * offset, end=dl + LEFT * 2 + UP * offset)

        self.play(ShowCreation(line_l1), ShowCreation(line_l2))
        self.wait(2)
