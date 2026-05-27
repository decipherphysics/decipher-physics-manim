from manimlib import *
from gtts import gTTS
from contextlib import contextmanager
from pydub import AudioSegment
import numpy as np
# Name for scene/clip
##Description of content

def add_voiceover(scene, text, language="en", audio_filename="temp.mp3"):
    """
    Adds a voiceover to a Manim scene using gTTS.

    Args:
        scene: The Manim scene to which the voiceover should be added.
        text (str): The text to be spoken in the voiceover.
        language (str, optional): Language code for the voiceover. Defaults to "en".
        audio_path (str, optional): Path to save the generated audio file. Defaults to "temp.mp3".

    Returns:
        None
    """
    tts = gTTS(text=text, lang=language, slow=False)
    tts.save(audio_filename)
    scene.add_sound(audio_filename)

    return audio_filename

def sync_animation_with_audio(scene, audio_path, total_anim_time):
    """
    Synchronizes the duration of a Manim animation with an audio clip.

    If the audio clip is longer than the specified animation duration, the scene will wait for the extra time.

    Args:
        scene: The Manim scene where the animation is being played.
        audio_path (str): Path to the audio file.
        total_anim_time (float): Total duration of the animation in seconds.

    Returns:
        None
    """
    # Measure the duration of the audio file in seconds
    duration = len(AudioSegment.from_file(audio_path)) / 1000
    
    # Calculate the time difference between the audio and animation
    diff = duration - total_anim_time
    
    # Add a wait in the scene if the audio is longer than the animation
    if diff > 0:
        scene.wait(diff)

class IntroScene(InteractiveScene):
    def construct(self):
        # folder = "/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Electromagnetism/videos/images/"
        # phys_casc_logo = ImageMobject(os.path.join(folder, "ikeda_map"),height=2.5)
        # phys_casc_text = TexText("PHYSICS CASCADE",font_size=48).next_to(phys_casc_logo,DOWN*0.2).set_color(GREY_B)

        # self.play(FadeIn(phys_casc_logo),FadeIn(phys_casc_text))
        # self.play(phys_casc_logo.animate.shift(UP*2.7),FadeOut(phys_casc_text))

        best_view_text_1 = TexText("Recommended for best learning",font_size=72).shift(UP*3.4).set_color(GREY_B)
        best_view_text_2 = TexText("experience",font_size=72).next_to(best_view_text_1,DOWN).set_color(GREY_B)

        self.play(FadeIn(best_view_text_1),FadeIn(best_view_text_2))




        # Create Phone
        phone1 = Rectangle(width=1.3,height=1.95,stroke_color=GREY_C)
        phone2 = RoundedRectangle(width = 1.43,height = 2.47,stroke_color=GREY_C)
        phone3 = Line(start = (-0.13,0,0), end = (0.13,0,0),stroke_color=GREY_C).shift(1.105*UP)
        phone4 = Circle(radius=0.065,stroke_color=GREY_C).shift(1.105*DOWN)
        phone_1 = VGroup(phone1,phone2,phone3,phone4).scale(0.8)

        phone10 = Annulus(inner_radius = 1.5, outer_radius = 1.8, fill_opacity = 1, fill_color = GREY_C)
        phone11 = Line(start = (-1.2,1.2,0), end = (1.2,-1.2,0),stroke_width=30,stroke_color = GREY_C)
        phone_2 = VGroup(phone10,phone11).scale(0.8)
        arc1 = Arc(start_angle = -PI/8,angle = PI/4,stroke_color=GREY_C,stroke_width = 10)
        arc2 = Arc(start_angle = -PI/12,angle = PI/6,stroke_color=GREY_C,stroke_width = 10).shift(0.2*RIGHT)
        arc3 = Arc(start_angle = -9*PI/8,angle = PI/4,stroke_color=GREY_C,stroke_width = 10)
        arc4 = Arc(start_angle = -13*PI/12,angle = PI/6,stroke_color=GREY_C,stroke_width = 10).shift(0.2*LEFT)
        phone_3 = VGroup(arc1,arc2,arc3,arc4).scale(0.8)
        phone_text = TexText(r"Switch off",font_size=48,color=GREY_C).next_to(phone_2,DOWN).set_color(GREY_C)
        phone_text_2 = TexText(r"distractions",font_size=48,color=GREY_C).next_to(phone_text,DOWN).set_color(GREY_C)
        phone_1.shift(4.5*LEFT)
        phone_2.shift(4.5*LEFT)
        phone_3.shift(4.5*LEFT)
        phone_text.shift(4.5*LEFT)
        phone_text_2.shift(4.5*LEFT)
        self.play(ShowCreation(phone_1),FadeIn(phone_2),ShowCreation(phone_3),FadeIn(phone_text),FadeIn(phone_text_2))

        # FullScreen
        fs1 = Rectangle(width=1.2,height=1.2,stroke_color=GREY_C, stroke_width=8,fill_opacity=1.0)
        fs2 = Rectangle(width=2.88,height=1.62,stroke_color=GREY_C, stroke_width=12).shift(UP*0.5+RIGHT*1)
        fs3 = Arrow(start = (0,0,0),end = (1.5,0.375,0),stroke_color = GREY_C,stroke_width=12).shift(0.7*RIGHT+0.5*UP)
        fs = VGroup(fs1,fs2,fs3).shift(0.7*LEFT+0.4*DOWN)
        FullScreen_text = TexText(r"View in full screen",font_size=48,color=GREY_C).next_to(fs,DOWN).set_color(GREY_C).shift(0.7*DOWN)
        self.play(ShowCreation(fs),FadeIn(FullScreen_text))

        #Take Notes
        notes1 = Rectangle(width=2,height=2.6,stroke_color=GREY_C, stroke_width=12)
        notes2 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(UP*0.9)
        notes3 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(UP*0.6)
        notes4 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(UP*0.3)
        notes5 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10)
        notes6 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(DOWN*0.3)
        notes7 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(DOWN*0.6)
        notes8 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(DOWN*0.9)
        notes_1 = VGroup(notes1,notes2,notes3,notes4,notes5,notes6,notes7,notes8)
        notes9 = Rectangle(width=0.16,height=1,stroke_color=GREY_C, stroke_width=4)
        notes10 = Triangle(radius=0.1,start_angle = 3*PI/2,stroke_color=GREY_C, stroke_width=4,fill_opacity=1).shift(0.55*DOWN)
        notes_2 = VGroup(notes9,notes10)
        notes_2.shift(RIGHT*1.3).scale(1.5)
        notes_1.shift(RIGHT*5)
        notes_2.shift(RIGHT*5)
        notes_text_1 = TexText(r"Pause and",font_size=48,color=GREY_C).next_to(notes_1,DOWN).set_color(GREY_C)
        notes_text_2 = TexText(r"take notes",font_size=48,color=GREY_C).next_to(notes_text_1,DOWN).set_color(GREY_C)
        self.play(ShowCreation(notes_1),FadeIn(notes_2),FadeIn(notes_text_1),FadeIn(notes_text_2))
        self.wait(2)
        self.play(FadeOut(best_view_text_1),FadeOut(best_view_text_2),FadeOut(phone_1),FadeOut(phone_2),FadeOut(phone_3),FadeOut(phone_text),FadeOut(phone_text_2),FadeOut(fs),FadeOut(FullScreen_text),FadeOut(notes_1),FadeOut(notes_2),FadeOut(notes_text_1),FadeOut(notes_text_2))

        # Prior Learning
        # learning_1 = TexText("Recommended maths knowledge",font_size=72).shift(UP*3.4).set_color(GREY_B)
        # self.play(FadeIn(learning_1))
        # learning2 = TexText(R"\textbf{1. Basic Algebra:} \emph{equations}", font_size=60).shift(2.7*LEFT+1.5*UP).set_color(GREY_C)
        # learning3 = TexText(R"\textbf{2. Trigonometry:} \emph{sin, cos}", font_size=60).shift(2.96*LEFT).set_color(GREY_C)
        # learning4 = TexText(R"\textbf{3. Vectors:} \emph{magnitude, direction, addition}", font_size=60).shift(1.04*LEFT+1.5*DOWN).set_color(GREY_C)

        # self.play(FadeIn(learning2))
        # self.play(FadeIn(learning3))
        # self.play(FadeIn(learning4))
        # self.wait(2)
        # self.play(FadeOut(learning_1),FadeOut(learning2),FadeOut(learning3),FadeOut(learning4))

        ## Physics cascade text and logo appears. Can add sound effects here. Below this fades in: Remove other devices from viscinity (with crossed out iphone), make full screen (with rectangle?), pause and take notes as you go (with pen and paper).
        ## This part fades out except physics cascade text and logo. Then recommended preliminary maths: in this case just basic algebra, trigonometry, basic vectors


class WhatIsCharge(InteractiveScene):
    def construct(self):

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_1_electric_charge_and_conservation/sound/1_elec_lecture1.mp3')

        Ambershape = RoundedRectangle(height=8,width=5,fill_color=GOLD_C,stroke_color=BLACK,stroke_width=0,fill_opacity=1).shift(5*LEFT)

        Ambertext1 = TexText(r"Fossilised Tree",font_size=44).set_color(BLACK).shift(5*LEFT)
        Ambertext2 = TexText(r"Resin",font_size=44).set_color(BLACK).next_to(Ambertext1,DOWN)
        Amber = VGroup(Ambershape,Ambertext1,Ambertext2)

        Furshape = Rectangle(height=4,width=4,fill_color=LIGHT_BROWN,stroke_color=BLACK,stroke_width=0,fill_opacity=0.25).shift(0.5*LEFT)
        Furtext = TexText(r"Fur",font_size=44).shift(0.5*LEFT)
        Fur = VGroup(Furshape,Furtext)

        Scale1 = Rectangle(stroke_color=GREY_A,width=0.02,height=0.5,fill_opacity=1,fill_color=GREY_A)
        Scale2 = Rectangle(stroke_color=GREY_A,width=1,height=0.01,fill_opacity=1,fill_color=GREY_A).shift(LEFT*0.5)
        Scale3 = Rectangle(stroke_color=GREY_A,width=0.02,height=0.5,fill_opacity=1,fill_color=GREY_A).shift(LEFT*1)
        Scale = VGroup(Scale1,Scale2,Scale3).shift(DOWN*3.5)
        ScaleText1 = TexText(r"1 cm",font_size=32).next_to(Scale,UP).shift(0.4*DOWN)
        greecetext2 = TexText(r"Ancient Greece",font_size=52).shift(5*RIGHT+3*UP)
        greecetext1 = TexText(r"600 BC",font_size=42).next_to(greecetext2,UP)
        self.wait(4)
        self.play(FadeIn(greecetext1))
        self.play(FadeIn(greecetext2))

        self.play(FadeIn(Amber))
        self.play(FadeIn(Fur))
        self.play(FadeIn(Scale),FadeIn(ScaleText1))

        self.play(Fur.animate.shift(1.5*UP),run_time=0.5)
        self.play(Fur.animate.shift(3*DOWN),run_time=0.5)
        self.play(Fur.animate.shift(3*UP),run_time=0.5)
        self.play(Fur.animate.shift(3*DOWN),run_time=0.5)
        self.play(Fur.animate.shift(3*UP),run_time=0.5)
        self.play(Fur.animate.shift(1.5*DOWN),run_time=0.5)

        self.play(FadeOut(Fur))

        Object1block = Rectangle(height=0.3,width=0.5,fill_color=GREY_C,stroke_width=0,fill_opacity=0.75)
        Object1text = TexText(r"Paper",font_size=32).next_to(Object1block,RIGHT)
        Object1 = VGroup(Object1block,Object1text).shift(DOWN*5+RIGHT)

        Object2block = Circle(radius=0.3,fill_color=GREY_B,stroke_width=0,fill_opacity=0.75)
        Object2text = TexText(r"Dust",font_size=32).next_to(Object2block,RIGHT)
        Object2 = VGroup(Object2block,Object2text).shift(5*UP+RIGHT)

        Object3block = Rectangle(height=0.7,width=0.1,fill_color=LIGHT_BROWN,stroke_width=0,fill_opacity=0.75)
        Object3text = TexText(r"Hair",font_size=32).next_to(Object3block,RIGHT)
        Object3 = VGroup(Object3block,Object3text).shift(RIGHT*7.5)

        self.add(Object1,Object2,Object3)
        self.play(Object1.animate.shift(3*UP+3.25*LEFT),Object2.animate.shift(3*DOWN+3.2*LEFT),Object3.animate.shift(9.95*LEFT),rate_func=linear,run_time=3)
        self.wait(5)

        Atomtemplate = GlowDot(radius=0.15,color=ORANGE)

        n_rows = 40
        n_cols = 25
        spacing = 0.2
        start_x = - (n_cols - 1) * spacing
        start_y = 2
        dots = Group()

        for i in range(n_rows):
            for j in range(n_cols):
                dot = Atomtemplate.copy()
                dot.move_to([start_x + j * spacing, start_y - i * spacing, 0])
                dots.add(dot)

        dots.shift(2.5*LEFT+1.9*UP)

        ScaleText2 = TexText(r"1 nm ",font_size=32).next_to(Scale,UP).shift(0.4*DOWN)
        ScaleText3 = TexText(r"(= 1$\times 10^{-9}$ m)",font_size=32).next_to(Scale,RIGHT)

        self.play(FadeOut(Amber),FadeOut(Object1),FadeOut(Object2),FadeOut(Object3),FadeOut(ScaleText1),FadeOut(greecetext1),FadeOut(greecetext2),run_time=1)
        self.play(FadeIn(dots),FadeIn(ScaleText2),FadeIn(ScaleText3),run_time=1)

        self.wait(3)

        self.play(FadeOut(dots),FadeIn(Atomtemplate))
        atomtext = TexText(r"Atom",font_size=32).next_to(Atomtemplate,DOWN)
        self.play(FadeIn(atomtext))
        self.wait(16)
        # ScaleText4 = TexText(r"1 Å ",font_size=32).next_to(Scale,UP).shift(0.4*DOWN)
        # ScaleText5 = TexText(r"(= 1$\times 10^{-10}$ m)",font_size=32).next_to(Scale,RIGHT)

        self.play(FadeOut(Atomtemplate),FadeOut(ScaleText2),FadeOut(ScaleText3),FadeOut(Scale),FadeOut(atomtext))
        # self.play(FadeIn(ScaleText4),FadeIn(ScaleText5))
        self.wait(1)

class Atoms(InteractiveScene):
    def construct(self):
        # Nucleus components
        proton = Dot(radius=0.1, fill_color=RED_D)
        neutron = Dot(radius=0.1, fill_color=GREEN_D)

        # Pack nucleus (2x2 grid layout)
        nucleus_particles = VGroup()
        spacing = 0.2
        for i in range(2):
            for j in range(2):
                nucleus_particles.add(
                    proton.copy().shift([i * spacing, j * spacing, 0])
                )
                nucleus_particles.add(
                    neutron.copy().shift([i * spacing + spacing/2, j * spacing + spacing/2, 0])
                )
        nucleus_particles.move_to(ORIGIN)

        # Electron properties
        num_electrons = 4
        electron_radius = 0.05
        orbit_colors = [BLUE_E, TEAL, BLUE, BLUE_B]
        base_orbit_radius = 1.2
        orbit_spacing = 0.4
        electrons = []
        orbits = []

        for i in range(num_electrons):
            orbit_r = base_orbit_radius + i * orbit_spacing
            orbit = Circle(radius=orbit_r, color=orbit_colors[i % len(orbit_colors)], stroke_opacity=0.3)
            angle_tracker = ValueTracker(0)
            electron = Dot(radius=electron_radius, fill_color=BLUE_D)

            # Give each electron a unique speed
            speed = 0.2 + i * 0.05  # You can adjust these values as desired

            def updater_factory(tracker, radius, speed):
                def update_electron(mob, dt):
                    tracker.increment_value(dt * 2 * PI * speed)
                    angle = tracker.get_value()
                    new_x = radius * np.cos(angle)
                    new_y = radius * np.sin(angle)
                    mob.move_to([new_x, new_y, 0])
                return update_electron

            electron.add_updater(updater_factory(angle_tracker, orbit_r, speed))
            electrons.append(electron)
            orbits.append(orbit)

        # Optional sound cue
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_1_electric_charge_and_conservation/sound/2_elec_lecture1.mp3')
        atom_text = TexText(r"Atom",font_size=52).shift(3.5*UP)

        # Animate all
        self.play(FadeIn(atom_text))
        self.play(FadeIn(nucleus_particles), *[FadeIn(orbit) for orbit in orbits], *[FadeIn(e) for e in electrons])
        self.wait(12)



        # self.play(FadeIn(proton), FadeIn(neutron), FadeIn(electron),rate_func=linear)
        # self.wait(3)
        watertext = TexText(r"1 L Water = $10^{ 26}$ atoms = 100 trillion trillion atoms",font_size=44).shift(3*DOWN)
        self.play(FadeIn(watertext))
        self.wait(5)
        self.play(FadeOut(watertext))
        self.wait(21)


        # num_points = 1000
        # max_radius = 3

        # def sample_point():
        #     # Sample using polar coordinates with Gaussian radial distribution
        #     r = np.random.normal(loc=0, scale=1.0)
        #     theta = np.random.uniform(0, 2 * np.pi)
        #     r = abs(r) * max_radius / 3  # scale to fit screen nicely
        #     x = r * np.cos(theta)
        #     y = r * np.sin(theta)
        #     return np.array([x, y, 0])

        # points = [sample_point() for _ in range(num_points)]
        
        # #dots = VGroup(*[
        # dots = GlowDots(points=points, radius=0.05) #fill_color=BLUE_C, stroke_width=0)
        #     #for pt in points
        # #])

        center = ORIGIN
        inner_radius = 0.1
        outer_radius = 2
        num_layers = 25
        max_opacity = 0.1

        rings = VGroup()

        for i in range(num_layers):
            t = i / num_layers
            r = inner_radius + t * (outer_radius - inner_radius)
            # Opacity fades from center outward
            opacity = max_opacity * (1 - t**2.5)  # Adjust exponent for fade sharpness

            ring = Circle(radius=r, color=BLUE_E, stroke_width=0)
            ring.set_fill(BLUE_E, opacity=opacity)
            rings.add(ring)

        protonv = Dot(radius=0.1, fill_color=RED_D).shift(LEFT*3)
        neutronv = Dot(radius=0.1, fill_color=GREEN_D)
        electronv = Dot(radius=0.05, fill_color=BLUE_D).shift(RIGHT*3)


        self.play(*[FadeOut(o) for o in orbits],*[FadeOut(e) for e in electrons])


        self.play(FadeIn(rings))
        self.wait(4)
        self.play(FadeOut(rings))
        self.play(*[FadeIn(o) for o in orbits],*[FadeIn(e) for e in electrons])
        self.wait(4)


        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_1_electric_charge_and_conservation/sound/3_elec_lecture1.mp3')

        self.play(*[FadeOut(o) for o in orbits],*[FadeOut(e) for e in electrons],FadeOut(nucleus_particles),FadeOut(atom_text))
        self.play(FadeIn(protonv),FadeIn(neutronv),FadeIn(electronv))
        # electron.remove_updater(update_electron)
        proton_text = TexText(r"Proton",font_size=32).shift(3*LEFT+0.5*UP)
        neutron_text = TexText(r"Neutron",font_size=32).shift(0.5*UP)        
        electron_text = TexText(r"Electron",font_size=32).shift(3*RIGHT+0.5*UP)
        self.play(FadeIn(proton_text),FadeIn(neutron_text),FadeIn(electron_text))
        # self.play(FadeOut(orbit_path),proton.animate.shift(3*LEFT),neutron.animate.shift(0.15*LEFT),electron.animate.shift(1.5*RIGHT),FadeIn(proton_text),FadeIn(neutron_text),FadeIn(electron_text),run_time=2)
        self.play(protonv.animate.scale(3),neutronv.animate.scale(3),electronv.animate.scale(3))
        chargetext = TexText(R"Charged?",font_size=32).shift(4.5*LEFT+0.75*DOWN)
        checkmark = TexText(R"$\checkmark$",font_size=32).shift(0.75*DOWN+3*LEFT)
        checkmark2 = TexText(R"$\checkmark$",font_size=32).shift(0.75*DOWN+3*RIGHT)
        self.wait(2)
        self.play(FadeIn(chargetext))
        self.play(FadeIn(checkmark),FadeIn(checkmark2))
        self.wait(19)
        chargeconservedtext = TexText(r"$\Rightarrow$ Charge is conserved",font_size=52).shift(2*DOWN)
        self.play(FadeIn(chargeconservedtext))
        self.wait(12)

        charge2text = TexText(R"Charge:",font_size=32).shift(4.5*LEFT+0.75*DOWN)
        proton2text = TexText(R"$+e$",font_size=32).shift(0.75*DOWN+3*LEFT)
        electron2text = TexText(R"$-e$",font_size=32).shift(0.75*DOWN+3*RIGHT)
        self.play(ReplacementTransform(chargetext,charge2text),ReplacementTransform(checkmark,proton2text),ReplacementTransform(checkmark2,electron2text))
        self.wait(34)
        neutron2text = TexText(R"$0$",font_size=32).shift(0.75*DOWN)
        self.play(FadeIn(neutron2text))
        self.wait(1)
        self.play(FadeOut(neutron2text),FadeOut(neutronv),FadeOut(neutron_text),protonv.animate.shift(RIGHT*1.5),proton2text.animate.shift(RIGHT*1.5),proton_text.animate.shift(RIGHT*1.5),electronv.animate.shift(LEFT*1.5),electron2text.animate.shift(LEFT*1.5),electron_text.animate.shift(LEFT*1.5))
        self.play(FadeOut(charge2text),FadeOut(chargeconservedtext))
        proton3text = TexText(R"+",font_size=32).shift(0.75*DOWN+1.5*LEFT)
        electron3text = TexText(R"-",font_size=32).shift(0.75*DOWN+1.5*RIGHT)
        self.play(ReplacementTransform(proton2text,proton3text),ReplacementTransform(electron2text,electron3text))
        self.play(proton3text.animate.shift(0.75*UP),electron3text.animate.shift(0.75*UP))
        self.wait(1)
        self.play(FadeOut(proton_text),FadeOut(proton3text),FadeOut(protonv),FadeOut(electronv),FadeOut(electron3text),FadeOut(electron_text))



class BasicRuleOfCharge(InteractiveScene):
    def construct(self):
        # text1 = "There’s one simple rule for electric charge: Like charges repel. Opposite charges attract."
        # text2 = "If you put two positive charges near each other — they push away."
        # text3 = "If one’s positive and the other’s negative — they pull together."

        # charge1 = Dot(radius=0.4,fill_color=RED_D)
        # charge1_label = TexText(r"\textbf{+}",font_size=48)
        # chargepos1 = VGroup(charge1,charge1_label).shift(1*LEFT)

        # chargepos2 = VGroup(charge1,charge1_label).shift(1*RIGHT)

        # charge2 = Dot(radius=0.4,fill_color=BLUE_D)
        # charge2_label = TexText(r"\textbf{-}",font_size=48)
        # chargeneg1 = VGroup(charge2,charge2_label).shift(1*RIGHT)


        # audio_path1 = add_voiceover(self,text1)
        # sync_animation_with_audio(self,audio_path=audio_path1,total_anim_time=0)
        # self.wait(1)
        # audio_path2 = add_voiceover(self,text2)
        # self.play(FadeIn(chargepos1),FadeIn(chargepos2))
        # self.wait(1)
        # self.play(chargepos1.animate.shift(LEFT*2.5),chargepos2.animate.shift(RIGHT*2.5))
        # sync_animation_with_audio(self,audio_path=audio_path2,total_anim_time=3)
        # self.wait(1)
        # audio_path3 = add_voiceover(self,text3)
        # self.wait(1)
        # self.play(ReplacementTransform(chargepos2,chargeneg1))
        # self.wait(1)
        # self.play(chargepos1.animate.shift(RIGHT*3.1),chargeneg1.animate.shift(LEFT*3.1))
        # sync_animation_with_audio(self,audio_path=audio_path3,total_anim_time=4)
        # self.wait(1)
        # self.play(FadeOut(chargepos1),FadeOut(chargeneg1))

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_1_electric_charge_and_conservation/sound/4_elec_lecture1.mp3')

        charge1 = Dot(radius=0.4,fill_color=RED_D)
        charge1_label = TexText(r"\textbf{+}",font_size=48)
        chargepos1 = VGroup(charge1,charge1_label).shift(1*LEFT)

        chargepos2 = chargepos1.copy().shift(2*RIGHT)

        charge2 = Dot(radius=0.4,fill_color=BLUE_D)
        charge2_label = TexText(r"\textbf{-}",font_size=48)
        chargeneg1 = VGroup(charge2,charge2_label).shift(1*LEFT)

        chargeneg2 = chargeneg1.copy().shift(2*RIGHT)

        Arrow1 = Arrow(
            start=[-1.45, 0, 0],
            end=[-2, 0, 0],
            stroke_color=GREY,
            stroke_width=8,buff=0,fill_color=GREY
        )

        Arrow2 = Arrow(
            start=[1.45, 0, 0],
            end=[2, 0, 0],
            stroke_color=GREY,
            stroke_width=8,buff=0,fill_color=GREY
        )
        likechargestext = TexText(r"Like charges repel,",font_size=48).shift(1.5*DOWN)
        oppositechargestext = TexText(r"Opposite charges attract.",font_size=48).next_to(likechargestext,DOWN)
        self.wait(3)
        self.play(FadeIn(likechargestext))
        self.wait(1)
        self.play(FadeIn(oppositechargestext))

        self.play(FadeIn(chargepos1),FadeIn(chargepos2))
        self.play(FadeIn(Arrow1),FadeIn(Arrow2))
        self.play(chargepos1.animate.shift(2*LEFT),chargepos2.animate.shift(2*RIGHT),FadeOut(Arrow1),FadeOut(Arrow2))
        self.play(FadeOut(chargepos1),FadeOut(chargepos2),FadeIn(chargeneg1),FadeIn(chargeneg2),FadeIn(Arrow1),FadeIn(Arrow2))

        self.play(chargeneg1.animate.shift(2*LEFT),chargeneg2.animate.shift(2*RIGHT),FadeOut(Arrow1),FadeOut(Arrow2))
        self.play(FadeOut(chargeneg1),FadeOut(chargeneg2))

        chargepos3 = chargepos1.copy()
        chargeneg3 = chargeneg1.copy().shift(6*RIGHT)

        Arrow3 = Arrow(
            start=[-2.55, 0, 0],
            end=[-2.1, 0, 0],
            stroke_color=GREY,
            stroke_width=8,buff=0,fill_color=GREY
        )

        Arrow4 = Arrow(
            start=[2.55, 0, 0],
            end=[2.1, 0, 0],
            stroke_color=GREY,
            stroke_width=8,buff=0,fill_color=GREY
        )
        self.play(FadeIn(chargepos3),FadeIn(chargeneg3),FadeIn(Arrow3),FadeIn(Arrow4))
        self.play(chargepos3.animate.shift(2.6*RIGHT),chargeneg3.animate.shift(2.6*LEFT),FadeOut(Arrow3),FadeOut(Arrow4))
        self.wait(29)
        self.play(FadeOut(likechargestext),FadeOut(oppositechargestext))

        # textarrow1 = TexText(r"$\Rightarrow$",font_size=48).rotate(3*PI/2).shift(0.75*DOWN)
        # textarrow2 = TexText(r"$\Rightarrow$",font_size=48).rotate(3*PI/2).shift(2.25*DOWN)

        electronictext = TexText(r"$\Rightarrow$ \it{Electronic} Devices",font_size=48).shift(1.5*DOWN)
        industrialtext = TexText(r"\underline{Industrial Revolution}",font_size=48).shift(1.5*UP)
        industrev1 = TexText(r"Light Bulb",font_size=40).shift(-0.03*UP+5*RIGHT)
        industrev2 = TexText(r"Electric Generator",font_size=40).shift(1.5*RIGHT)
        industrev3 = TexText(r"Telephone",font_size=40).shift(-0.03*UP+2*LEFT)
        industrev4 = TexText(r"Electric Motor",font_size=40).shift(5*LEFT)
        # industrevline1 = DashedLine(industrialtext,industrev1)
        # self.add(industrialtext,industrev1,industrev2,industrev3,industrev4)

        self.play(chargepos3.animate.shift(2.75*UP),chargeneg3.animate.shift(2.75*UP),FadeIn(industrialtext))
        self.wait(4)
        self.play(FadeIn(industrev1),FadeIn(industrev2),FadeIn(industrev3),FadeIn(industrev4))
        self.wait(3)
        self.play(FadeIn(electronictext))
        self.wait(6)
        self.play(FadeOut(industrev1),FadeOut(industrev2),FadeOut(industrev3),FadeOut(industrev4),FadeOut(chargepos3),FadeOut(chargeneg3),FadeOut(electronictext),FadeOut(industrialtext))
        self.wait(1)



class ConductorsInsulators(InteractiveScene):
    def construct(self):
        # # text1 = "In some materials, charges are stuck in place. We call those insulators — like rubber or plastic."
        # # text2 = "In others, charges are free to move around. These are called conductors — like metal. This difference explains why metal wires carry electricity — and rubber handles don’t."

        # # sphere = Annulus(inner_radius = 2.6, outer_radius = 2.8, fill_opacity = 1, fill_color = GREY_C)
        # square = Rectangle(width=6,height=6,fill_opacity=0.5,stroke_color=GREY_C)
        # #Do insulator first then show charges moving.
        # def drift(mob):
        #     drift_strength = 1  # smaller = slower drift
        #     dx = drift_strength * (np.random.rand() - 0.5)
        #     dy = drift_strength * (np.random.rand() - 0.5)
        #     dz = 0
        #     # dz = drift_strength * (np.random.rand() - 0.5)
        #     new_pos = mob.get_center() + np.array([dx, dy, dz])

        #     if -2.8 < new_pos[0] < 2.8 and -2.8 < new_pos[1] < 2.8:
        #         self.play(mob.animate.shift(dx*RIGHT+ dy*UP),run_time = 0.05)

        # # charges = VGroup(*[VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(RIGHT * (i - 2))
        # #     for i in range(5)
        # # ])
        # # self.play(FadeIn(charges))
        # # charge1 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(1*RIGHT)
        # # charge2 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(0.5*RIGHT)
        # # charge3 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24))
        # # charge4 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(0.5*LEFT)
        # # charge5 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(1*LEFT)
        # # charge6 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(0.5*LEFT+0.5*UP)
        # # charge7 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(0.5*UP)
        # # charge8 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(0.5*RIGHT+0.5*UP)
        # # charge9 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(1*UP)
        # # charge10 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(0.5*LEFT+0.5*DOWN)
        # # charge11 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(0.5*DOWN)
        # # charge12 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(0.5*RIGHT+0.5*DOWN)
        # # charge13 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(1*DOWN)


        # insulatortext = TexText(r"Insulator",font_size=36).shift(3.5*UP)
        # conductortext = TexText(r"Conductor",font_size=36).shift(3.5*UP)
        # charge1 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*RIGHT)
        # charge2 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*RIGHT+2*UP)
        # charge3 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*RIGHT+2*DOWN)
        # charge4 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24))
        # charge5 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*UP)
        # charge6 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*DOWN)
        # charge7 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*LEFT)
        # charge8 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*LEFT+2*UP)
        # charge9 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*LEFT+2*DOWN)


        # audio_path1 = add_voiceover(self,text1)

        # self.play(FadeIn(square))

        # self.play(FadeIn(charge1),FadeIn(charge2),FadeIn(charge3),FadeIn(charge4),FadeIn(charge5),FadeIn(charge6),FadeIn(charge7),FadeIn(charge8),FadeIn(charge9))#,FadeIn(charge10),FadeIn(charge11),FadeIn(charge12),FadeIn(charge13))
        # self.play(FadeIn(insulatortext))
        # sync_animation_with_audio(self,audio_path=audio_path1,total_anim_time=0)

        # self.wait(1)

        # audio_path2 = add_voiceover(self,text2)

        # self.play(ReplacementTransform(insulatortext,conductortext))

        # N_steps = 100
        # for i in range(N_steps):
        #     drift(charge1),drift(charge2),drift(charge3),drift(charge4),drift(charge5),drift(charge6),drift(charge7),drift(charge8),drift(charge9)#,drift(charge10),drift(charge11),drift(charge12),drift(charge13)
        
        # sync_animation_with_audio(self,audio_path=audio_path1,total_anim_time=4)#make sure brownian motion happens to all charges simultaneously..?

        # self.wait(2)
        # self.play(FadeOut(conductortext),FadeOut(square),FadeOut(charge1),FadeOut(charge2),FadeOut(charge3),FadeOut(charge4),FadeOut(charge5),FadeOut(charge6),FadeOut(charge7),FadeOut(charge8),FadeOut(charge9))
        # self.wait(2)





        # N_steps = 100
        # for i in range(N_steps):
        #     drift(charge1),drift(charge2),drift(charge3),drift(charge4),drift(charge5),drift(charge6),drift(charge7),drift(charge8),drift(charge9)#,drift(charge10),drift(charge11),drift(charge12),drift(charge13)
        
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_1_electric_charge_and_conservation/sound/5_elec_lecture1.mp3')

        protonbase = Dot(radius=0.2, fill_color=RED_D)
        electronbase = Dot(radius=0.1, fill_color=BLUE_D)

        proton_label = TexText(r"\textbf{+}",font_size=48)
        proton = VGroup(protonbase,proton_label)

        electronlabel = TexText(r"\textbf{-}",font_size=48)
        electron = VGroup(electronbase,electronlabel)
        square = Rectangle(width=9,height=5,fill_opacity=0.25,stroke_color=GREY_C).shift(DOWN*0.5)

        self.electrons = []
        self.electron_start_positions = []
        protons = VGroup()

        rows = 5
        cols = 9
        spacing = 1
        offset = UP * 0.3 + RIGHT * 0.3  # Position of electron relative to proton

        for i in range(rows):
            for j in range(cols):
                base_pos = RIGHT * j * spacing + DOWN * i * spacing
                proton_dot = proton.copy().move_to(base_pos)
                electron_dot = electron.copy().move_to(base_pos + offset)

                protons.add(proton_dot)
                self.electrons.append(electron_dot)
                self.electron_start_positions.append(np.array(base_pos + offset + [-4,+1.4,0]))

        # self.add(protons, *self.electrons)
        # Group everything together
        all_charges = VGroup(protons, *self.electrons)

        # Center the group on the screen
        all_charges.move_to(ORIGIN).shift(0.5*DOWN)



        # Add to scene
        self.play(FadeIn(square))
        self.play(FadeIn(all_charges))
        insulatortext = TexText(r"Insulator",font_size=48).shift(3.5*UP)
        conductortext = TexText(r"Conductor",font_size=48).shift(3.5*UP)
        self.play(FadeIn(insulatortext))
        self.wait(6)
        self.play(ReplacementTransform(insulatortext,conductortext))


        for _ in range(90):
            self.drift_all()

        # print(self.electron_start_positions)


        coppertext = TexText(r"Copper",font_size=36).shift(2.6*UP+2*LEFT)
        alutext = TexText(r"Aluminium",font_size=36).shift(2.6*UP+2*RIGHT)
        self.play(FadeIn(coppertext),FadeIn(alutext))
        self.wait(0.5)

        animations = []
        for e, original_pos in zip(self.electrons, self.electron_start_positions):
            animations.append(e.animate.move_to(original_pos))
        self.play(AnimationGroup(*animations, lag_ratio=0), run_time=0.5)

        insulatortext2 = TexText(r"Insulator",font_size=48).shift(3.5*UP)

        self.play(ReplacementTransform(conductortext,insulatortext2))
        rubbertext = TexText(r"Rubber",font_size=36).shift(2.6*UP+2*RIGHT)
        woodtext = TexText(r"Wood",font_size=36).shift(2.6*UP+2*LEFT)
        self.play(ReplacementTransform(coppertext,woodtext),ReplacementTransform(alutext,rubbertext))

        self.wait(2)
        conductortext2 = TexText(r"Conductor",font_size=48).shift(3.5*UP)
        self.play(FadeOut(woodtext),FadeOut(rubbertext))
        self.play(ReplacementTransform(insulatortext2,conductortext2))

        for _ in range(120):
            self.drift_all()

        self.play(FadeOut(square),FadeOut(all_charges),FadeOut(conductortext2))

    def drift(self, mob):
        drift_strength = 1  # Smaller = slower drift
        dx = drift_strength * (random.random() - 0.5)
        dy = drift_strength * (random.random() - 0.5)
        new_pos = mob.get_center() + np.array([dx, dy, 0])

        # Boundaries
        if -4.5 < new_pos[0] < 4.5 and -3 < new_pos[1] < 2:
            self.play(mob.animate.shift(dx * RIGHT + dy * UP), run_time=0.05)

    def drift_all(self):
        drift_strength = 1  # Smaller = slower drift
        animations = []

        for e in self.electrons:
            dx = drift_strength * (random.random() - 0.5)
            dy = drift_strength * (random.random() - 0.5)
            new_pos = e.get_center() + np.array([dx, dy, 0])

            # Boundaries
            if -4.5 < new_pos[0] < 4.5 and -3 < new_pos[1] < 2:
                animations.append(e.animate.shift(dx * RIGHT + dy * UP))

        # Play all drift animations simultaneously
        if animations:
            self.play(AnimationGroup(*animations, lag_ratio=0), run_time=0.1)







class ReturnToAmber(InteractiveScene):
    def construct(self):
        Ambershape = RoundedRectangle(height=8,width=5,fill_color=GOLD_C,stroke_color=BLACK,stroke_width=0,fill_opacity=1).shift(5*LEFT)

        Ambertext1 = TexText(r"Fossilised Tree",font_size=44).shift(5*LEFT).set_color(BLACK)
        Ambertext2 = TexText(r"Resin",font_size=44).next_to(Ambertext1,DOWN).set_color(BLACK)
        Amber = VGroup(Ambershape,Ambertext1,Ambertext2)

        Furshape = Rectangle(height=4,width=4,fill_color=LIGHT_BROWN,stroke_color=BLACK,stroke_width=0,fill_opacity=0.25).shift(0.5*LEFT)
        Furtext = TexText(r"Fur",font_size=44).shift(0.5*LEFT)
        Fur = VGroup(Furshape,Furtext)

        Scale1 = Rectangle(stroke_color=GREY_A,width=0.02,height=0.5,fill_opacity=1,fill_color=GREY_A)
        Scale2 = Rectangle(stroke_color=GREY_A,width=1,height=0.01,fill_opacity=1,fill_color=GREY_A).shift(LEFT*0.5)
        Scale3 = Rectangle(stroke_color=GREY_A,width=0.02,height=0.5,fill_opacity=1,fill_color=GREY_A).shift(LEFT*1)
        Scale = VGroup(Scale1,Scale2,Scale3).shift(DOWN*3.5)
        ScaleText1 = TexText(r"1 cm",font_size=32).next_to(Scale,UP).shift(0.4*DOWN)


        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_1_electric_charge_and_conservation/sound/6_elec_lecture1.mp3')


        self.play(FadeIn(Amber))
        self.play(FadeIn(Fur))
        # self.play(FadeIn(Scale),FadeIn(ScaleText1))

        self.wait(8)

        protonbase = Dot(radius=0.2, fill_color=RED_D)
        electronbase = Dot(radius=0.1, fill_color=BLUE_D)

        proton_label = TexText(r"\textbf{+}",font_size=48)
        proton = VGroup(protonbase,proton_label)

        electronlabel = TexText(r"\textbf{-}",font_size=48)
        electron = VGroup(electronbase,electronlabel)

        amber_origin = 7.65 * LEFT + 3.5 * UP
        fur_origin = 0.35 * RIGHT + 3.5 * UP
        offset = UP * 0.3 + RIGHT * 0.3

        def create_charge_grid(origin, rows, cols, offset):
            electrons = [[None for _ in range(cols)] for _ in range(rows)]
            protons = VGroup()
            
            spacing = 0.8

            for i in range(rows):
                for j in range(cols):
                    base_pos = origin + RIGHT * j * spacing + DOWN * i * spacing
                    proton_dot = proton.copy().move_to(base_pos)
                    electron_dot = electron.copy().move_to(base_pos + offset)
                    protons.add(proton_dot)
                    electrons[i][j] = electron_dot
            
            return protons, electrons

        protonsAmber, electronsAmber = create_charge_grid(amber_origin, rows=11, cols=10,offset=UP * 0.15 + RIGHT * 0.15)
        protonsFur, electronsFur = create_charge_grid(fur_origin, rows=11, cols=10,offset=UP * 0.3 + RIGHT * 0.3)

        flat_electronsAmber = [e for row in electronsAmber for e in row]
        flat_electronsFur = [e for row in electronsFur for e in row]

        columnsFur = list(zip(*electronsFur))

        Amberoverlay = Rectangle(height=8,width=7.5,fill_color=GOLD_C,stroke_color=BLACK,stroke_width=0,fill_opacity=0.25).shift(3.75*LEFT)
        Furoverlay = Rectangle(height=8,width=7.5,fill_color=DARK_BROWN,stroke_color=BLACK,stroke_width=0,fill_opacity=0.25).shift(3.75*RIGHT)
        Ambertext3 = TexText(r"Fossilised Tree",font_size=44).shift(2*LEFT)
        Ambertext4 = TexText(r"Resin",font_size=44).next_to(Ambertext3,DOWN)
        Furtext2 = TexText(r"Fur",font_size=44).shift(2*RIGHT)



        self.play(FadeOut(Amber), FadeOut(Fur))
        self.play(FadeIn(protonsAmber), *[FadeIn(e) for e in flat_electronsAmber])
        self.play(FadeIn(protonsFur), *[FadeIn(e) for e in flat_electronsFur])
        self.play(FadeIn(Amberoverlay),FadeIn(Furoverlay),FadeIn(Ambertext3),FadeIn(Ambertext4),FadeIn(Furtext2))
        self.wait(4)
        self.play(FadeOut(Ambertext3),FadeOut(Ambertext4),FadeOut(Furtext2))


        osc = ValueTracker(0)

        num_cols = len(columnsFur)
        frozen_flags = [False] * num_cols

        for col_idx, column in enumerate(columnsFur):
            for electron in column:
                def updater(e, col_idx=col_idx):
                    if not frozen_flags[col_idx]:
                        e.move_to(e.get_center() + 0.2 * np.sin(osc.get_value()) * UP + 0.015 * LEFT)
                electron.add_updater(updater)

        protonsFur.add_updater(lambda m: m.shift(0.2 * np.sin(osc.get_value()) * UP))

        for i in range(9):
            self.play(osc.animate.set_value(2*TAU * (i + 1)), run_time=0.4, rate_func=linear)

        frozen_flags[0] = True        

        for i in range(3):
            self.play(osc.animate.increment_value(2*TAU), run_time=0.4, rate_func=linear)

        frozen_flags[1] = True

        for i in range(1):
            self.play(osc.animate.increment_value(2*TAU), run_time=0.4, rate_func=linear)

        frozen_flags = [True] * num_cols

        # self.wait(1)

        cols_to_keep = [0,1,2]

        electrons_to_fade = [
            row[j] for row in electronsFur for j in range(len(row)) if j not in cols_to_keep
        ]

        self.play(FadeOut(protonsFur), *[FadeOut(e) for e in electrons_to_fade],FadeOut(Furoverlay))

        self.wait(1)
        electrons_to_fade2 = [
            row[j] for row in electronsFur for j in range(len(row)) if j in cols_to_keep
        ]

        columns_to_remove = [0, 1, 2]  # or whatever column indices you want

        self.play(
            FadeOut(protonsAmber), FadeOut(Amberoverlay),
            *[FadeOut(e) for row in electronsAmber for e in row],
            *[FadeOut(row[j]) for row in electronsFur for j in columns_to_remove],
        )

        # self.play(FadeIn(Amber))

        amber2 = Rectangle(fill_color=GOLD_C,width=3,height=8,fill_opacity=1,stroke_width=0).shift(5.99*LEFT)
        def create_horizontal_gradient(width, height, left_color, right_color, resolution=100):
            bars = VGroup()
            for i in range(resolution):
                alpha = i / (resolution - 1)
                color = interpolate_color(right_color, left_color, alpha)  # Note: right → left
                bar = Rectangle(
                    width=width / resolution,
                    height=height,
                    fill_color=color,
                    fill_opacity=1,
                    stroke_width=0
                )
                bar.move_to(LEFT * (width / 2) + RIGHT * (width * (i + 0.5) / resolution))
                bars.add(bar)
            return bars
        # Create a gradient overlay (same size and position as amber)
        gradient_overlay = create_horizontal_gradient(
            width=3,  # match amber width
            height=8, # match amber height
            left_color=BLUE_D,
            right_color=GOLD_C,
            resolution=100
        ).shift(3 * LEFT)  # match amber position

        minuses = VGroup(*[TexText(r"\textbf{-}", font_size=48) for _ in range(11)])
        
        # Arrange them vertically with a bit of spacing
        minuses.arrange(DOWN, buff=0.6).shift(1.6*LEFT)


        # Optional label to show it's still amber
        # amber_label = TexText("Amber", font_size=44).next_to(amber, UP)

        # Group and fade in
        self.play(FadeIn(gradient_overlay),FadeIn(amber2),FadeIn(minuses))


        def add_soft_edge_glow(shape, base_color, glow_color=GREEN, layers=5, scale_factor=2):
            glows = VGroup()
            for i in range(layers):
                layer = shape.copy()
                opacity = 0.15 * (1 - i / layers)  # Decreasing opacity
                scale = 1 + (i + 1) * (scale_factor - 1) / layers  # Increasing size
                layer.set_fill(glow_color, opacity=opacity)
                layer.set_stroke(width=0)
                layer.scale(scale)
                glows.add(layer)
            shape.set_fill(base_color)  # Reset the fill color of the original shape
            return glows

        # Object 1: Paper
        Object1block = Rectangle(height=0.3, width=0.5, fill_color=GREY_C, stroke_width=0, fill_opacity=0.75)
        Object1glow = add_soft_edge_glow(Object1block, GREY_C)
        Object1text = TexText(r"Paper", font_size=32).next_to(Object1block, RIGHT)
        Object1 = VGroup(Object1glow, Object1block, Object1text).shift(DOWN * 5 + RIGHT)

        # Object 2: Dust
        Object2block = Circle(radius=0.3, fill_color=GREY_B, stroke_width=0, fill_opacity=0.75)
        Object2glow = add_soft_edge_glow(Object2block, GREY_B)
        Object2text = TexText(r"Dust", font_size=32).next_to(Object2block, RIGHT)
        Object2 = VGroup(Object2glow, Object2block, Object2text).shift(5 * UP + RIGHT)

        # Object 3: Hair
        Object3block = Rectangle(height=0.7, width=0.1, fill_color=LIGHT_BROWN, stroke_width=0, fill_opacity=0.75)
        Object3glow = add_soft_edge_glow(Object3block, LIGHT_BROWN)
        Object3text = TexText(r"Hair", font_size=32).next_to(Object3block, RIGHT)
        Object3 = VGroup(Object3glow, Object3block, Object3text).shift(RIGHT * 7.5)

        self.add(Object1, Object2, Object3)

        self.play(
            Object1.animate.shift(3 * UP + 2.25 * LEFT),
            Object2.animate.shift(3 * DOWN + 2.2 * LEFT),
            Object3.animate.shift(8.95 * LEFT),
            rate_func=linear,
            run_time=3
        )
        self.wait(2)




        self.wait(10)
        # oscillation = [protonsFur.animate.shift(0.2 * UP), *[flat_electronsFur.animate.shift(0.2 * UP+0.1*LEFT)]]



        # for _ in range(4):
        #     self.play(*oscillation, run_time=0.3)

        EA1 = TexText(r"Resin electron affinity >",font_size=36).shift(4*RIGHT+2*UP)
        EA2 = TexText(r"Fur electron affinity",font_size=36).next_to(EA1,DOWN)
        
        self.play(FadeIn(EA1),FadeIn(EA2))

        self.wait(5)


        amber_text1 = TexText(R"Amber $\Leftrightarrow$",font_size=40).shift(4*RIGHT)
        amber_text2 = Text(R"ηλεκτροv",font_size=32).next_to(amber_text1,RIGHT)

        amber_text3 = TexText(r" = élektron",font_size=40).next_to(amber_text1,DOWN).shift(1.5*RIGHT)
        self.play(FadeIn(amber_text1))
        self.play(FadeIn(amber_text2))
        self.play(FadeIn(amber_text3))
        

        self.wait(2)

        ###
        # self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_1_electric_charge_and_conservation/sound/7_elec_lecture1.mp3')
        # self.wait(12)



        triboelectric_text1 = TexText(r"If you are curious about the electron affinities of other materials,",font_size=28).shift(3*DOWN+3*RIGHT)
        triboelectric_text2 = TexText(r"look up the Triboelectric Series",font_size=28).next_to(triboelectric_text1,DOWN)
        self.play(FadeIn(triboelectric_text1),FadeIn(triboelectric_text2))
        self.wait(3)
        self.play(FadeOut(triboelectric_text1),FadeOut(triboelectric_text2),FadeOut(amber_text1),FadeOut(amber_text2),FadeOut(amber_text3),FadeOut(EA1),FadeOut(EA2),FadeOut(Object1),FadeOut(Object2),FadeOut(Object3),FadeOut(gradient_overlay),FadeOut(amber2),FadeOut(minuses))
        self.wait(1)


        # rightmost_electrons = [row[-1] for row in electronsFur]  # One from each row

        # edge_electrons = [row[-1] for row in electronsFur[:3]] + [row[-2] for row in electronsFur[3:6]]

        # for i, e in enumerate(edge_electrons):
        #     target_index = i % len(flat_electronsAmber)
        #     target_pos = flat_electronsAmber[target_index].get_center() + 0.3 * LEFT
        #     self.play(e.animate.move_to(target_pos), run_time=0.5)



        # fur_charge_group = VGroup(protonsFur, *flat_electronsFur)
        # oscillation = [fur_charge_group.animate.shift(0.2 * UP), fur_charge_group.animate.shift(0.2 * DOWN)]

        # for _ in range(4):
        #     self.play(*oscillation, run_time=0.3)

        # self.wait(1)

        ## finish above tomorrow





class ChargingObjects(InteractiveScene):
    def construct(self):
        text1 = "There are three main ways objects can become charged: Friction, contact, and induction."
        text2 = "When you rub two materials together, if one material holds charge carrier more weakly than the other, you can scrape electrons off it and onto the other. This builds up charge."


        square1 = Rectangle(width=4,height=4,fill_opacity=0.5,stroke_color=GREY_C).shift(3*RIGHT)
        square2 = Rectangle(width=4,height=4,fill_opacity=0.5,stroke_color=GREY_C).shift(3*LEFT)

        charge1 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(3*RIGHT+UP)
        charge2 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*RIGHT+UP)
        charge3 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(1*RIGHT+UP)
        charge4 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*RIGHT)
        charge5 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(1*RIGHT)
        charge6 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(3*RIGHT)
        charge7 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*RIGHT+DOWN)
        charge8 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(1*RIGHT+DOWN)
        charge9 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(3*RIGHT+DOWN)
        #add same amount of charges on square2 also so this doesn't impact next animation
        audio_path1 = add_voiceover(self,text1)
        sync_animation_with_audio(self,audio_path=audio_path1,total_anim_time=0)

        audio_path2 = add_voiceover(self,text2)


        self.play(FadeIn(square1),FadeIn(square2),FadeIn(charge1),FadeIn(charge2),FadeIn(charge3),FadeIn(charge4),FadeIn(charge5),FadeIn(charge6),FadeIn(charge7),FadeIn(charge8),FadeIn(charge9))
        self.play(square1.animate.shift(1*LEFT),square2.animate.shift(1*RIGHT),charge1.animate.shift(1*LEFT),charge2.animate.shift(1*LEFT),charge3.animate.shift(1*LEFT),charge4.animate.shift(1*LEFT),charge5.animate.shift(1*LEFT),charge6.animate.shift(1*LEFT),charge7.animate.shift(1*LEFT),charge8.animate.shift(1*LEFT),charge9.animate.shift(1*LEFT),run_time=0.5)
        self.play(square1.animate.shift(1*DOWN),square2.animate.shift(1*UP),charge1.animate.shift(1*DOWN),charge2.animate.shift(1*DOWN),charge3.animate.shift(1*DOWN),charge4.animate.shift(1*DOWN),charge5.animate.shift(1*DOWN),charge6.animate.shift(1*DOWN),charge7.animate.shift(1*DOWN),charge8.animate.shift(1*DOWN),charge9.animate.shift(1*DOWN),run_time=0.5)
        self.play(square1.animate.shift(1*UP),square2.animate.shift(1*DOWN),charge1.animate.shift(1*UP),charge2.animate.shift(1*UP),charge3.animate.shift(1*UP),charge4.animate.shift(1*UP),charge5.animate.shift(1*UP),charge6.animate.shift(1*UP),charge7.animate.shift(1*UP),charge8.animate.shift(1*UP),charge9.animate.shift(1*UP),run_time=0.5)
        self.play(square1.animate.shift(1*DOWN),square2.animate.shift(1*UP),charge1.animate.shift(1*DOWN),charge2.animate.shift(1*DOWN),charge3.animate.shift(1*DOWN),charge4.animate.shift(1*DOWN),charge5.animate.shift(1*DOWN),charge6.animate.shift(1*DOWN),charge7.animate.shift(1*DOWN),charge8.animate.shift(1*DOWN),charge9.animate.shift(1*DOWN),run_time=0.5)
        self.play(square1.animate.shift(1*UP),square2.animate.shift(1*DOWN),charge1.animate.shift(1*UP),charge2.animate.shift(1*UP),charge3.animate.shift(1*UP),charge4.animate.shift(1*UP),charge5.animate.shift(1*UP),charge6.animate.shift(1*UP),charge7.animate.shift(1*UP),charge8.animate.shift(1*UP),charge9.animate.shift(1*UP),run_time=0.5)
        self.play(square1.animate.shift(1*DOWN),square2.animate.shift(1*UP),charge1.animate.shift(1*DOWN),charge2.animate.shift(1*DOWN),charge3.animate.shift(1*DOWN),charge4.animate.shift(1*DOWN),charge5.animate.shift(1*DOWN),charge6.animate.shift(1*DOWN),charge7.animate.shift(1*DOWN),charge8.animate.shift(1*DOWN),charge9.animate.shift(1*DOWN),run_time=0.5)
        self.play(square1.animate.shift(1*UP),square2.animate.shift(1*DOWN),charge1.animate.shift(1*UP),charge2.animate.shift(1*UP),charge3.animate.shift(1*UP),charge4.animate.shift(1*UP),charge5.animate.shift(1*UP),charge6.animate.shift(1*UP),charge7.animate.shift(1*UP),charge8.animate.shift(1*UP),charge9.animate.shift(1*UP),run_time=0.5)
        self.play(square1.animate.shift(1*DOWN),square2.animate.shift(1*UP),charge1.animate.shift(1*DOWN),charge2.animate.shift(1*DOWN),charge3.animate.shift(1*UP),charge4.animate.shift(1*DOWN),charge5.animate.shift(1*UP),charge6.animate.shift(1*DOWN),charge7.animate.shift(1*DOWN),charge8.animate.shift(1*UP),charge9.animate.shift(1*DOWN),run_time=0.5)
        self.play(square1.animate.shift(1*UP),square2.animate.shift(1*DOWN),charge1.animate.shift(1*UP),charge2.animate.shift(1*UP),charge3.animate.shift(1*DOWN),charge4.animate.shift(1*UP),charge5.animate.shift(1*DOWN),charge6.animate.shift(1*UP),charge7.animate.shift(1*UP),charge8.animate.shift(1*DOWN),charge9.animate.shift(1*UP),run_time=0.5)
        self.play(square1.animate.shift(1*DOWN),square2.animate.shift(1*UP),charge1.animate.shift(1*DOWN),charge2.animate.shift(1*DOWN),charge3.animate.shift(1*UP),charge4.animate.shift(1*DOWN),charge5.animate.shift(1*UP),charge6.animate.shift(1*DOWN),charge7.animate.shift(1*DOWN),charge8.animate.shift(1*UP),charge9.animate.shift(1*DOWN),run_time=0.5)
        self.play(square1.animate.shift(1*UP),square2.animate.shift(1*DOWN),charge1.animate.shift(1*UP),charge2.animate.shift(1*UP),charge3.animate.shift(1*DOWN),charge4.animate.shift(1*UP),charge5.animate.shift(1*DOWN),charge6.animate.shift(1*UP),charge7.animate.shift(1*UP),charge8.animate.shift(1*DOWN),charge9.animate.shift(1*UP),run_time=0.5)
        self.play(square1.animate.shift(1*RIGHT),square2.animate.shift(1*LEFT),charge1.animate.shift(1*RIGHT),charge2.animate.shift(1*RIGHT),charge3.animate.shift(1*LEFT),charge4.animate.shift(1*RIGHT),charge5.animate.shift(1*LEFT),charge6.animate.shift(1*RIGHT),charge7.animate.shift(1*RIGHT),charge8.animate.shift(1*LEFT),charge9.animate.shift(1*RIGHT),run_time=0.5)
        self.wait(1)
        sync_animation_with_audio(self,audio_path=audio_path2,total_anim_time=8)

        self.play(FadeOut(square1),FadeOut(square2),FadeOut(charge1),FadeOut(charge2),FadeOut(charge3),FadeOut(charge4),FadeOut(charge5),FadeOut(charge6),FadeOut(charge7),FadeOut(charge8),FadeOut(charge9))


        text3 = "If a charged object touches a neutral one, some of the charge spreads out."


        square1 = Rectangle(width=4,height=4,fill_opacity=0.5,stroke_color=GREY_C).shift(3*RIGHT)
        square2 = Rectangle(width=4,height=4,fill_opacity=0.5,stroke_color=GREY_C).shift(3*LEFT)

        charge1 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(3*RIGHT+UP)
        charge2 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*RIGHT+UP)
        charge3 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(1*RIGHT+UP)
        charge4 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*RIGHT)
        charge5 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(1*RIGHT)
        charge6 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(3*RIGHT)
        charge7 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*RIGHT+DOWN)
        charge8 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(1*RIGHT+DOWN)
        charge9 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(3*RIGHT+DOWN)

        audio_path3 = add_voiceover(self,text3)


        self.play(FadeIn(square1),FadeIn(square2),FadeIn(charge1),FadeIn(charge2),FadeIn(charge3),FadeIn(charge4),FadeIn(charge5),FadeIn(charge6),FadeIn(charge7),FadeIn(charge8),FadeIn(charge9))
        self.play(square1.animate.shift(1*LEFT),square2.animate.shift(1*RIGHT),charge1.animate.shift(1*LEFT),charge2.animate.shift(1*LEFT),charge3.animate.shift(1*LEFT),charge4.animate.shift(1*LEFT),charge5.animate.shift(1*LEFT),charge6.animate.shift(1*LEFT),charge7.animate.shift(1*LEFT),charge8.animate.shift(1*LEFT),charge9.animate.shift(1*LEFT),run_time=0.5)
        self.play(charge3.animate.shift(1*LEFT),charge5.animate.shift(1*LEFT),charge8.animate.shift(1*LEFT))
        self.play(square1.animate.shift(1*RIGHT),square2.animate.shift(1*LEFT),charge1.animate.shift(1*RIGHT),charge2.animate.shift(1*RIGHT),charge3.animate.shift(1*LEFT),charge4.animate.shift(1*RIGHT),charge5.animate.shift(1*LEFT),charge6.animate.shift(1*RIGHT),charge7.animate.shift(1*RIGHT),charge8.animate.shift(1*LEFT),charge9.animate.shift(1*RIGHT),run_time=0.5)
        sync_animation_with_audio(self,audio_path=audio_path3,total_anim_time=3)

        self.play(FadeOut(square1),FadeOut(square2),FadeOut(charge1),FadeOut(charge2),FadeOut(charge3),FadeOut(charge4),FadeOut(charge5),FadeOut(charge6),FadeOut(charge7),FadeOut(charge8),FadeOut(charge9))

        text4 = "And finally, even without touching — a charged object can rearrange the charges inside another object. That’s called induction."


        square1 = Rectangle(width=4,height=4,fill_opacity=0.5,fill_color=GREY_C,stroke_color=GREY_C).shift(3*RIGHT)
        square2 = Rectangle(width=4,height=4,fill_opacity=0.5,fill_color=BLUE_D,stroke_color=BLUE_D).shift(5*LEFT)

        charge1 = VGroup(Dot(radius=0.2,fill_color=RED_D),TexText(r"\textbf{+}",font_size=24)).shift(3*RIGHT+UP)
        charge2 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*RIGHT+UP)
        charge3 = VGroup(Dot(radius=0.2,fill_color=RED_D),TexText(r"\textbf{+}",font_size=24)).shift(1*RIGHT+UP)
        charge4 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*RIGHT)
        charge5 = VGroup(Dot(radius=0.2,fill_color=RED_D),TexText(r"\textbf{+}",font_size=24)).shift(1*RIGHT)
        charge6 = VGroup(Dot(radius=0.2,fill_color=RED_D),TexText(r"\textbf{+}",font_size=24)).shift(3*RIGHT)
        charge7 = VGroup(Dot(radius=0.2,fill_color=RED_D),TexText(r"\textbf{+}",font_size=24)).shift(2*RIGHT+DOWN)
        charge8 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(1*RIGHT+DOWN)
        charge9 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(3*RIGHT+DOWN)

        audio_path4 = add_voiceover(self,text4)

        self.play(FadeIn(square1),FadeIn(square2),FadeIn(charge1),FadeIn(charge2),FadeIn(charge3),FadeIn(charge4),FadeIn(charge5),FadeIn(charge6),FadeIn(charge7),FadeIn(charge8),FadeIn(charge9))
        self.play(square2.animate.shift(3*RIGHT),charge1.animate.shift(2*LEFT),charge2.animate.shift(3*RIGHT),charge3.animate.shift(0*LEFT),charge4.animate.shift(3*RIGHT),charge5.animate.shift(0*LEFT),charge6.animate.shift(2*LEFT),charge7.animate.shift(1*LEFT),charge8.animate.shift(4*RIGHT),charge9.animate.shift(2*RIGHT),run_time=3)
        sync_animation_with_audio(self,audio_path=audio_path4,total_anim_time=4)
        self.play(FadeOut(square1),FadeOut(square2),FadeOut(charge1),FadeOut(charge2),FadeOut(charge3),FadeOut(charge4),FadeOut(charge5),FadeOut(charge6),FadeOut(charge7),FadeOut(charge8),FadeOut(charge9))


class ConservationOfCharge(InteractiveScene):
    def construct(self):
        text1 = "Now here’s something really important: electric charge is conserved. That means the total amount of charge in a closed system always stays the same. You can move charge around, separate it, or combine it — but you can’t create or destroy it. Even when you rub a balloon on your hair, no new charge is created — it’s just moved from one place to another."


        square = Rectangle(width=6,height=6,fill_opacity=0.5,stroke_color=GREY_C)
        #Do insulator first then show charges moving.
        def drift(mob):
            drift_strength = 1  # smaller = slower drift
            dx = drift_strength * (np.random.rand() - 0.5)
            dy = drift_strength * (np.random.rand() - 0.5)
            dz = 0
            # dz = drift_strength * (np.random.rand() - 0.5)
            new_pos = mob.get_center() + np.array([dx, dy, dz])

            if -2.8 < new_pos[0] < 2.8 and -2.8 < new_pos[1] < 2.8:
                self.play(mob.animate.shift(dx*RIGHT+ dy*UP),run_time = 0.05)


        # charge1 = VGroup(Dot(radius=0.2,fill_color=RED_D),TexText(r"\textbf{+}",font_size=24)).shift(2*RIGHT)
        # charge2 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*RIGHT+2*UP)
        # charge3 = VGroup(Dot(radius=0.2,fill_color=RED_D),TexText(r"\textbf{+}",font_size=24)).shift(2*RIGHT+2*DOWN)
        # charge4 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24))
        # charge5 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*UP)
        # charge6 = VGroup(Dot(radius=0.2,fill_color=RED_D),TexText(r"\textbf{+}",font_size=24)).shift(2*DOWN)
        # charge7 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*LEFT)
        # charge8 = VGroup(Dot(radius=0.2,fill_color=RED_D),TexText(r"\textbf{+}",font_size=24)).shift(2*LEFT+2*UP)
        # charge9 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*LEFT+2*DOWN)

        charge1 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*RIGHT)
        charge2 = VGroup(Dot(radius=0.2,fill_color=RED_D),TexText(r"\textbf{+}",font_size=24)).shift(1*RIGHT)
        charge3 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24))
        charge4 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(1*LEFT)
        charge5 = VGroup(Dot(radius=0.2,fill_color=RED_D),TexText(r"\textbf{+}",font_size=24)).shift(2*LEFT)
        charge6 = VGroup(Dot(radius=0.2,fill_color=RED_D),TexText(r"\textbf{+}",font_size=24)).shift(1*LEFT+1*UP)
        charge7 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(1*UP)
        charge8 = VGroup(Dot(radius=0.2,fill_color=RED_D),TexText(r"\textbf{+}",font_size=24)).shift(1*RIGHT+1*UP)
        charge9 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*UP)
        charge10 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(1*LEFT+1*DOWN)
        charge11 = VGroup(Dot(radius=0.2,fill_color=RED_D),TexText(r"\textbf{+}",font_size=24)).shift(1*DOWN)
        charge12 = VGroup(Dot(radius=0.2,fill_color=RED_D),TexText(r"\textbf{+}",font_size=24)).shift(1*RIGHT+1*DOWN)
        # charge13 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(1*DOWN)
        audio_path1 = add_voiceover(self,text1)


        self.play(FadeIn(square),FadeIn(charge1),FadeIn(charge2),FadeIn(charge3),FadeIn(charge4),FadeIn(charge5),FadeIn(charge6),FadeIn(charge7),FadeIn(charge8),FadeIn(charge9))
        totalchargetext = TexText(r"Total Charge $= 0$",font_size=36).shift(3.5*UP)
        self.play(FadeIn(totalchargetext))
        N_steps = 50
        for i in range(N_steps):
            drift(charge1),drift(charge2),drift(charge3),drift(charge4),drift(charge5),drift(charge6),drift(charge7),drift(charge8),drift(charge9)#,drift(charge10),drift(charge11),drift(charge12),drift(charge13)
        self.wait(1)
        sync_animation_with_audio(self,audio_path=audio_path1,total_anim_time=5.5)

        self.play(FadeOut(square),FadeOut(charge1),FadeOut(charge2),FadeOut(charge3),FadeOut(charge4),FadeOut(charge5),FadeOut(charge6),FadeOut(charge7),FadeOut(charge8),FadeOut(charge9))



class Outro(InteractiveScene):
    def construct(self):
        #some text reading summary points
        # text1 = "So now you have a basic understanding of what electric charge is, how it behaves, and how it can move from place to place. In the 18th and 19th century, a lot of good work was undertaken into understanding how charge could be manipulated. This work completely changed the world as we knew it, and led to the industrial revolution. All electronic devices you have ever used rely on manipulating charge carriers, and in the present day we have an exceptionally deep understanding of them."
        # text2 = "This being said, no one knows why charge is actually a thing in the first place. For now, we just accept it as something certain particles have."
        # text3 = "Regardless, in the next lecture, we’ll learn something deeper: how to calculate the force between charges. It turns out that even simple charges can create powerful forces — and that’s what Coulomb’s Law is all about."
        # square = Rectangle(width=6,height=6,fill_opacity=0.5,stroke_color=GREY_C)
        # #Do insulator first then show charges moving.
        # def drift(mob):
        #     drift_strength = 1  # smaller = slower drift
        #     dx = drift_strength * (np.random.rand() - 0.5)
        #     dy = drift_strength * (np.random.rand() - 0.5)
        #     dz = 0
        #     # dz = drift_strength * (np.random.rand() - 0.5)
        #     new_pos = mob.get_center() + np.array([dx, dy, dz])

        #     if -2.8 < new_pos[0] < 2.8 and -2.8 < new_pos[1] < 2.8:
        #         self.play(mob.animate.shift(dx*RIGHT+ dy*UP),run_time = 0.05)

        # charge1 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*RIGHT)
        # charge2 = VGroup(Dot(radius=0.2,fill_color=RED_D),TexText(r"\textbf{+}",font_size=24)).shift(1*RIGHT)
        # charge3 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24))
        # charge4 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(1*LEFT)
        # charge5 = VGroup(Dot(radius=0.2,fill_color=RED_D),TexText(r"\textbf{+}",font_size=24)).shift(2*LEFT)
        # charge6 = VGroup(Dot(radius=0.2,fill_color=RED_D),TexText(r"\textbf{+}",font_size=24)).shift(1*LEFT+1*UP)
        # charge7 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(1*UP)
        # charge8 = VGroup(Dot(radius=0.2,fill_color=RED_D),TexText(r"\textbf{+}",font_size=24)).shift(1*RIGHT+1*UP)
        # charge9 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(2*UP)
        # charge10 = VGroup(Dot(radius=0.2,fill_color=BLUE_D),TexText(r"\textbf{-}",font_size=24)).shift(1*LEFT+1*DOWN)
        # charge11 = VGroup(Dot(radius=0.2,fill_color=RED_D),TexText(r"\textbf{+}",font_size=24)).shift(1*DOWN)
        # charge12 = VGroup(Dot(radius=0.2,fill_color=RED_D),TexText(r"\textbf{+}",font_size=24)).shift(1*RIGHT+1*DOWN)
        # audio_path1 = add_voiceover(self,text1)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_1_electric_charge_and_conservation/sound/8_elec_lecture1.mp3')

        summarytext = TexText(r"Summary",font_size=52).shift(3*UP)
        summary_lines = [
            TexText(r"1. Atoms: protons $+e$, neutrons 0, electrons $-e$", font_size=42),
            TexText(r"2. Charge is conserved", font_size=42),
            TexText(r"3. Like charges repel, opposites attract", font_size=42),
            TexText(r"4. Electronic devices: control charge carriers", font_size=42),
            TexText(r"5. Conductors: mobile charge carriers, insulators: fixed", font_size=42),
            TexText(r"6. Rubbing two materials transfers electrons from the one with lower", font_size=42),
            TexText(r"electron affinity to the one with higher affinity.", font_size=42),
        ]

        summary_lines[0].next_to(summarytext, DOWN, buff=0.8).shift(2*LEFT)


        for i in range(1, len(summary_lines)):
            summary_lines[i].next_to(summary_lines[i-1], DOWN, buff=0.3)
            summary_lines[i].align_to(summary_lines[0], LEFT)

        summary_lines[6].shift(0.5*RIGHT)
        summary_group = VGroup(summarytext, *summary_lines)

        # Then animate:
        self.wait(1)
        self.play(FadeIn(summarytext))
        self.wait(2)
        self.play(FadeIn(summary_lines[0]))
        self.wait(20)
        self.play(FadeIn(summary_lines[1]))
        self.wait(3)
        self.play(FadeIn(summary_lines[2]))
        self.wait(3)
        self.play(FadeIn(summary_lines[3]))
        self.wait(3)
        self.play(FadeIn(summary_lines[4]))
        self.wait(4)
        self.play(FadeIn(summary_lines[5]),FadeIn(summary_lines[6]))

        # for line in summary_lines:
        #     self.play(FadeIn(line), run_time=0.4)
        # self.wait(1)
        # self.play(FadeIn(summarytext))
        # self.play(FadeIn(summary1text))
        # self.play(FadeIn(summary2text))
        # self.play(FadeIn(summary3text))
        # self.play(FadeIn(summary4text))
        # self.play(FadeIn(summary5text))
        # self.play(FadeIn(summary6text))


        # sync_animation_with_audio(self,audio_path=audio_path1,total_anim_time=5)
        # audio_path2 = add_voiceover(self,text2)
        # sync_animation_with_audio(self,audio_path=audio_path2,total_anim_time=0)
        # audio_path3 = add_voiceover(self,text3)
        # sync_animation_with_audio(self,audio_path=audio_path3,total_anim_time=0)
        self.wait(12)
        Nexttimetext2 = TexText(r"Coulomb's Law", font_size=52).to_edge(BOTTOM).shift(DOWN*1.75)
        Nexttimetext1 = TexText(r"Next Lecture:", font_size=32).next_to(Nexttimetext2,UP).shift(0.8*LEFT)
        self.play(FadeIn(Nexttimetext1))
        self.play(FadeIn(Nexttimetext2))
        self.wait(8)

        self.play(FadeOut(summarytext))
        for line in summary_lines: 
            self.play(FadeOut(line), run_time=0.4)

        self.play(FadeOut(Nexttimetext1),FadeOut(Nexttimetext2))
        self.wait(1)


        # self.play(FadeIn(square),FadeIn(charge1),FadeIn(charge2),FadeIn(charge3),FadeIn(charge4),FadeIn(charge5),FadeIn(charge6),FadeIn(charge7),FadeIn(charge8),FadeIn(charge9))
        # N_steps = 50
        # for i in range(N_steps):
        #     drift(charge1),drift(charge2),drift(charge3),drift(charge4),drift(charge5),drift(charge6),drift(charge7),drift(charge8),drift(charge9)#,drift(charge10),drift(charge11),drift(charge12),drift(charge13)
        # self.wait(1)

        # self.play(FadeOut(square),FadeOut(charge1),FadeOut(charge2),FadeOut(charge3),FadeOut(charge4),FadeOut(charge5),FadeOut(charge6),FadeOut(charge7),FadeOut(charge8),FadeOut(charge9))



class Lecture_Final(Scene):
    def construct(self):
        IntroScene.construct(self)
        WhatIsCharge.construct(self)
        Atoms.construct(self)
        BasicRuleOfCharge.construct(self)
        ConductorsInsulators.construct(self)
        ReturnToAmber.construct(self)
        Outro.construct(self)
    def drift(self, mob):
        drift_strength = 1  # Smaller = slower drift
        dx = drift_strength * (random.random() - 0.5)
        dy = drift_strength * (random.random() - 0.5)
        new_pos = mob.get_center() + np.array([dx, dy, 0])

        # Boundaries
        if -4.5 < new_pos[0] < 4.5 and -3 < new_pos[1] < 2:
            self.play(mob.animate.shift(dx * RIGHT + dy * UP), run_time=0.05)

    def drift_all(self):
        drift_strength = 1  # Smaller = slower drift
        animations = []

        for e in self.electrons:
            dx = drift_strength * (random.random() - 0.5)
            dy = drift_strength * (random.random() - 0.5)
            new_pos = e.get_center() + np.array([dx, dy, 0])

            # Boundaries
            if -4.5 < new_pos[0] < 4.5 and -3 < new_pos[1] < 2:
                animations.append(e.animate.shift(dx * RIGHT + dy * UP))

        # Play all drift animations simultaneously
        if animations:
            self.play(AnimationGroup(*animations, lag_ratio=0), run_time=0.1)



