
import os
import sys
import subprocess

# Automatically install pygame if missing
try:
    import pygame
except ImportError:
    subprocess.check_call([
        sys.executable, "-m", "pip", "install", "pygame"
    ])
    import pygame

import math

pygame.init()

WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Lewis Lab - Chemistry Game")
clock = pygame.time.Clock()

BG = (22, 25, 35)
PANEL = (35, 40, 55)
WHITE = (240, 240, 245)
BLUE = (75, 145, 230)
GREEN = (65, 200, 125)
RED = (230, 80, 80)
YELLOW = (245, 195, 70)
GRAY = (120, 130, 150)

font = pygame.font.SysFont("arial", 22)
big_font = pygame.font.SysFont("arial", 34, bold=True)
small_font = pygame.font.SysFont("arial", 17)

levels = [
    {"name": "Water", "formula": "H2O",
     "atoms": {"H": 2, "O": 1}, "bonds": [1, 1]},
    {"name": "Carbon Dioxide", "formula": "CO2",
     "atoms": {"C": 1, "O": 2}, "bonds": [2, 2]},
    {"name": "Ammonia", "formula": "NH3",
     "atoms": {"N": 1, "H": 3}, "bonds": [1, 1, 1]},
    {"name": "Methane", "formula": "CH4",
     "atoms": {"C": 1, "H": 4}, "bonds": [1, 1, 1, 1]}
]

valence = {"H": 1, "C": 4, "N": 3, "O": 2}
colors = {
    "H": WHITE,
    "C": (90, 100, 115),
    "N": BLUE,
    "O": RED
}

level_index = 0
atoms = []
bonds = []
selected_atom = None
selected_element = None
bond_order = 1
message = "Choose an atom to begin!"
completed = False
score = 0


def draw_text(text, x, y, color=WHITE, f=font):
    image = f.render(str(text), True, color)
    screen.blit(image, (x, y))


def button(text, x, y, w, h, color):
    pygame.draw.rect(screen, color, (x, y, w, h), border_radius=8)
    label = font.render(text, True, WHITE)
    screen.blit(label, (
        x + (w-label.get_width())//2,
        y + (h-label.get_height())//2
    ))


def reset():
    global atoms, bonds, selected_atom, completed, message
    atoms = []
    bonds = []
    selected_atom = None
    completed = False
    message = "Choose an atom to begin!"


def atom_at(pos):
    for i, atom in enumerate(atoms):
        if math.hypot(atom["x"]-pos[0],
                      atom["y"]-pos[1]) < 28:
            return i
    return None


def draw_atom(atom, index):
    x, y = atom["x"], atom["y"]
    element = atom["element"]

    pygame.draw.circle(screen, colors[element], (x, y), 25)

    if index == selected_atom:
        pygame.draw.circle(screen, YELLOW, (x, y), 30, 3)

    label = big_font.render(element, True, BG)
    screen.blit(label, (
        x-label.get_width()//2,
        y-label.get_height()//2
    ))

    bonded = sum(
        b["order"] for b in bonds
        if index in (b["a"], b["b"])
    )

    if element in ("O", "N"):
        pairs = max(0, (valence[element]-bonded)//2)
        for p in range(pairs):
            angle = p * 2 * math.pi / max(pairs, 1)
            dx = math.cos(angle)*38
            dy = math.sin(angle)*38
            pygame.draw.circle(
                screen, YELLOW,
                (int(x+dx), int(y+dy)), 3
            )
            pygame.draw.circle(
                screen, YELLOW,
                (int(x+dx+7), int(y+dy)), 3
            )


def draw_bond(b):
    a = atoms[b["a"]]
    c = atoms[b["b"]]

    x1, y1 = a["x"], a["y"]
    x2, y2 = c["x"], c["y"]

    dx, dy = x2-x1, y2-y1
    length = math.hypot(dx, dy)

    if length == 0:
        return

    px, py = -dy/length*5, dx/length*5

    for i in range(b["order"]):
        offset = i-(b["order"]-1)/2
        pygame.draw.line(
            screen, WHITE,
            (x1+px*offset, y1+py*offset),
            (x2+px*offset, y2+py*offset), 3
        )


def check():
    level = levels[level_index]

    counts = {}
    for atom in atoms:
        e = atom["element"]
        counts[e] = counts.get(e, 0)+1

    if counts != level["atoms"]:
        return False, "Incorrect number of atoms!"

    if len(bonds) != len(level["bonds"]):
        return False, "Incorrect number of bonds!"

    orders = sorted(b["order"] for b in bonds)
    if orders != sorted(level["bonds"]):
        return False, "Incorrect bond types!"

    for i, atom in enumerate(atoms):
        total = sum(
            b["order"] for b in bonds
            if i in (b["a"], b["b"])
        )
        if total != valence[atom["element"]]:
            return False, atom["element"] + " has incorrect bonding!"

    visited = set()

    def visit(i):
        if i in visited:
            return
        visited.add(i)
        for b in bonds:
            if b["a"] == i:
                visit(b["b"])
            elif b["b"] == i:
                visit(b["a"])

    if atoms:
        visit(0)

    if len(visited) != len(atoms):
        return False, "Connect every atom!"

    return True, "Excellent! Molecule completed!"


running = True

while running:
    screen.fill(BG)
    level = levels[level_index]

    draw_text("LEWIS LAB", 30, 20, YELLOW, big_font)
    draw_text("LEVEL " + str(level_index+1) + "/4", 820, 28)

    pygame.draw.rect(screen, PANEL, (25, 85, 950, 110),
                     border_radius=12)

    draw_text("TARGET MOLECULE", 45, 100, YELLOW, small_font)
    draw_text(level["name"], 45, 125, WHITE, big_font)
    draw_text("Formula: "+level["formula"], 450, 135)

    pygame.draw.rect(screen, PANEL, (25, 215, 950, 340),
                     border_radius=12)

    draw_text("MOLECULE WORKSPACE", 45, 225, GRAY, small_font)

    for b in bonds:
        draw_bond(b)

    for i, atom in enumerate(atoms):
        draw_atom(atom, i)

    draw_text("ATOMS", 35, 575, YELLOW)

    for i, element in enumerate(["C", "H", "O", "N"]):
        x = 145+i*90
        pygame.draw.circle(screen, colors[element], (x, 595), 22)

        if selected_element == element:
            pygame.draw.circle(screen, YELLOW, (x, 595), 27, 3)

        label = font.render(element, True, BG)
        screen.blit(label, (
            x-label.get_width()//2,
            595-label.get_height()//2
        ))

    draw_text("BONDS", 520, 575, YELLOW)

    for i in range(1, 4):
        x = 610+(i-1)*65
        button(str(i)+"x", x, 575, 55, 40,
               BLUE if bond_order == i else GRAY)

    button("CHECK MOLECULE", 35, 635, 240, 45, GREEN)
    button("CLEAR", 300, 635, 120, 45, RED)

    if completed:
        button("NEXT LEVEL", 445, 635, 190, 45, BLUE)

    draw_text(message, 35, 530, YELLOW, small_font)
    draw_text("SCORE: "+str(score), 820, 530, YELLOW)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos

            if completed and 445 <= x <= 635 and 635 <= y <= 680:
                if level_index < 3:
                    level_index += 1
                    reset()
                else:
                    level_index = 0
                    score = 0
                    reset()
                    message = "You completed all four molecules!"

            elif 35 <= x <= 275 and 635 <= y <= 680:
                if not completed:
                    valid, result = check()
                    message = result
                    if valid:
                        completed = True
                        score += 100

            elif 300 <= x <= 420 and 635 <= y <= 680:
                reset()

            elif 575 <= y <= 620 and 610 <= x <= 795:
                bond_order = min(3, (x-610)//65+1)

            elif 570 <= y <= 620 and 100 <= x <= 480:
                for i, e in enumerate(["C", "H", "O", "N"]):
                    if abs(x-(145+i*90)) < 27:
                        selected_element = e
                        selected_atom = None

            elif 245 <= y <= 545 and 35 <= x <= 960:
                clicked = atom_at(event.pos)

                if event.button == 3 and clicked is not None:
                    atoms.pop(clicked)
                    bonds = [
                        {
                            "a": b["a"]-(b["a"] > clicked),
                            "b": b["b"]-(b["b"] > clicked),
                            "order": b["order"]
                        }
                        for b in bonds
                        if clicked not in (b["a"], b["b"])
                    ]
                    selected_atom = None

                elif selected_element and clicked is None:
                    atoms.append({
                        "element": selected_element,
                        "x": x,
                        "y": y
                    })

                elif clicked is not None:
                    if selected_atom is None:
                        selected_atom = clicked
                    elif clicked != selected_atom:
                        exists = any(
                            {b["a"], b["b"]} ==
                            {selected_atom, clicked}
                            for b in bonds
                        )

                        if not exists:
                            bonds.append({
                                "a": selected_atom,
                                "b": clicked,
                                "order": bond_order
                            })

                        selected_atom = None

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
