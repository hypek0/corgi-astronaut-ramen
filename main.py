# (revised)
import math
import os
import random

from PIL import Image, ImageDraw


S = 2
SIZE = 1024
W = SIZE * S
NAVY = (15, 28, 58)
INK = (20, 31, 58)
WHITE = (250, 246, 231)
ORANGE = (232, 119, 54)


def sc(v):
    return int(round(v * S))


def ellipse(d, box, fill, outline=INK, width=4):
    d.ellipse(tuple(sc(v) for v in box), fill=fill, outline=outline, width=sc(width))


def line(d, pts, fill=INK, width=4, joint="curve"):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=sc(width), joint=joint)


def polygon(d, pts, fill, outline=INK, width=4):
    p = [(sc(x), sc(y)) for x, y in pts]
    d.polygon(p, fill=fill)
    if outline:
        d.line(p + [p[0]], fill=outline, width=sc(width), joint="curve")


def rounded(d, box, radius, fill, outline=INK, width=4):
    d.rounded_rectangle(tuple(sc(v) for v in box), radius=sc(radius), fill=fill,
                        outline=outline, width=sc(width))


def draw_space(d):
    d.rectangle((0, 0, W, W), fill=(14, 24, 54))
    random.seed(23)
    for i in range(115):
        x, y = random.randint(18, 1006), random.randint(18, 1006)
        r = random.choice([1.5, 2, 2.5, 3])
        color = random.choice([(255, 247, 208), (166, 213, 239), (255, 255, 255)])
        ellipse(d, (x-r, y-r, x+r, y+r), color, None, 0)
    for x, y, r in [(88, 215, 9), (925, 170, 8), (88, 820, 7), (936, 815, 10)]:
        line(d, [(x-r*1.7, y), (x+r*1.7, y)], (255, 231, 161), 3)
        line(d, [(x, y-r*1.7), (x, y+r*1.7)], (255, 231, 161), 3)
        ellipse(d, (x-3, y-3, x+3, y+3), (255, 251, 220), None, 0)


def draw_earth(d):
    # A cool luminous rim, then the blue globe clipped visually by the window.
    ellipse(d, (137, 135, 887, 885), (116, 207, 239), None, 0)
    ellipse(d, (149, 147, 875, 873), (45, 135, 201), INK, 4)
    # Stylized continents.
    polygon(d, [(260, 275), (306, 236), (358, 247), (388, 278), (377, 318),
                (344, 337), (328, 379), (295, 404), (278, 363), (244, 341)],
            (92, 177, 112), None)
    polygon(d, [(365, 396), (409, 408), (433, 447), (421, 493), (445, 537),
                (423, 590), (405, 646), (379, 625), (385, 566), (354, 520),
                (344, 463)], (86, 171, 103), None)
    polygon(d, [(589, 241), (649, 221), (704, 239), (743, 272), (729, 301),
                (689, 312), (674, 348), (629, 340), (607, 306), (571, 291)],
            (102, 184, 112), None)
    polygon(d, [(568, 373), (625, 355), (672, 382), (711, 425), (693, 465),
                (662, 471), (646, 526), (614, 554), (589, 508), (557, 477),
                (533, 424)], (88, 175, 106), None)
    polygon(d, [(758, 570), (788, 588), (802, 622), (780, 646), (751, 626)],
            (106, 180, 112), None)
    # Cloud swirls sit above land and sea.
    for pts in [[(232, 482), (278, 469), (318, 480), (350, 469)],
                [(489, 264), (527, 251), (557, 263), (586, 252)],
                [(687, 527), (722, 511), (753, 520), (781, 506)],
                [(473, 686), (514, 671), (548, 681), (581, 668)],
                [(282, 687), (318, 671), (350, 680), (378, 665)]]:
        line(d, pts, (255, 255, 245), 8)
        line(d, [(x, y+8) for x, y in pts[1:]], (208, 239, 246), 3)
    # Arc streaks add a little dimensionality without gradients.
    line(d, [(198, 562), (232, 601), (272, 617)], (64, 161, 213), 5)
    line(d, [(643, 744), (690, 718), (716, 682)], (64, 161, 213), 5)


def draw_window(d):
    # Metallic outer housing and inner porthole surround.
    ellipse(d, (103, 101, 921, 919), (67, 87, 119), INK, 8)
    ellipse(d, (119, 117, 905, 903), (188, 202, 209), (222, 230, 224), 5)
    ellipse(d, (132, 130, 892, 890), (101, 123, 146), INK, 6)
    draw_earth(d)
    # Rim highlight and engraved inner edge.
    ellipse(d, (138, 136, 886, 884), None, (220, 231, 226), 5)
    for i in range(12):
        a = math.radians(i * 30 - 90)
        x, y = 512 + math.cos(a)*378, 510 + math.sin(a)*378
        ellipse(d, (x-12, y-12, x+12, y+12), (232, 190, 105), INK, 3)
        ellipse(d, (x-4, y-5, x+1, y), (255, 239, 178), None, 0)
    # Tiny planet sticker on the lower-right window rim.
    ellipse(d, (829, 753, 873, 797), (247, 216, 146), INK, 3)
    ellipse(d, (837, 755, 867, 786), (117, 181, 206), None, 0)
    line(d, [(833, 777), (869, 777)], (226, 126, 89), 4)


def draw_backpack(d):
    rounded(d, (350, 410, 442, 600), 25, (224, 231, 226), INK, 5)
    rounded(d, (364, 426, 431, 476), 15, (241, 147, 67), INK, 3)
    rounded(d, (364, 488, 431, 572), 16, (180, 201, 204), INK, 3)
    # Flexible hose from pack to helmet collar.
    line(d, [(386, 554), (347, 579), (333, 620), (358, 648), (388, 637)],
         (240, 166, 75), 13)
    line(d, [(386, 554), (347, 579), (333, 620), (358, 648), (388, 637)],
         (255, 220, 143), 4)


def draw_corgi(d):
    draw_backpack(d)
    # Suit silhouette, floating limbs and little boots.
    ellipse(d, (396, 600, 480, 691), (244, 238, 219), INK, 5)
    ellipse(d, (572, 606, 657, 694), (244, 238, 219), INK, 5)
    rounded(d, (384, 654, 472, 712), 20, (235, 129, 55), INK, 5)
    rounded(d, (565, 663, 655, 720), 20, (235, 129, 55), INK, 5)
    line(d, [(405, 699), (454, 699)], (255, 219, 154), 5)
    line(d, [(585, 706), (635, 706)], (255, 219, 154), 5)
    # Small waving arm and ramen-holding arm.
    ellipse(d, (350, 521, 421, 590), (244, 238, 219), INK, 5)
    ellipse(d, (632, 526, 707, 592), (244, 238, 219), INK, 5)
    rounded(d, (345, 558, 399, 598), 18, (235, 129, 55), INK, 4)
    rounded(d, (660, 552, 712, 592), 18, (235, 129, 55), INK, 4)
    # Main torso.
    rounded(d, (402, 468, 644, 679), 68, (250, 247, 231), INK, 6)
    rounded(d, (420, 487, 626, 515), 14, (234, 135, 56), INK, 3)
    # Collar ring below the bubble.
    ellipse(d, (397, 423, 650, 490), (194, 204, 204), INK, 5)
    ellipse(d, (415, 437, 632, 477), (255, 224, 160), INK, 3)
    # Chest control patch and mission emblem.
    rounded(d, (433, 541, 497, 586), 10, (184, 211, 214), INK, 3)
    for i, col in enumerate([(235, 121, 56), (246, 204, 100), (105, 175, 191)]):
        rounded(d, (441+i*16, 550, 452+i*16, 576), 4, col, None, 0)
    ellipse(d, (535, 548, 590, 603), (238, 164, 72), INK, 3)
    polygon(d, [(562, 557), (575, 579), (562, 593), (549, 579)], (91, 151, 174), INK, 2)
    rounded(d, (502, 616, 559, 639), 8, (255, 255, 246), (157, 174, 182), 2)
    # Face inside clear bubble; helmet glass is mostly transparent.
    ellipse(d, (388, 216, 658, 460), (244, 186, 133), INK, 5)
    # Ears, white inner fur and orange forehead blaze.
    polygon(d, [(406, 319), (410, 226), (474, 283), (475, 331)], (220, 120, 61), INK, 5)
    polygon(d, [(577, 282), (641, 225), (646, 324), (612, 339)], (220, 120, 61), INK, 5)
    polygon(d, [(421, 297), (420, 249), (455, 286)], (246, 184, 146), None, 0)
    polygon(d, [(600, 286), (636, 249), (635, 299)], (246, 184, 146), None, 0)
    ellipse(d, (414, 298, 633, 448), (255, 227, 188), None, 0)
    polygon(d, [(474, 278), (512, 257), (548, 276), (568, 334), (538, 359),
                (511, 343), (482, 359), (456, 334)], (224, 130, 66), None, 0)
    # Closed happy eyes, blush and muzzle.
    line(d, [(444, 363), (457, 371), (470, 363)], INK, 5)
    line(d, [(559, 363), (572, 371), (585, 363)], INK, 5)
    ellipse(d, (426, 378, 461, 395), (241, 145, 139), None, 0)
    ellipse(d, (570, 378, 605, 395), (241, 145, 139), None, 0)
    ellipse(d, (483, 369, 557, 416), (255, 246, 223), None, 0)
    ellipse(d, (501, 371, 539, 393), (44, 39, 52), None, 0)
    line(d, [(520, 392), (520, 403), (511, 407)], INK, 4)
    ellipse(d, (514, 401, 548, 426), (232, 101, 115), INK, 2)
    # Bubble reflection strokes and outer clear helmet.
    ellipse(d, (370, 199, 676, 476), None, (170, 221, 232), 8)
    line(d, [(406, 258), (425, 232), (453, 220)], (255, 255, 247), 8)
    line(d, [(606, 419), (633, 400)], (206, 239, 242), 5)
    # Tail nub peeks out behind the hip.
    ellipse(d, (633, 631, 670, 666), (228, 145, 81), INK, 4)


def draw_ramen(d):
    # Cup floats at lower left with a striped label and curled steam.
    polygon(d, [(187, 672), (349, 672), (331, 817), (209, 817)],
            (236, 236, 225), INK, 5)
    polygon(d, [(194, 690), (344, 690), (340, 727), (199, 727)],
            (204, 57, 66), INK, 2)
    polygon(d, [(199, 727), (340, 727), (336, 778), (205, 778)],
            (250, 244, 224), None, 0)
    rounded(d, (232, 739, 302, 770), 8, (236, 136, 61), INK, 3)
    line(d, [(240, 752), (292, 752)], (255, 241, 195), 4)
    ellipse(d, (179, 656, 357, 690), (255, 250, 230), INK, 5)
    ellipse(d, (195, 663, 343, 683), (205, 126, 61), INK, 3)
    # Steam and a few looping noodle strands.
    line(d, [(235, 646), (222, 626), (237, 609), (225, 588)], (255, 247, 220), 4)
    line(d, [(282, 645), (297, 627), (283, 610), (299, 590)], (255, 247, 220), 4)
    line(d, [(322, 647), (313, 632), (326, 619)], (255, 247, 220), 4)
    # Chopsticks extend from paw to cup; suspended noodle ribbons.
    line(d, [(682, 555), (596, 510), (517, 476), (455, 468)], (127, 70, 44), 6)
    line(d, [(686, 548), (600, 502), (520, 468), (457, 460)], (197, 119, 66), 5)
    line(d, [(460, 464), (425, 487), (398, 520), (370, 551), (344, 580)], (241, 194, 99), 5)
    line(d, [(468, 469), (438, 501), (410, 532), (379, 557), (347, 580)], (255, 219, 126), 5)
    line(d, [(451, 463), (430, 475), (422, 496), (434, 516), (425, 539), (400, 556)], (246, 201, 107), 4)
    # Droplets and toppings floating in microgravity.
    ellipse(d, (383, 592, 398, 611), (239, 184, 88), INK, 2)
    ellipse(d, (425, 570, 437, 585), (239, 184, 88), INK, 2)
    ellipse(d, (719, 625, 774, 680), (255, 246, 219), INK, 3)
    ellipse(d, (731, 631, 760, 660), (233, 146, 78), (255, 246, 219), 3)
    line(d, [(740, 646), (751, 637)], (255, 228, 173), 3)
    # Half egg with golden center.
    ellipse(d, (752, 520, 830, 579), (255, 250, 230), INK, 3)
    ellipse(d, (779, 530, 814, 564), (242, 190, 78), (222, 151, 60), 2)
    ellipse(d, (791, 540, 803, 552), (255, 224, 129), None, 0)
    # Floating spoon.
    line(d, [(772, 721), (837, 674)], (178, 195, 200), 8)
    ellipse(d, (826, 649, 860, 684), (218, 228, 222), INK, 3)
    line(d, [(834, 660), (851, 663)], (255, 255, 244), 3)


def main():
    image = Image.new("RGB", (W, W), NAVY)
    d = ImageDraw.Draw(image)
    draw_space(d)
    draw_window(d)
    draw_corgi(d)
    draw_ramen(d)
    # Finish with a few foreground twinkles around the porthole.
    for x, y in [(277, 119), (784, 135), (914, 508), (116, 579), (860, 884)]:
        line(d, [(x-7, y), (x+7, y)], (255, 235, 176), 3)
        line(d, [(x, y-7), (x, y+7)], (255, 235, 176), 3)
    image = image.resize((SIZE, SIZE), Image.Resampling.LANCZOS)
    os.makedirs("/output", exist_ok=True)
    image.save("/output/entry.png")


if __name__ == "__main__":
    main()
