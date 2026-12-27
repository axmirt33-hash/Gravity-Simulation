import asyncio
import math
import random
import pygame

clock = pygame.time.Clock()
G = 800
density = 0.0020969306
pi = 3.14159
lefttime = 0
xf, xi, yf, yi = 0, 0, 0, 0
countofloops = 1
lefttouch = False
pause = False
showvelocityvectors = False
showtrail = True
showhelp = True

pygame.init()
pygame.display.set_caption("Gravity Sandbox")
font = pygame.font.Font(None, 30)
big = pygame.font.Font(None, 110)

screen = pygame.display.set_mode((1980, 1080))
trail = pygame.Surface(screen.get_size()).convert()
trail.fill((0, 0, 0))
stars = pygame.Surface(screen.get_size()).convert()
stars.fill((5, 7, 18))
for _ in range(350):
    shade = random.randint(60, 200)
    pygame.draw.circle(
        stars,
        (shade, shade, shade),
        (random.randrange(1980), random.randrange(1080)),
        random.choice([1, 1, 1, 2]),
    )


def draw_arrow(surface, color, start, end, width=3, head_size=10):
    pygame.draw.line(surface, color, start, end, width)
    angle = math.atan2(end[1] - start[1], end[0] - start[0])
    p1 = (
        end[0] - head_size * math.cos(angle - math.pi / 6),
        end[1] - head_size * math.sin(angle - math.pi / 6),
    )
    p2 = (
        end[0] - head_size * math.cos(angle + math.pi / 6),
        end[1] - head_size * math.sin(angle + math.pi / 6),
    )
    pygame.draw.polygon(surface, color, [end, p1, p2])


class objects:
    def __init__(self, x, y, r, m, vx, vy, ax, ay):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.ax = ax
        self.ay = ay
        self.r = r
        self.m = m
        self.color = random.choice([
            (255, 180, 80),
            (90, 200, 255),
            (255, 110, 160),
            (140, 255, 170),
            (190, 140, 255),
        ])
        self.glow = None
        self.glowr = 0

    def show(self):
        r = max(int(self.r), 2)
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), r)

    def update(self):
        fnetxcomp = 0
        fnetycomp = 0

        for obj in objectlist:
            if obj is not self:
                dx = obj.x - self.x
                dy = obj.y - self.y
                dist = (dx**2 + dy**2) ** 0.5
                if dist == 0:
                    continue

                r_eff = max(dist, self.r + obj.r)
                fmag = G * (self.m * obj.m) * dist / r_eff**3
                theta = math.atan2(dy, dx)

                fnetxcomp += fmag * math.cos(theta)
                fnetycomp += fmag * math.sin(theta)

        self.ax = fnetxcomp / self.m
        self.ay = fnetycomp / self.m


objectlist = []


def collide():
    i = 0
    while i < len(objectlist):
        j = i + 1
        while j < len(objectlist):
            a, b = objectlist[i], objectlist[j]
            dx, dy = b.x - a.x, b.y - a.y
            d = math.hypot(dx, dy)

            if d < a.r + b.r:
                M = a.m + b.m
                speed = math.hypot(b.vx - a.vx, b.vy - a.vy)
                escape = math.sqrt(2 * G * M / (a.r + b.r))

                if speed < 1.5 * escape:
                    a.x = (a.x * a.m + b.x * b.m) / M
                    a.y = (a.y * a.m + b.y * b.m) / M
                    a.vx = (a.vx * a.m + b.vx * b.m) / M
                    a.vy = (a.vy * a.m + b.vy * b.m) / M
                    if b.m > a.m:
                        a.color = b.color
                    a.glow = None
                    a.r = (a.r**3 + b.r**3) ** (1 / 3)
                    a.m = M
                    objectlist.pop(j)
                    continue

                if d > 0:
                    nx, ny = dx / d, dy / d
                else:
                    nx, ny = 1, 0

                vn = (b.vx - a.vx) * nx + (b.vy - a.vy) * ny
                if vn < 0:
                    e = 0.3
                    J = -(1 + e) * vn / (1 / a.m + 1 / b.m)
                    a.vx -= J * nx / a.m
                    a.vy -= J * ny / a.m
                    b.vx += J * nx / b.m
                    b.vy += J * ny / b.m

                overlap = a.r + b.r - d
                a.x -= nx * overlap * b.m / M
                a.y -= ny * overlap * b.m / M
                b.x += nx * overlap * a.m / M
                b.y += ny * overlap * a.m / M
            j += 1
        i += 1


def ball(x, y, r, vx, vy):
    mass = density * (4 * pi * (r**3)) / 3
    objectlist.append(objects(x, y, r, mass, vx, vy, 0, 0))


def orbiter(dist, angle, r):
    sun = objectlist[0]
    v = math.sqrt(G * sun.m / dist)
    ball(
        sun.x + dist * math.cos(angle),
        sun.y + dist * math.sin(angle),
        r,
        -v * math.sin(angle),
        v * math.cos(angle),
    )


def loadscene(name):
    objectlist.clear()
    trail.fill((0, 0, 0))
    if name == "Solar system":
        ball(990, 540, 80, 0, 0)
        for dist, r in [(160, 7), (250, 11), (360, 9), (480, 15)]:
            orbiter(dist, random.uniform(0, 2 * pi), r)
    if name == "Binary stars":
        m = density * (4 * pi * (40**3)) / 3
        v = math.sqrt(G * m / 600)
        ball(840, 540, 40, 0, -v)
        ball(1140, 540, 40, 0, v)
    if name == "Swarm":
        ball(990, 540, 70, 0, 0)
        for _ in range(30):
            orbiter(
                random.uniform(150, 500),
                random.uniform(0, 2 * pi),
                random.uniform(3, 6),
            )


async def main():
    global lefttime, xf, xi, yf, yi, countofloops, lefttouch, pause
    global showvelocityvectors, showtrail, showhelp

    running = True
    grabbed = None
    selected = 0
    presets = {}
    typing = False
    text = ""
    answers = []
    questions = ["Size (radius)", "Velocity x (+ is right)", "Velocity y (+ is down)"]
    inmenu = True
    speed = 1
    menubuttons = ["Sandbox", "Solar system", "Binary stars", "Swarm", "Quit"]

    while running:
        await asyncio.sleep(0)

        dtactual = clock.tick(60) / 1000
        dt = 0 if pause else dtactual

        if inmenu:
            screen.blit(stars, (0, 0))
            title = big.render("GRAVITY SANDBOX", True, (255, 255, 255))
            screen.blit(title, title.get_rect(center=(990, 220)))
            mouse = pygame.mouse.get_pos()
            rects = []
            for i, name in enumerate(menubuttons):
                rect = pygame.Rect(830, 340 + i * 90, 320, 70)
                rects.append(rect)
                color = (80, 60, 140) if rect.collidepoint(mouse) else (30, 34, 60)
                pygame.draw.rect(screen, color, rect, border_radius=14)
                label = font.render(name, True, (255, 255, 255))
                screen.blit(label, label.get_rect(center=rect.center))
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    for rect, name in zip(rects, menubuttons):
                        if rect.collidepoint(event.pos):
                            if name == "Quit":
                                running = False
                            else:
                                loadscene(name)
                                inmenu = False
                                pause = False
                                speed = 1
            pygame.display.flip()
            await asyncio.sleep(0)
            continue

        dt = dt * speed
        screen.fill((0, 0, 0))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if typing:
                    if event.key == pygame.K_ESCAPE:
                        typing = False
                    elif event.key == pygame.K_BACKSPACE:
                        text = text[:-1]
                    elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                        try:
                            answers.append(float(text))
                            text = ""
                        except ValueError:
                            text = ""
                        if len(answers) == 3:
                            selected = len(presets) % 9 + 1
                            presets[selected] = {
                                "r": max(answers[0], 3),
                                "vx": answers[1],
                                "vy": answers[2],
                            }
                            typing = False
                    elif event.unicode and event.unicode in "0123456789.-":
                        text += event.unicode

                elif event.key == pygame.K_SPACE:
                    pause = not pause

                elif event.key == pygame.K_n:
                    typing = True
                    text = ""
                    answers = []

                elif event.key == pygame.K_ESCAPE:
                    inmenu = True
                    lefttouch = False
                    lefttime = 0
                    grabbed = None

                elif event.key == pygame.K_RIGHTBRACKET:
                    speed = min(speed * 2, 4)

                elif event.key == pygame.K_LEFTBRACKET:
                    speed = max(speed / 2, 0.25)

                elif event.key == pygame.K_h:
                    showhelp = not showhelp

                elif event.key == pygame.K_c:
                    objectlist.clear()
                    trail.fill((0, 0, 0))

                elif event.key == pygame.K_BACKSPACE:
                    if objectlist:
                        objectlist.pop()

                elif event.key == pygame.K_0:
                    selected = 0

                elif pygame.K_1 <= event.key <= pygame.K_9:
                    if event.key - pygame.K_0 in presets:
                        selected = event.key - pygame.K_0

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1 and not typing:
                    xclick, yclick = event.pos
                    if 40 < xclick < 258 and 40 < yclick < 62:
                        showvelocityvectors = not showvelocityvectors

                    elif 40 < xclick < 258 and 70 < yclick < 92:
                        showtrail = not showtrail

                    else:
                        if pause:
                            for obj in objectlist:
                                ontip = math.hypot(xclick - obj.x - obj.vx, yclick - obj.y - obj.vy) < 15
                                onball = math.hypot(xclick - obj.x, yclick - obj.y) <= obj.r
                                if ontip or onball:
                                    grabbed = obj
                                    break

                        if not grabbed:
                            if selected != 0:
                                p = presets[selected]
                                mass = density * (4 * pi * (p["r"] ** 3)) / 3
                                objectlist.append(
                                    objects(xclick, yclick, p["r"], mass, p["vx"], p["vy"], 0, 0)
                                )
                            else:
                                lefttouch = True
                        xi, yi = event.pos
                        lefttime = 0

            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    grabbed = None

                if event.button == 1 and lefttouch:
                    lefttouch = False
                    xf, yf = event.pos
                    vx, vy = xf - xi, yf - yi
                    radius = max(lefttime * 100, 3)
                    mass = density * (4 * pi * (radius**3)) / 3
                    objectlist.append(objects(xi, yi, radius, mass, vx, vy, 0, 0))
                    lefttime = 0

        if lefttouch:
            lefttime += dtactual

        if grabbed:
            mx, my = pygame.mouse.get_pos()
            grabbed.vx, grabbed.vy = mx - grabbed.x, my - grabbed.y

        if not pause:
            trail.fill((1, 1, 1), special_flags=pygame.BLEND_RGB_SUB)
        screen.blit(stars, (0, 0))
        screen.blit(trail, (0, 0), special_flags=pygame.BLEND_RGB_ADD)

        steps = 4
        h = dt / steps
        for _ in range(steps):
            for obj in objectlist:
                obj.update()

            for obj in objectlist:
                start = (obj.x, obj.y)
                obj.vx += obj.ax * h
                obj.vy += obj.ay * h
                obj.x += obj.vx * h
                obj.y += obj.vy * h

                if showtrail and not pause:
                    pygame.draw.line(trail, obj.color, start, (obj.x, obj.y), 2)

            if not pause:
                collide()

        for obj in objectlist:
            obj.show()

        if lefttouch:
            pygame.draw.circle(screen, (255, 255, 255), (xi, yi), max(int(lefttime * 100), 3), 1)
            draw_arrow(screen, (255, 255, 0), (xi, yi), pygame.mouse.get_pos())

        x, y = pygame.mouse.get_pos()
        buttons = [(30, "Velocity arrows", showvelocityvectors), (68, "Trails", showtrail)]
        for top, name, on in buttons:
            back = (80, 60, 140) if (40 < x < 258 and top + 10 < y < top + 32) else (30, 34, 60)
            pygame.draw.rect(screen, back, (30, top, 240, 30), border_radius=8)
            state = "ON" if on else "OFF"
            screen.blit(font.render(name + ": " + state, True, (255, 255, 255)), (40, top + 6))

        if showhelp:
            lines = [
                "Hold + drag + let go: make and throw a ball",
                "N: new preset    1-9: use preset    0: free mode",
                "Space: pause (then drag balls to aim them)",
                "Backspace: undo ball    C: clear all    H: hide help",
                "[ and ]: slower / faster    Esc: main menu",
            ]
            for i, line in enumerate(lines):
                screen.blit(font.render(line, True, (170, 180, 210)), (40, 150 + i * 28))

        if pause:
            screen.blit(font.render("PAUSED", True, (255, 220, 90)), (300, 36))

        if selected != 0 and not typing:
            p = presets[selected]
            pygame.draw.circle(screen, (150, 150, 150), (x, y), int(p["r"]), 1)
            draw_arrow(screen, (255, 255, 0), (x, y), (x + p["vx"], y + p["vy"]))

        if showvelocityvectors or pause:
            for obj in objectlist:
                draw_arrow(screen, (255, 255, 255), (obj.x, obj.y), (obj.x + obj.vx, obj.y + obj.vy))

        if typing:
            label = questions[len(answers)] + ": " + text + "_   (Enter to confirm, Esc to cancel)"
        elif selected == 0:
            label = "Free mode (N = new preset, 1-9 = use preset)"
        else:
            p = presets[selected]
            label = "Preset %d: size %g, velocity (%g, %g)  (click to spawn, 0 = free)" % (
                selected, p["r"], p["vx"], p["vy"]
            )
        screen.blit(font.render(label, True, (255, 255, 255)), (40, 110))

        info = "Balls: %d    Speed: %gx" % (len(objectlist), speed)
        screen.blit(font.render(info, True, (170, 180, 210)), (420, 36))

        pygame.display.flip()
        await asyncio.sleep(0)
        countofloops += 1

    pygame.quit()


asyncio.run(main())
