from tkinter import *


points = []
step = 0
mode = ""


def lerp(a, b, t):
    return (a[0] + (b[0] - a[0]) * t,
            a[1] + (b[1] - a[1]) * t)


def draw(pts, color):
    if len(pts) > 1:
        c.create_line(pts, fill=color)
    for x, y in pts:
        c.create_oval(x-3, y-3, x+3, y+3, fill=color)


def bezier():
    if len(points) < 4:
        return

    t = float(et.get())
    segs = [points[i:i+4] for i in range(0, len(points)-3, 3)]

    for s in range(step):
        new = []
        for p0, p1, p2, p3 in segs:
            a = lerp(p0, p1, t)
            b = lerp(p1, p2, t)
            d = lerp(p2, p3, t)
            e = lerp(a, b, t)
            f = lerp(b, d, t)
            g = lerp(e, f, t)

            if s == step - 1:
                draw([a, b, d], "green")
                draw([e, f], "orange")
                draw([g], "blue")

            new.append([p0, a, e, g])
            new.append([g, f, d, p3])

        segs = new

    for seg in segs:
        draw(seg, "red")


def chaikin():
    line = points[:]

    for s in range(step):
        new = []
        for i in range(len(line) - 1):
            new.append(lerp(line[i], line[i+1], 0.75))
            new.append(lerp(line[i], line[i+1], 0.25))
        line = new

    draw(line, "red")


def factorial(n):
    f = 1
    for i in range(1, n + 1):
        f *= i
    return f


def bern(i, n, t):
    k = factorial(n) // (factorial(i) * factorial(n-i))
    return k * t**i * (1-t)**(n-i)


def project(x, y, z):
    return (400 + (x-y)*250,
            150 + (x+y)*130 - z*40)


def surface():
    z = [[float(v) for v in row.split()]
         for row in text.get("1.0", END).strip().split("\n")]

    n = len(z) - 1
    m = len(z[0]) - 1
    k = max(step, 1)
    grid = []

    for a in range(k + 1):
        u = a / k
        row = []

        for b in range(k + 1):
            v = b / k
            h = 0

            for i in range(n + 1):
                for j in range(m + 1):
                    h += z[i][j] * bern(i, n, u) * bern(j, m, v)

            row.append(project(u, v, h))

        grid.append(row)

    for row in grid + list(zip(*grid)):
        draw(row, "red")

    if show_old.get():
        old = []

        for i in range(n + 1):
            row = []
            for j in range(m + 1):
                row.append(project(i/n, j/m, z[i][j]))
            old.append(row)

        for row in old + list(zip(*old)):
            draw(row, "gray")


def redraw():
    c.delete("all")

    if show_old.get() and mode in ("bezier", "chaikin"):
        draw(points, "gray")

    if mode == "bezier":
        bezier()
    elif mode == "chaikin":
        chaikin()
    elif mode == "surface":
        surface()

    c.create_text(70, 20, text="Разбиений: " + str(step))


def set_mode(name):
    global mode, step
    mode = name
    step = 0
    redraw()


def next_step():
    global step
    step += 1
    redraw()


def click(event):
    points.append((event.x, event.y))
    redraw()


def clear():
    global step, mode
    points.clear()
    step = 0
    mode = ""
    c.delete("all")


root = Tk()
root.title("Лабораторная работа 6 вариант")

top = Frame(root)
top.pack()

Button(top, text="Безье", command=lambda: set_mode("bezier")).pack(side=LEFT)
Button(top, text="Чайкин", command=lambda: set_mode("chaikin")).pack(side=LEFT)
Button(top, text="Поверхность Безье", command=lambda: set_mode("surface")).pack(side=LEFT)
Button(top, text="Разбиение", command=next_step).pack(side=LEFT)
Button(top, text="Очистить", command=clear).pack(side=LEFT)

Label(top, text="t:").pack(side=LEFT)

et = Entry(top, width=5)
et.insert(0, "0.5")
et.pack(side=LEFT)

show_old = BooleanVar(value=True)
show_new = BooleanVar(value=True)

Checkbutton(top, text="Исходные точки",
            variable=show_old, command=redraw).pack(side=LEFT)

Checkbutton(top, text="Новые точки",
            variable=show_new, command=redraw).pack(side=LEFT)

Label(root, text="Высоты контрольных точек поверхности:").pack()

text = Text(root, width=30, height=5)
text.insert(END, "0 1 1 0\n1 4 4 1\n1 4 -2 1\n0 1 1 0")
text.pack()

c = Canvas(root, width=800, height=500, bg="white")
c.pack()

c.bind("<Button-1>", click)

root.mainloop()
