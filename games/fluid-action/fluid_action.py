Web VPython 3.2

# ============================================================
#  流体アクション「かぜの精」
#  水槽の中の「かぜの精」になって、水流で敵を電撃フェンスへ押し流す。
#  流体は Jos Stam の Stable Fluids（移流＋圧力投影）で毎フレーム計算する。
#
#  操作：
#    矢印キー / WASD … 移動（動くと後ろに水流ができる）
#    スペース       … ジェット噴射（向いている方向へ強い水流。エネルギーを使う）
#    X / Shift      … バースト（周りへ放射状の水流。エネルギー40）
#    R              … タイトルへ戻る
#  ルール：
#    赤い敵は壁（電撃フェンス）に触れると消える。体当たりされるとHPが減る。
# ============================================================

# ---------- 画面 ----------
W = 42            # 横のマス数
H = 28            # 縦のマス数
NX = W + 2        # 周りに壁用の1マスずつを足した幅
NY = H + 2
N = NX * NY
OX = (W + 1) / 2  # マス番号 → 画面座標 のずれ
OY = (H + 1) / 2

scene.title = "<b>流体アクション「かぜの精」</b>"
scene.width = 960
scene.height = 680
scene.background = vec(0.02, 0.02, 0.05)
scene.userspin = False
scene.userzoom = False
scene.userpan = False
scene.autoscale = False
scene.center = vec(0, 0.6, 0)
scene.range = H / 2 + 2

dt = 1 / 60
FDT = 2 / 60      # 流体は2コマに1回、2コマぶん進める（Web VPythonの計算が重いため）
ITER = 10         # 圧力を求める反復回数（多いほど水らしくなるが重い）

# ---------- 流体の場 ----------
def zeros():
    a = []
    for k in range(N):
        a.append(0.0)
    return a

u = zeros()    # 横向きの流速（マス/秒）
v = zeros()    # 縦向きの流速
u0 = zeros()
v0 = zeros()
dye = zeros()  # 青い染料（自分の水流）
dye0 = zeros()
red = zeros()  # 赤い染料（敵の水流・撃破エフェクト）
red0 = zeros()
p = zeros()
div = zeros()

def set_bnd(b, x):
    # 壁の外側のマスに値を写す。b=1は横の壁で横速度を反転、b=2は縦の壁で縦速度を反転
    for i in range(1, W + 1):
        if b == 2:
            x[i] = -x[i + NX]
            x[i + (H + 1) * NX] = -x[i + H * NX]
        else:
            x[i] = x[i + NX]
            x[i + (H + 1) * NX] = x[i + H * NX]
    for j in range(1, H + 1):
        if b == 1:
            x[j * NX] = -x[1 + j * NX]
            x[W + 1 + j * NX] = -x[W + j * NX]
        else:
            x[j * NX] = x[1 + j * NX]
            x[W + 1 + j * NX] = x[W + j * NX]
    x[0] = 0.5 * (x[1] + x[NX])
    x[(H + 1) * NX] = 0.5 * (x[1 + (H + 1) * NX] + x[H * NX])
    x[W + 1] = 0.5 * (x[W] + x[W + 1 + NX])
    x[W + 1 + (H + 1) * NX] = 0.5 * (x[W + (H + 1) * NX] + x[W + 1 + H * NX])

def advect(b, dst, src, uu, vv):
    # 移流：各マスの「少し前にいた場所」の値を拾ってくる（セミラグランジュ法）
    for j in range(1, H + 1):
        for i in range(1, W + 1):
            k = i + j * NX
            x = i - FDT * uu[k]
            y = j - FDT * vv[k]
            if x < 0.5:
                x = 0.5
            if x > W + 0.5:
                x = W + 0.5
            if y < 0.5:
                y = 0.5
            if y > H + 0.5:
                y = H + 0.5
            i0 = int(x)
            j0 = int(y)
            s1 = x - i0
            s0 = 1 - s1
            t1 = y - j0
            t0 = 1 - t1
            k0 = i0 + j0 * NX
            dst[k] = (s0 * (t0 * src[k0] + t1 * src[k0 + NX])
                      + s1 * (t0 * src[k0 + 1] + t1 * src[k0 + 1 + NX]))
    set_bnd(b, dst)

def project(uu, vv):
    # 圧力投影：水は縮まないので、湧き出し・吸い込みを打ち消す
    for j in range(1, H + 1):
        for i in range(1, W + 1):
            k = i + j * NX
            div[k] = -0.5 * (uu[k + 1] - uu[k - 1] + vv[k + NX] - vv[k - NX])
            p[k] = 0
    set_bnd(0, div)
    set_bnd(0, p)
    for it in range(ITER):
        for j in range(1, H + 1):
            for i in range(1, W + 1):
                k = i + j * NX
                p[k] = (div[k] + p[k - 1] + p[k + 1] + p[k - NX] + p[k + NX]) * 0.25
        set_bnd(0, p)
    for j in range(1, H + 1):
        for i in range(1, W + 1):
            k = i + j * NX
            uu[k] -= 0.5 * (p[k + 1] - p[k - 1])
            vv[k] -= 0.5 * (p[k + NX] - p[k - NX])
    set_bnd(1, uu)
    set_bnd(2, vv)

def fluid_step():
    global u, v, u0, v0, dye, dye0, red, red0
    u, u0 = u0, u
    v, v0 = v0, v
    advect(1, u, u0, u0, v0)
    advect(2, v, v0, u0, v0)
    project(u, v)
    dye, dye0 = dye0, dye
    advect(0, dye, dye0, u, v)
    red, red0 = red0, red
    advect(0, red, red0, u, v)
    for k in range(N):
        u[k] *= 0.992
        v[k] *= 0.992
        dye[k] *= 0.970
        red[k] *= 0.951

def splat(gx, gy, fx, fy, radius, add_dye, add_red):
    # (gx, gy) を中心に、半径 radius の範囲へ流れと染料を足す
    r = int(radius) + 1
    r2 = radius * radius
    for j in range(max(1, int(gy) - r), min(H, int(gy) + r) + 1):
        for i in range(max(1, int(gx) - r), min(W, int(gx) + r) + 1):
            dx = i - gx
            dy = j - gy
            dd = dx * dx + dy * dy
            if dd < r2:
                w = 1 - dd / r2
                k = i + j * NX
                u[k] += fx * w
                v[k] += fy * w
                dye[k] += add_dye * w
                red[k] += add_red * w

def burst_splat(gx, gy, strength, radius):
    # 中心から外向きの流れ
    r = int(radius) + 1
    for j in range(max(1, int(gy) - r), min(H, int(gy) + r) + 1):
        for i in range(max(1, int(gx) - r), min(W, int(gx) + r) + 1):
            dx = i - gx
            dy = j - gy
            dist = sqrt(dx * dx + dy * dy)
            if dist > 0.3 and dist < radius:
                w = 1 - dist / radius
                k = i + j * NX
                u[k] += strength * w * dx / dist
                v[k] += strength * w * dy / dist
                dye[k] += 0.8 * w

def sample(f, gx, gy):
    # 場 f の (gx, gy) での値（4マスの重み付き平均）
    if gx < 0.5:
        gx = 0.5
    if gx > W + 0.5:
        gx = W + 0.5
    if gy < 0.5:
        gy = 0.5
    if gy > H + 0.5:
        gy = H + 0.5
    i0 = int(gx)
    j0 = int(gy)
    s1 = gx - i0
    t1 = gy - j0
    k0 = i0 + j0 * NX
    return ((1 - s1) * ((1 - t1) * f[k0] + t1 * f[k0 + NX])
            + s1 * ((1 - t1) * f[k0 + 1] + t1 * f[k0 + 1 + NX]))

def flow_at(pos):
    gx = pos.x + OX
    gy = pos.y + OY
    return vec(sample(u, gx, gy), sample(v, gx, gy), 0)

# ---------- 見た目 ----------
cells = []
for j in range(NY):
    for i in range(NX):
        if 1 <= i <= W and 1 <= j <= H:
            cells.append(box(pos=vec(i - OX, j - OY, 0), size=vec(1.02, 1.02, 0.1),
                             color=vec(0.02, 0.05, 0.15), emissive=True))
        else:
            cells.append(None)

# 電撃フェンス（敵だけが触れると消える）
fence_color = vec(1, 0.45, 0.1)
fence = [
    box(pos=vec(0, H / 2 + 0.25, 0.1), size=vec(W + 1, 0.5, 0.3), color=fence_color, emissive=True),
    box(pos=vec(0, -H / 2 - 0.25, 0.1), size=vec(W + 1, 0.5, 0.3), color=fence_color, emissive=True),
    box(pos=vec(W / 2 + 0.25, 0, 0.1), size=vec(0.5, H + 1, 0.3), color=fence_color, emissive=True),
    box(pos=vec(-W / 2 - 0.25, 0, 0.1), size=vec(0.5, H + 1, 0.3), color=fence_color, emissive=True),
]

# エネルギーバー（上）
bar_bg = box(pos=vec(0, H / 2 + 1.4, 0), size=vec(W, 0.6, 0.1), color=vec(0.15, 0.15, 0.2))
bar = box(pos=vec(0, H / 2 + 1.4, 0.1), size=vec(W, 0.6, 0.1), color=vec(0.3, 0.9, 1))

player = sphere(pos=vec(0, 0, 0.6), radius=0.6, color=vec(1, 0.95, 0.4), emissive=True)
nose = cone(pos=player.pos, axis=vec(1.1, 0, 0), radius=0.3, color=vec(1, 1, 0.8))

message = label(pos=vec(0, 2, 2), text="", height=26, box=False, color=color.white,
                background=vec(0, 0, 0), opacity=0.5)

# ---------- ゲームの状態 ----------
MARGIN = 0.6            # 敵がここまで壁に近づくとフェンスで消える
PLAYER_LIMIT_X = W / 2 - 1.2
PLAYER_LIMIT_Y = H / 2 - 1.2

state = "title"
enemies = []
player_vel = vec(0, 0, 0)
facing = vec(1, 0, 0)
hp = 5
energy = 100
score = 0
wave = 0
invuln = 0
wave_timer = 0
burst_cool = 0
best = 0
frame = 0

def clear_fluid():
    for k in range(N):
        u[k] = 0
        v[k] = 0
        u0[k] = 0
        v0[k] = 0
        dye[k] = 0
        dye0[k] = 0
        red[k] = 0
        red0[k] = 0

def remove_enemies():
    global enemies
    for e in enemies:
        e.visible = False
    enemies = []

def reset_game():
    global player_vel, facing, hp, energy, score, wave, invuln, wave_timer, burst_cool
    clear_fluid()
    remove_enemies()
    player.pos = vec(0, 0, 0.6)
    player.visible = True
    player_vel = vec(0, 0, 0)
    facing = vec(1, 0, 0)
    hp = 5
    energy = 100
    score = 0
    wave = 0
    invuln = 0
    wave_timer = 1.0
    burst_cool = 0

def spawn_enemy(speed):
    # 自分から離れた、壁から少し内側の場所に出す
    for tries in range(30):
        x = (random() - 0.5) * (W - 8)
        y = (random() - 0.5) * (H - 8)
        if mag(vec(x, y, 0.6) - player.pos) > 9:
            break
    e = sphere(pos=vec(x, y, 0.5), radius=0.05, color=vec(1, 0.2, 0.3), emissive=True)
    e.vel = vec(0, 0, 0)
    e.spawn = 1.0      # 出現中（無敵・動かない）の残り秒数
    e.speed = speed
    enemies.append(e)

def start_wave():
    global wave
    wave += 1
    count = 2 + wave
    speed = 5 + wave * 0.8
    for n in range(count):
        spawn_enemy(speed)
    message.text = "WAVE " + str(wave)
    message.visible = True

def kill_enemy(e):
    global score
    gx = e.pos.x + OX
    gy = e.pos.y + OY
    splat(gx, gy, 0, 0, 2.5, 0, 3.0)
    e.visible = False
    score += 10 * wave

def hud():
    hearts = ""
    for n in range(hp):
        hearts += "♥"
    scene.caption = ("HP <b style='color:#ff6680'>" + hearts + "</b>"
                     + "　WAVE " + str(wave) + "　SCORE " + str(score) + "　BEST " + str(best)
                     + "<br>移動：矢印/WASD　ジェット：スペース　バースト：X/Shift　タイトル：R")

def paint():
    # 染料と流れの速さを色にする
    for j in range(1, H + 1):
        for i in range(1, W + 1):
            k = i + j * NX
            cd = dye[k]
            if cd > 1:
                cd = 1
            cr = red[k]
            if cr > 1:
                cr = 1
            s = (abs(u[k]) + abs(v[k])) / 60
            if s > 0.35:
                s = 0.35
            cells[k].color = vec(0.02 + 0.15 * cd + 0.95 * cr + s,
                                 0.05 + 0.70 * cd + 0.10 * cr + s,
                                 0.15 + 0.85 * cd + 0.40 * cr + s)

def has(keys, names):
    for nm in names:
        if nm in keys:
            return True
    return False

reset_game()
message.text = "流体アクション「かぜの精」\n\n水流で赤い敵を電撃フェンスへ押し流せ！\n\nスペースでスタート"
message.visible = True
hud()

# ---------- メインループ ----------
while True:
    rate(60)
    frame += 1
    keys = keysdown()

    if state == "title" or state == "over":
        # 待っている間も水はゆっくり回る（見た目のデモ）
        t = frame * dt
        splat(OX + 10 * cos(t * 0.7), OY + 6 * sin(t * 0.7),
              -18 * sin(t * 0.7), 18 * cos(t * 0.7), 2.0, 0.25, 0)
        if frame % 2 == 0:
            fluid_step()
            paint()
        if has(keys, [" ", "space"]) and frame > 30:
            reset_game()
            state = "play"
            message.visible = False
            hud()
        continue

    # ----- 入力 -----
    if has(keys, ["r", "R"]):
        state = "title"
        message.text = "流体アクション「かぜの精」\n\nスペースでスタート"
        message.visible = True
        continue

    move = vec(0, 0, 0)
    if has(keys, ["left", "a", "A"]):
        move.x -= 1
    if has(keys, ["right", "d", "D"]):
        move.x += 1
    if has(keys, ["up", "w", "W"]):
        move.y += 1
    if has(keys, ["down", "s", "S"]):
        move.y -= 1
    if mag(move) > 0:
        facing = hat(move)
        player_vel += facing * 45 * dt

    # 自分も少しだけ水に流される
    player_vel += (flow_at(player.pos) - player_vel) * 0.6 * dt
    player_vel *= 0.92
    if mag(player_vel) > 11:
        player_vel = hat(player_vel) * 11
    player.pos += player_vel * dt
    if player.pos.x > PLAYER_LIMIT_X:
        player.pos.x = PLAYER_LIMIT_X
        player_vel.x = 0
    if player.pos.x < -PLAYER_LIMIT_X:
        player.pos.x = -PLAYER_LIMIT_X
        player_vel.x = 0
    if player.pos.y > PLAYER_LIMIT_Y:
        player.pos.y = PLAYER_LIMIT_Y
        player_vel.y = 0
    if player.pos.y < -PLAYER_LIMIT_Y:
        player.pos.y = -PLAYER_LIMIT_Y
        player_vel.y = 0
    nose.pos = player.pos + facing * 0.4
    nose.axis = facing * 0.9

    pgx = player.pos.x + OX
    pgy = player.pos.y + OY
    # 動いた跡に水流（航跡）
    splat(pgx, pgy, player_vel.x * 0.5, player_vel.y * 0.5, 1.3, 0.12, 0)

    # ジェット噴射
    if has(keys, [" ", "space"]) and energy > 1:
        energy -= 55 * dt
        for step in [1.2, 2.2, 3.2]:
            splat(pgx + facing.x * step, pgy + facing.y * step,
                  facing.x * 22, facing.y * 22, 1.6, 0.35, 0)
    else:
        energy += 22 * dt
    if energy > 100:
        energy = 100
    if energy < 0:
        energy = 0

    # バースト
    burst_cool -= dt
    if has(keys, ["x", "X", "shift"]) and energy >= 40 and burst_cool <= 0:
        energy -= 40
        burst_cool = 0.6
        burst_splat(pgx, pgy, 45, 6)

    bar.size.x = W * energy / 100 + 0.001
    bar.pos.x = -W / 2 + bar.size.x / 2
    if energy >= 40:
        bar.color = vec(0.3, 0.9, 1)
    else:
        bar.color = vec(0.3, 0.45, 0.6)

    # ----- 流体を進める（2コマに1回） -----
    if frame % 2 == 0:
        fluid_step()

    # ----- 敵 -----
    alive = []
    for e in enemies:
        if e.spawn > 0:
            e.spawn -= dt
            e.radius = 0.5 * (1 - max(e.spawn, 0))
            alive.append(e)
            continue
        to_player = player.pos - e.pos
        to_player.z = 0
        if mag(to_player) > 0.01:
            e.vel += hat(to_player) * e.speed * dt * 3
        # 水の流れに引きずられる（抗力）
        e.vel += (flow_at(e.pos) - e.vel) * 3.0 * dt
        e.pos += e.vel * dt
        # 敵の動きも水を少しかき混ぜる
        splat(e.pos.x + OX, e.pos.y + OY, e.vel.x * 0.15, e.vel.y * 0.15, 1.0, 0, 0.06)
        if abs(e.pos.x) > W / 2 - MARGIN or abs(e.pos.y) > H / 2 - MARGIN:
            kill_enemy(e)
            continue
        if invuln <= 0 and mag(to_player) < 1.0:
            hp -= 1
            invuln = 1.5
            player_vel = -hat(to_player) * 10
            e.vel = hat(to_player) * 8
        alive.append(e)
    enemies = alive

    # 無敵時間中は点滅
    if invuln > 0:
        invuln -= dt
        player.visible = (int(invuln * 10) % 2 == 0)
    else:
        player.visible = True

    # ----- ウェーブ管理 -----
    if len(enemies) == 0:
        if wave_timer <= 0:
            wave_timer = 1.5
            if wave > 0 and wave % 3 == 0 and hp < 5:
                hp += 1
        wave_timer -= dt
        if wave_timer <= 0:
            start_wave()
            wave_timer = 0
    elif message.visible and wave_timer <= 0:
        if enemies[0].spawn <= 0:
            message.visible = False

    if hp <= 0:
        state = "over"
        if score > best:
            best = score
        message.text = "GAME OVER\n\nSCORE " + str(score) + "（WAVE " + str(wave) + "）\n\nスペースでもう一度"
        message.visible = True
        player.visible = False

    if frame % 2 == 0:
        paint()
    if frame % 6 == 0:
        hud()
