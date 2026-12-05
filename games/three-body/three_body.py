Web VPython 3.2

# ============================================================
#  三体問題：万有引力だけで動く3つの惑星
#  F = G m1 m2 / r^2 を3組すべてについて計算し、時間を少しずつ進める。
#  時間の進め方（積分法）は、シンプレクティック・オイラー法と速度ベルレ法から選べる。
#  単位は G = 1 の無次元（質量1・距離1・時間1）。
#
#  初期条件：
#    8の字   … Chenciner と Montgomery が2000年に証明した周期解。3つが同じ8の字をなぞる
#    正三角形 … ラグランジュの正三角形解。質量が等しいと不安定で、少しずつ崩れる
#    ランダム … 位置・速度・質量を乱数で決める。わずかな差で結果が大きく変わる（カオス）
# ============================================================

scene.title = "<b>三体問題：万有引力で動く3つの惑星</b>\n"
scene.width = 900
scene.height = 600
scene.background = vec(0.02, 0.02, 0.06)
scene.autoscale = False
scene.range = 1.6
scene.forward = vec(0, 0, -1)

G = 1
EPS2 = 1e-4        # 近づきすぎたときに力が無限大にならないためのごく小さな値（ソフトニング）
dt = 1 / 1200      # 1ステップの時間
BASE_STEPS = 20    # 速さ1のとき、1コマ（1/60秒）に進めるステップ数

colors = [vec(1, 0.6, 0.2), vec(0.3, 0.85, 1), vec(0.95, 0.4, 0.8)]
bodies = []
for n in range(3):
    b = sphere(pos=vec(0, 0, 0), radius=0.06, color=colors[n], emissive=True,
               make_trail=True, trail_radius=0.006, retain=900, interval=2)
    b.m = 1
    b.vel = vec(0, 0, 0)
    b.acc = vec(0, 0, 0)
    bodies.append(b)

com = sphere(pos=vec(0, 0, 0), radius=0.025, color=color.white, opacity=0.6)  # 重心

# ---------- 物理 ----------
def compute_acc():
    for b in bodies:
        b.acc = vec(0, 0, 0)
    for i in range(3):
        for j in range(i + 1, 3):
            r = bodies[j].pos - bodies[i].pos
            d2 = dot(r, r) + EPS2
            f = G * r / (d2 * sqrt(d2))
            bodies[i].acc += bodies[j].m * f
            bodies[j].acc -= bodies[i].m * f

def min_distance():
    rmin = 1e9
    for i in range(3):
        for j in range(i + 1, 3):
            d = mag(bodies[j].pos - bodies[i].pos)
            if d < rmin:
                rmin = d
    return rmin

def step_symplectic_euler(h):
    # シンプレクティック・オイラー法：今の力で速度を進める → 新しい速度で位置を進める
    # （ふつうのオイラー法は古い速度で位置を進めるので、エネルギーがどんどんずれていく）
    for b in bodies:
        b.vel += b.acc * h
        b.pos += b.vel * h
    compute_acc()

def step_verlet(h):
    # 速度ベルレ法：半分だけ速度を進める → 位置を進める → 新しい力で残り半分
    for b in bodies:
        b.vel += b.acc * (h / 2)
        b.pos += b.vel * h
    compute_acc()
    for b in bodies:
        b.vel += b.acc * (h / 2)

def advance(duration):
    # 惑星どうしが近いほど1ステップを細かくする（大接近でも計算が崩れないように）
    elapsed = 0
    count = 0
    while elapsed < duration and count < 3000:
        # 距離0.6より近づいたら刻みを細かくする（8の字はほぼ近づかないので、刻みは一定のまま）
        r = min_distance() / 0.6
        h = dt
        if r < 1:
            h = dt * max(r * r, 0.0005)
        if h > duration - elapsed:
            h = duration - elapsed
        if method == "シンプレクティック・オイラー法":
            step_symplectic_euler(h)
        else:
            step_verlet(h)
        elapsed += h
        count += 1
    return elapsed

def energy():
    ke = 0
    pe = 0
    for b in bodies:
        ke += 0.5 * b.m * dot(b.vel, b.vel)
    for i in range(3):
        for j in range(i + 1, 3):
            r = bodies[j].pos - bodies[i].pos
            pe -= G * bodies[i].m * bodies[j].m / sqrt(dot(r, r) + EPS2)
    return ke + pe

def center_of_mass():
    total = 0
    p = vec(0, 0, 0)
    for b in bodies:
        total += b.m
        p += b.m * b.pos
    return p / total

# ---------- 初期条件 ----------
init_state = []   # [質量, 位置, 速度] ×3。リセットで同じ状態に戻すために覚えておく

def set_state(state):
    global E0, t
    total = 0
    pcom = vec(0, 0, 0)
    vcom = vec(0, 0, 0)
    for n in range(3):
        total += state[n][0]
        pcom += state[n][0] * state[n][1]
        vcom += state[n][0] * state[n][2]
    pcom = pcom / total
    vcom = vcom / total
    for n in range(3):
        b = bodies[n]
        b.m = state[n][0]
        b.pos = state[n][1] - pcom     # 重心が原点で止まって見えるようにずらす
        b.vel = state[n][2] - vcom
        b.radius = 0.06 * pow(b.m, 1 / 3)
        b.clear_trail()
    compute_acc()
    E0 = energy()
    t = 0

def preset_figure8():
    x1 = vec(-0.97000436, 0.24308753, 0)
    v3 = vec(-0.93240737, -0.86473146, 0)
    return [[1, x1, -v3 / 2], [1, -x1, -v3 / 2], [1, vec(0, 0, 0), v3]]

def preset_triangle():
    L = 1.2                     # 一辺の長さ
    r = L / sqrt(3)             # 重心からの距離
    v = sqrt(G * 1 / L)         # 円運動に必要な速さ（等質量のとき）
    s = []
    for n in range(3):
        a = 2 * pi * n / 3 + pi / 2
        pos = vec(r * cos(a), r * sin(a), 0)
        vel = vec(-v * sin(a), v * cos(a), 0)
        s.append([1, pos, vel])
    return s

def preset_random():
    s = []
    while len(s) < 3:
        pos = vec(2 * random() - 1, 2 * random() - 1, 0)
        ok = True
        for q in s:
            if mag(pos - q[1]) < 0.5:
                ok = False
        if ok:
            m = 0.5 + random()
            vel = vec(0.8 * random() - 0.4, 0.8 * random() - 0.4, 0)
            s.append([m, pos, vel])
    # 重心の動きを除き、運動エネルギーが位置エネルギーの大きさの3割になるよう速さをそろえる
    total = 0
    vcom = vec(0, 0, 0)
    for q in s:
        total += q[0]
        vcom += q[0] * q[2]
    vcom = vcom / total
    ke = 0
    pe = 0
    for i in range(3):
        s[i][2] = s[i][2] - vcom
        ke += 0.5 * s[i][0] * dot(s[i][2], s[i][2])
        for j in range(i + 1, 3):
            pe += G * s[i][0] * s[j][0] / mag(s[j][1] - s[i][1])
    k = sqrt(0.3 * pe / ke)
    for q in s:
        q[2] = q[2] * k
    return s

def load(name):
    global init_state
    if name == "8の字":
        init_state = preset_figure8()
    elif name == "正三角形":
        init_state = preset_triangle()
    else:
        init_state = preset_random()
    set_state(init_state)

# ---------- 操作パネル ----------
running = True
speed = 1
current = "8の字"
method = "シンプレクティック・オイラー法"
E0 = 0
t = 0

def on_menu(m):
    global current
    current = m.selected
    load(current)

def on_pause(btn):
    global running
    running = not running
    if running:
        btn.text = "一時停止"
    else:
        btn.text = "再開"

def on_reset(btn):
    set_state(init_state)

def on_new_random(btn):
    global current
    current = "ランダム"
    preset_menu.selected = "ランダム"
    load(current)

def on_speed(s):
    global speed
    speed = s.value
    speed_text.text = "速さ ×" + str(s.value)

def on_method(m):
    global method
    method = m.selected
    set_state(init_state)   # 同じ初期条件からやり直して比べられるようにする

def on_trail(c):
    for b in bodies:
        b.clear_trail()
        b.make_trail = c.checked

scene.append_to_caption("\n初期条件 ")
preset_menu = menu(choices=["8の字", "正三角形", "ランダム"], selected="8の字", bind=on_menu)
scene.append_to_caption("  ")
button(text="一時停止", bind=on_pause)
scene.append_to_caption(" ")
button(text="リセット", bind=on_reset)
scene.append_to_caption(" ")
button(text="新しいランダム", bind=on_new_random)
scene.append_to_caption("  ")
checkbox(text="軌跡", checked=True, bind=on_trail)
scene.append_to_caption("\n\n積分法 ")
menu(choices=["シンプレクティック・オイラー法", "速度ベルレ法"], selected="シンプレクティック・オイラー法", bind=on_method)
scene.append_to_caption("\n\n")
slider(min=0.25, max=4, step=0.25, value=1, length=260, bind=on_speed)
speed_text = wtext(text="速さ ×1")
scene.append_to_caption("\n\n")
info = wtext(text="")
scene.append_to_caption("\n\n積分法を切り替えると、同じ初期条件からやり直す。シンプレクティック・オイラー法は1次の方法なので、大接近のときにエネルギーがずれやすい。"
                        + "\n白い小さな点は重心。外から力が働かないので、重心はずっと動かない。"
                        + "\nランダムでは、1つがはじき飛ばされて2つだけが組になることも多い（三体問題でよく起きる）。"
                        + "\nマウスのホイールで拡大・縮小、右ドラッグで視点を回せる。")

load(current)

# ---------- メインループ ----------
frame = 0
while True:
    rate(60)
    frame += 1
    if running:
        t += advance(speed * BASE_STEPS * dt)
    com.pos = center_of_mass()
    if frame % 10 == 0:
        E = energy()
        err = abs((E - E0) / E0) * 100
        info.text = ("時間 t = " + "{:.2f}".format(t)
                     + "　　全エネルギー E = " + "{:.5f}".format(E)
                     + "（はじめとの差 " + "{:.4f}".format(err) + " %）")
