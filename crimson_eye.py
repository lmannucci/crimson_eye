import math, random, shutil, sys, time, os

# ANSI terminal animation; no third-party packages required.
if os.name == 'nt':
    os.system('')
chars = ' .,:;irsXA253hMHGS#9B&@'
start = time.monotonic()
try:
    sys.stdout.write('\033[?1049h\033[?25l\033[2J')
    while True:
        tick = time.monotonic()
        t = tick-start
        cols, rows = shutil.get_terminal_size((100, 32))
        w, h = min(cols-1, 150), min(rows-3, 55)
        if w < 20 or h < 8:
            time.sleep(.1); continue
        gaze = .19*math.sin(t*.8)
        blink = max(.045, 1- math.exp(-((t%7-6.5)/.13)**2))
        out = ['\033[H\033[38;2;255;65;45m'+f'VOID 01  CRIMSON EYE   //   AUTOPILOT   //   {w}x{h}'[:w]+'\033[K\n']
        for j in range(h):
            y = (2*j/(h-1)-1)*1.25
            line=[]; last=None
            glitch = random.uniform(-.12,.12) if random.random()<.055 else 0
            for i in range(w):
                x = (2*i/(w-1)-1)*1.25+glitch
                lid = .68*max(0,1-(x/1.05)**2)**.65*blink
                v=0
                if abs(x)<1.05 and abs(y)<lid:
                    dx=(x-gaze)*1.25; dy=y+.035*math.sin(t)
                    r=math.hypot(dx,dy); a=math.atan2(dy,dx)
                    v=.24+.40*max(0,1-r)+.13*math.sin(a*47+r*32)+.09*math.sin(r*75-t*2)
                    if r<.57: v+=.27
                    if (dx/.105)**2+(dy/.40)**2<1: v=.025
                    v+=.72*math.exp(-((dx+.18)**2+(dy+.22)**2)/.008)
                    v+=.38*math.exp(-((dx-.24)**2+(dy-.18)**2)/.018)
                    v*=.76 if j%2 else 1
                    v+=random.uniform(-.08,.08)
                elif abs(x)<1.12 and abs(abs(y)-lid)<.055 and abs(x)>.08:
                    v=random.uniform(.15,.55)
                elif random.random()<.018:
                    v=random.uniform(.08,.38)
                v=max(0,min(1,v)); level=int(v*15)
                if level!=last:
                    line.append(f'\033[38;2;{min(255,level*25)};{max(0,level-9)*24};{max(0,level-11)*18}m'); last=level
                line.append(chars[int(v*(len(chars)-1))])
            out.append(''.join(line)+'\033[K\n')
        out.append('\033[38;2;190;45;35m'+f'MODE ASCII  |  PALETTE CRIMSON  |  CTRL+C EXIT  |  {t:06.1f}s'[:w]+'\033[K\033[0m')
        sys.stdout.write(''.join(out)); sys.stdout.flush()
        time.sleep(max(0,1/24-(time.monotonic()-tick)))
except KeyboardInterrupt:
    pass
finally:
    sys.stdout.write('\033[0m\033[?25h\033[?1049l'); sys.stdout.flush()
