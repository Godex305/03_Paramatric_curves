from manim import *
import numpy as np
config.frame_width=9
config.frame_height=16
config.pixel_width=1080
config.pixel_height=1920
class Cardiode(Scene):
    def construct(self):
        Title = Tex(r"Polar Sketch of ")
        RighT_Left_Cardiode = Tex(r"Right and Left opening Cardioides")
        Title.to_edge(UP)
        RighT_Left_Cardiode.next_to(Title,DOWN*1.5)
        self.play(Write(Title),Write(RighT_Left_Cardiode))
        Function = MathTex(r"r = a(1\pm\cos\theta)").scale(1.2)
        Function.to_edge(UP)
        Function.shift(DOWN*2)
        self.play(Write(Function),run_time=2)
        parametric_coordinate_system = PolarPlane(azimuth_units="PI radians",size=8,radius_max=4).scale(0.8)
        parametric_coordinate_system.add_coordinates()
        self.play(Create(parametric_coordinate_system),run_time=3)
        # ValueTracker for the value of a 
        a = ValueTracker(-2)
        Cardiode = always_redraw(lambda: parametric_coordinate_system.plot_polar_graph(lambda theta: a.get_value()*(1-np.cos(theta)),color=YELLOW))
        value_label=MathTex("a= ")
        value_number = DecimalNumber(0,num_decimal_places=1,color=YELLOW)
        value_group = VGroup(value_label,value_number).arrange(RIGHT)
        value_group.to_edge(DOWN)
        value_group.shift(UP*2)
        value_group.scale(1.5)
        self.add(value_group)
        value_number.add_updater(lambda d: d.set_value(a.get_value()))
        first_cardiode = parametric_coordinate_system.plot_polar_graph(lambda theta:-2*(1-np.cos(theta)),color=YELLOW)
        self.play(Create(first_cardiode))
        self.remove(first_cardiode)
        self.add(value_group)
        self.add(Cardiode)
        for values in np.arange(-2,2.1,0.05):
            self.play(a.animate.set_value(values),rate_func = lambda t:t**2, run_time=0.1)

class CardiodesThumbnail(Scene):
    def construct(self):
        Title = Tex(r"Polar Sketch of ")
        RighT_Left_Cardiode = Tex(r"Right and Left opening Cardioides")
        Title.to_edge(UP)
        RighT_Left_Cardiode.next_to(Title,DOWN*1.5)
        self.add(Title,RighT_Left_Cardiode)
        Function = MathTex(r"r = a(1\pm\cos\theta)").scale(1.2)
        Function.to_edge(UP)
        Function.shift(DOWN*2)
        self.add(Function)
        parametric_coordinate_system = PolarPlane(azimuth_units="PI radians",size=8,radius_max=4).scale(0.8)
        parametric_coordinate_system.add_coordinates()
        self.add(parametric_coordinate_system)
        first_cardiode = parametric_coordinate_system.plot_polar_graph(lambda theta:-2*(1-np.cos(theta)),color=YELLOW)
        self.add(first_cardiode)
        second_cardiode = parametric_coordinate_system.plot_polar_graph(lambda theta: 2*(1-np.cos(theta)),color=YELLOW)
        self.add(second_cardiode)

class VerticalCardiode(Scene):
    def construct(self):
        Title = Tex(r"Polar Sketch of ")
        UP_DOWN_Cardiode = Tex(r"Upward and Downward opening Cardioides").scale(0.8)
        Title.to_edge(UP)
        UP_DOWN_Cardiode.next_to(Title,DOWN*1.5)
        self.play(Write(Title),Write(UP_DOWN_Cardiode))
        Function = MathTex(r"r = a(1\pm\sin\theta)").scale(1.2)
        Function.to_edge(UP)
        Function.shift(DOWN*2)
        self.play(Write(Function),run_time=2)
        parametric_coordinate_system = PolarPlane(azimuth_units="PI radians",size=8,radius_max=4).scale(0.8)
        parametric_coordinate_system.add_coordinates()
        self.play(Create(parametric_coordinate_system),run_time=3)
        # ValueTracker for the value of a 
        a = ValueTracker(-2)
        Cardiode = always_redraw(lambda: parametric_coordinate_system.plot_polar_graph(lambda theta: a.get_value()*(1-np.sin(theta)),color=YELLOW))
        value_label=MathTex("a= ")
        value_number = DecimalNumber(0,num_decimal_places=1,color=YELLOW)
        value_group = VGroup(value_label,value_number).arrange(RIGHT)
        value_group.to_edge(DOWN)
        value_group.shift(UP*2)
        value_group.scale(1.5)
        self.add(value_group)
        value_number.add_updater(lambda d: d.set_value(a.get_value()))
        first_cardiode = parametric_coordinate_system.plot_polar_graph(lambda theta:-2*(1-np.sin(theta)),color=YELLOW)
        self.play(Create(first_cardiode))
        self.remove(first_cardiode)
        self.add(value_group)
        self.add(Cardiode)
        for values in np.arange(-2,2.1,0.05):
            self.play(a.animate.set_value(values),rate_func = lambda t:t**2, run_time=0.1)

class UpDownCardiodesThumbnail(Scene):
    def construct(self):
        Title = Tex(r"Polar Sketch of ")
        UP_DOWN_Cardiode = Tex(r"Upward and Downward opening Cardioides").scale(0.8)
        Title.to_edge(UP)
        UP_DOWN_Cardiode.next_to(Title,DOWN*1.5)
        self.add(Title,UP_DOWN_Cardiode)
        Function = MathTex(r"r = a(1\pm\sin\theta)").scale(1.2)
        Function.to_edge(UP)
        Function.shift(DOWN*2)
        self.add(Function)
        parametric_coordinate_system = PolarPlane(azimuth_units="PI radians",size=8,radius_max=4).scale(0.8)
        parametric_coordinate_system.add_coordinates()
        self.add(parametric_coordinate_system)
        first_cardiode = parametric_coordinate_system.plot_polar_graph(lambda theta:-2*(1-np.sin(theta)),color=YELLOW)
        self.add(first_cardiode)
        second_cardiode = parametric_coordinate_system.plot_polar_graph(lambda theta: 2*(1-np.sin(theta)),color=YELLOW)
        self.add(second_cardiode)