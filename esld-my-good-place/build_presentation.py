# -*- coding: utf-8 -*-
"""Generate 'My Good Place' - ESLD student presentation by Mila."""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

# ---------- palette (calm / nature / cozy) ----------
CREAM      = RGBColor(0xF7, 0xF4, 0xEC)   # soft warm background
SAGE       = RGBColor(0x6E, 0x8B, 0x6E)   # sage green (bands)
SAGE_DK    = RGBColor(0x3E, 0x53, 0x3F)   # deep forest (titles)
INK        = RGBColor(0x33, 0x3B, 0x33)   # body text
TERRA      = RGBColor(0xC1, 0x7A, 0x4E)   # warm terracotta accent
LIGHT_SAGE = RGBColor(0xE4, 0xEB, 0xE0)   # panel fill
WHITE      = RGBColor(0xFF, 0xFF, 0xFF)
DOT        = RGBColor(0x9A, 0x7A, 0x4E)   # muted gold bullet

FONT_TITLE = "Georgia"
FONT_BODY  = "Calibri"

prs = Presentation()
prs.slide_width  = Inches(13.333)
prs.slide_height = Inches(7.5)
SW, SH = prs.slide_width, prs.slide_height
BLANK = prs.slide_layouts[6]


def bg(slide, color=CREAM):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = color


def rect(slide, x, y, w, h, color, line=None, shape=MSO_SHAPE.RECTANGLE):
    sp = slide.shapes.add_shape(shape, x, y, w, h)
    sp.fill.solid()
    sp.fill.fore_color.rgb = color
    if line is None:
        sp.line.fill.background()
    else:
        sp.line.color.rgb = line
        sp.line.width = Pt(1)
    sp.shadow.inherit = False
    return sp


def textbox(slide, x, y, w, h, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    return tb, tf


def set_run(r, text, size, color, bold=False, italic=False, font=FONT_BODY):
    r.text = text
    r.font.size = Pt(size)
    r.font.color.rgb = color
    r.font.bold = bold
    r.font.italic = italic
    r.font.name = font


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def accent_corner(slide):
    """small decorative sage strip on the left edge."""
    rect(slide, 0, 0, Inches(0.22), SH, SAGE)


def header(slide, title, kicker=None):
    accent_corner(slide)
    tb, tf = textbox(slide, Inches(0.7), Inches(0.55), Inches(11.9), Inches(1.2))
    if kicker:
        p = tf.paragraphs[0]
        set_run(p.add_run(), kicker.upper(), 13, TERRA, bold=True, font=FONT_BODY)
        p.space_after = Pt(2)
        p2 = tf.add_paragraph()
    else:
        p2 = tf.paragraphs[0]
    set_run(p2.add_run(), title, 34, SAGE_DK, bold=True, font=FONT_TITLE)
    # underline accent
    rect(slide, Inches(0.72), Inches(1.72), Inches(1.5), Pt(3), TERRA)


def bullets(slide, items, top=Inches(2.15), left=Inches(0.9),
            width=Inches(11.4), size=20, gap=10):
    tb, tf = textbox(slide, left, top, width, Inches(4.7))
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(gap)
        # gold dot
        set_run(p.add_run(), "•  ", size, DOT, bold=True)
        set_run(p.add_run(), it, size, INK)
    return tb


# ============================================================
# SLIDE 1 — Title
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s, SAGE_DK)
# soft panel
panel = rect(s, Inches(1.4), Inches(2.0), Inches(10.5), Inches(3.5), CREAM,
             shape=MSO_SHAPE.ROUNDED_RECTANGLE)
rect(s, Inches(1.4), Inches(2.0), Inches(0.18), Inches(3.5), TERRA)

tb, tf = textbox(s, Inches(1.9), Inches(2.35), Inches(9.6), Inches(2.9),
                 anchor=MSO_ANCHOR.MIDDLE)
p = tf.paragraphs[0]
p.alignment = PP_ALIGN.CENTER
set_run(p.add_run(), "My Good Place", 60, SAGE_DK, bold=True, font=FONT_TITLE)
p2 = tf.add_paragraph()
p2.alignment = PP_ALIGN.CENTER
p2.space_before = Pt(14)
set_run(p2.add_run(), "By: Mila", 28, TERRA, italic=True, font=FONT_TITLE)
p3 = tf.add_paragraph()
p3.alignment = PP_ALIGN.CENTER
p3.space_before = Pt(10)
set_run(p3.add_run(), "ESLD Project", 16, INK)

tb2, tf2 = textbox(s, Inches(0), Inches(6.5), SW, Inches(0.6))
pp = tf2.paragraphs[0]; pp.alignment = PP_ALIGN.CENTER
set_run(pp.add_run(), "A story about peace, kindness, and home",
        16, RGBColor(0xD9, 0xE2, 0xD5), italic=True, font=FONT_TITLE)
notes(s, "Title slide. Introduce the project: My Good Place, by Mila.")

# ============================================================
# SLIDE 2 — Who Was I on Earth?
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
header(s, "Who Was I on Earth?", "About Me")
bullets(s, [
    "My name is Mila.",
    "On Earth, I worked as an event manager. I spent many years organizing "
    "events and helping people create happy memories.",
    "I always wanted everything to be beautiful and well organized.",
    "I cared deeply about my family and friends. I enjoyed reading books, "
    "doing puzzles, painting by numbers, and spending time in nature.",
    "Sometimes I worried too much and tried to make everything perfect. "
    "I wanted everyone to be happy, even if it meant forgetting about myself.",
], size=19, gap=10)
notes(s, "Tell the class who Mila was on Earth: an event manager who loved "
         "organizing, family, reading, puzzles, painting, and nature.")

# ============================================================
# SLIDE 3 — Why Am I in The Good Place?
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
header(s, "Why Am I in The Good Place?", "My Good Deeds")
bullets(s, [
    "I tried to make the world a little better every day.",
    "I was kind to people.",
    "I helped others without expecting anything back.",
    "I believed that small acts of kindness could make a big difference.",
    "I wasn't perfect, but I always tried to learn from my mistakes.",
], size=21, gap=14)
notes(s, "Explain why Mila earned her place: kindness, helping others, "
         "small good acts, and learning from mistakes.")

# ============================================================
# SLIDE 4 — Home (Outside)
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
header(s, "My Good Place Home (Outside)", "My Dream Home")
# image placeholder (right)
ph = rect(s, Inches(7.15), Inches(2.15), Inches(5.35), Inches(4.55),
          LIGHT_SAGE, line=SAGE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
tbp, tfp = textbox(s, Inches(7.15), Inches(2.15), Inches(5.35), Inches(4.55),
                   anchor=MSO_ANCHOR.MIDDLE)
pp = tfp.paragraphs[0]; pp.alignment = PP_ALIGN.CENTER
set_run(pp.add_run(), "🏡\n", 40, SAGE)
pp2 = tfp.add_paragraph(); pp2.alignment = PP_ALIGN.CENTER
set_run(pp2.add_run(), "Insert photo of the house (outside)",
        16, SAGE_DK, bold=True)
bullets(s, [
    "My dream home is modern, bright, and surrounded by nature.",
    "It has large windows, beautiful trees, flowers, and a peaceful garden.",
    "The house is quiet, warm, and welcoming.",
    "When people visit, they immediately feel comfortable.",
], top=Inches(2.3), left=Inches(0.9), width=Inches(6.0), size=18, gap=14)
notes(s, "Show the OUTSIDE photo of the house. Describe it: modern, bright, "
         "surrounded by nature, large windows, garden, warm and welcoming.")

# ============================================================
# SLIDE 5 — Home (Inside)
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
header(s, "My Good Place Home (Inside)", "Inside My Home")
ph = rect(s, Inches(7.15), Inches(2.15), Inches(5.35), Inches(4.55),
          LIGHT_SAGE, line=SAGE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
tbp, tfp = textbox(s, Inches(7.15), Inches(2.15), Inches(5.35), Inches(4.55),
                   anchor=MSO_ANCHOR.MIDDLE)
pp = tfp.paragraphs[0]; pp.alignment = PP_ALIGN.CENTER
set_run(pp.add_run(), "🛋️\n", 40, SAGE)
pp2 = tfp.add_paragraph(); pp2.alignment = PP_ALIGN.CENTER
set_run(pp2.add_run(), "Insert photo of the interior",
        16, SAGE_DK, bold=True)

tb, tf = textbox(s, Inches(0.9), Inches(2.2), Inches(6.0), Inches(4.7))
p = tf.paragraphs[0]
set_run(p.add_run(), "Inside my house there is:", 18, INK, bold=True)
p.space_after = Pt(8)
for it in [
    "a large kitchen where friends can cook together",
    "a cozy living room with a fireplace",
    "a reading room full of books",
    "an art room where I can paint and build puzzles",
    "a large balcony with a view of the mountains and lake",
]:
    pp = tf.add_paragraph(); pp.space_after = Pt(8)
    set_run(pp.add_run(), "•  ", 17, DOT, bold=True)
    set_run(pp.add_run(), it, 17, INK)
pend = tf.add_paragraph(); pend.space_before = Pt(6)
set_run(pend.add_run(), "Everything is simple, modern, and peaceful.",
        17, SAGE_DK, italic=True)
notes(s, "Show the INSIDE photo. Walk through the rooms: kitchen, living room "
         "with fireplace, reading room, art room, and balcony with a view.")

# ============================================================
# SLIDE 6 — What My Home Says About Me
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
header(s, "What My Home Says About Me", "My Values")
bullets(s, [
    "My home shows what I value most.",
    "I don't care about expensive things or showing off.",
    "I value peace, family, friendship, creativity, and nature.",
    "My house is a place where everyone feels welcome.",
    "It reminds me that happiness comes from sharing life with people you "
    "care about.",
], size=20, gap=13)
notes(s, "Connect the home to Mila's values: peace, family, friendship, "
         "creativity, nature. Happiness = sharing life with loved ones.")

# ============================================================
# SLIDE 7 — Character Scene (intro)
# ============================================================
FULL_SCENE = (
    "One sunny morning, I decided to explore my neighborhood in The Good "
    "Place. Everything looked beautiful. The flowers were brighter than any "
    "flowers I had ever seen on Earth, and the air smelled fresh. I was "
    "carrying a basket of homemade cookies because I wanted to meet my "
    "neighbors.\n\n"
    "As I walked down the street, I saw Eleanor sitting on a bench eating "
    "frozen yogurt.\n"
    "“Hi,” I said with a smile. “I’m new here. Would you "
    "like a cookie?”\n"
    "Eleanor looked at the basket.\n"
    "“Free cookies? Either this is heaven… oh wait, it actually "
    "is.”\n"
    "I laughed and handed her one.\n"
    "“So,” Eleanor said, “what did you do on Earth?”\n"
    "“I organized events for many years. I liked bringing people "
    "together. I also loved reading, painting, and spending time with my "
    "family.”\n"
    "She nodded. “Wow. You sound… suspiciously nice.”\n"
    "“I wasn’t perfect,” I replied. “Sometimes I worried "
    "too much. I wanted everything to be perfect, and I forgot to "
    "relax.”\n"
    "Eleanor smiled. “Oh, trust me. Nobody here is perfect.”\n\n"
    "We started walking toward my house. When Eleanor saw it, her eyes "
    "became wide.\n"
    "“Whoa! This place is amazing! Are you secretly a millionaire?”\n"
    "I laughed. “No. I just wanted a home where everyone could feel "
    "welcome.”\n"
    "She looked through the large windows into the cozy living room.\n"
    "“I like this,” she said quietly. “It doesn’t feel "
    "fancy. It just feels… peaceful.”\n"
    "“That’s exactly what I wanted,” I answered.\n"
    "I showed her the reading room and the art room.\n"
    "“You really like quiet hobbies,” Eleanor said.\n"
    "“I do. They help me slow down.”\n"
    "She smiled. “You know, maybe I should spend less time worrying "
    "about frozen yogurt flavors and more time reading.”\n"
    "I laughed. “Or we could do both.”\n"
    "“Now that’s a perfect plan,” Eleanor said.\n\n"
    "We sat on the balcony with cookies and frozen yogurt, watching the "
    "sunset over the mountains. For the first time, I felt completely "
    "relaxed. I realized that The Good Place wasn’t just about having a "
    "beautiful house. It was about sharing peaceful moments with good people."
)

s = prs.slides.add_slide(BLANK)
bg(s, SAGE_DK)
rect(s, 0, 0, Inches(0.22), SH, TERRA)
tb, tf = textbox(s, Inches(0.7), Inches(0.55), Inches(11.9), Inches(1.2))
p = tf.paragraphs[0]
set_run(p.add_run(), "THE STORY", 13, RGBColor(0xE7, 0xC9, 0xB0), bold=True)
p2 = tf.add_paragraph()
set_run(p2.add_run(), "Character Scene", 34, WHITE, bold=True, font=FONT_TITLE)

tb2, tf2 = textbox(s, Inches(0.9), Inches(2.2), Inches(11.5), Inches(4.6))
p = tf2.paragraphs[0]
set_run(p.add_run(),
        "One sunny morning, I decided to explore my neighborhood in The Good "
        "Place. Everything looked beautiful. The flowers were brighter than "
        "any flowers I had ever seen on Earth, and the air smelled fresh. I "
        "was carrying a basket of homemade cookies because I wanted to meet "
        "my neighbors.",
        20, RGBColor(0xEC, 0xF0, 0xE8), italic=True, font=FONT_TITLE)
p.line_spacing = 1.25
p2 = tf2.add_paragraph(); p2.space_before = Pt(18)
set_run(p2.add_run(),
        "As I walked down the street, I saw Eleanor sitting on a bench "
        "eating frozen yogurt…", 18, RGBColor(0xD9, 0xE2, 0xD5))
notes(s, "FULL SCENE (read aloud):\n\n" + FULL_SCENE)

# ============================================================
# SLIDE 8 — Scene: the meeting (dialogue)
# ============================================================
def scene_line(tf, speaker, text, first=False, speaker_color=None):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    p.space_after = Pt(9)
    p.line_spacing = 1.1
    if speaker:
        set_run(p.add_run(), speaker + ":  ", 17,
                speaker_color or TERRA, bold=True)
        set_run(p.add_run(), text, 17, INK)
    else:
        set_run(p.add_run(), text, 16, SAGE_DK, italic=True)


s = prs.slides.add_slide(BLANK)
bg(s)
header(s, "Character Scene", "Meeting Eleanor")
tb, tf = textbox(s, Inches(0.9), Inches(2.15), Inches(11.5), Inches(4.9))
scene_line(tf, None, "Mila offers Eleanor a homemade cookie.", first=True)
scene_line(tf, "Mila", "“Hi. I’m new here. Would you like a "
                       "cookie?”")
scene_line(tf, "Eleanor", "“Free cookies? Either this is heaven… "
                          "oh wait, it actually is.”", speaker_color=SAGE)
scene_line(tf, "Eleanor", "“So, what did you do on Earth?”",
           speaker_color=SAGE)
scene_line(tf, "Mila", "“I organized events for many years. I liked "
                       "bringing people together. I also loved reading, "
                       "painting, and spending time with my family.”")
scene_line(tf, "Eleanor", "“Wow. You sound… suspiciously nice.”",
           speaker_color=SAGE)
scene_line(tf, "Mila", "“I wasn’t perfect. Sometimes I worried too "
                       "much, and I forgot to relax.”")
scene_line(tf, "Eleanor", "“Oh, trust me. Nobody here is perfect.”",
           speaker_color=SAGE)
notes(s, "Act out the first meeting between Mila and Eleanor.")

# ============================================================
# SLIDE 9 — Scene: at the house
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
header(s, "Character Scene", "At My House")
tb, tf = textbox(s, Inches(0.9), Inches(2.15), Inches(11.5), Inches(4.9))
scene_line(tf, None, "They walk to Mila’s house. Eleanor’s eyes "
                     "become wide.", first=True)
scene_line(tf, "Eleanor", "“Whoa! This place is amazing! Are you "
                          "secretly a millionaire?”", speaker_color=SAGE)
scene_line(tf, "Mila", "“No. I just wanted a home where everyone could "
                       "feel welcome.”")
scene_line(tf, "Eleanor", "“It doesn’t feel fancy. It just "
                          "feels… peaceful.”", speaker_color=SAGE)
scene_line(tf, "Mila", "“That’s exactly what I wanted.”")
scene_line(tf, "Eleanor", "“Maybe I should spend less time worrying "
                          "about frozen yogurt flavors and more time "
                          "reading.”", speaker_color=SAGE)
scene_line(tf, "Mila", "“Or we could do both.”")
scene_line(tf, "Eleanor", "“Now that’s a perfect plan.”",
           speaker_color=SAGE)
scene_line(tf, None, "They sit on the balcony with cookies and frozen yogurt, "
                     "watching the sunset over the mountains. For the first "
                     "time, Mila feels completely relaxed — The Good "
                     "Place is about sharing peaceful moments with good "
                     "people.")
notes(s, "Finish the scene at the house and on the balcony at sunset.")

# ============================================================
# SLIDE 10 — Reflection
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s, SAGE_DK)
rect(s, 0, 0, Inches(0.22), SH, TERRA)
tb, tf = textbox(s, Inches(0.7), Inches(0.6), Inches(11.9), Inches(1.0))
p = tf.paragraphs[0]
set_run(p.add_run(), "Reflection", 36, WHITE, bold=True, font=FONT_TITLE)
rect(s, Inches(0.72), Inches(1.55), Inches(1.5), Pt(3), TERRA)

panel = rect(s, Inches(0.9), Inches(2.2), Inches(11.5), Inches(4.3),
             CREAM, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
tb2, tf2 = textbox(s, Inches(1.4), Inches(2.2), Inches(10.5), Inches(4.3),
                   anchor=MSO_ANCHOR.MIDDLE)
for i, line in enumerate([
    "My Good Place is not about being rich or famous.",
    "It is about feeling safe, peaceful, and surrounded by people I care "
    "about.",
    "A beautiful home becomes even more special when it is filled with "
    "kindness, friendship, and happy memories.",
]):
    p = tf2.paragraphs[0] if i == 0 else tf2.add_paragraph()
    p.alignment = PP_ALIGN.CENTER
    p.space_after = Pt(18)
    p.line_spacing = 1.2
    col = SAGE_DK if i < 2 else TERRA
    set_run(p.add_run(), line, 22, col,
            italic=(i == 2), bold=(i == 0), font=FONT_TITLE)
notes(s, "Closing thoughts. The Good Place is about safety, peace, kindness, "
         "and the people we love — not wealth.")

out = "/home/user/Bitrix24/scratchpad_pptx/My_Good_Place_Mila.pptx"
prs.save(out)
print("Saved:", out, "| slides:", len(prs.slides._sldIdLst))
