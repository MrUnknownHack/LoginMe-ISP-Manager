import time, re, subprocess, tkinter as tk
r = tk.Tk(); r.withdraw(); last = ''
print('MH Bridge 2.2 Pure-Python Non-Stop Ready!')
while True:
    try:
        c = r.clipboard_get()
        m = re.search(r'#MH_PY(.*?)#MH_END', c, re.S)
        if m and c != last:
            last = c
            open('_mh_tmp.py', 'w', encoding='utf-8').write(m.group(1).strip())
            print('\n[MH Running...]')
            p = subprocess.run(['python', '_mh_tmp.py'], capture_output=True, text=True)
            out = (p.stdout + p.stderr).strip()
            print(out)
            last = out
            r.clipboard_clear(); r.clipboard_append(out); r.update()
            print('[Ready for next Copy...]')
    except Exception:
        pass
    time.sleep(0.5)
