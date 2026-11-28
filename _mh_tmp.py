import os, json

open('.gitignore', 'w').write('__pycache__/\n*.pyc\n_mh_tmp.py\nbackups/\nwa_auth/\n')

mf = {
    "name": "Login.Me ISP Manager",
    "short_name": "Login.Me ISP",
    "start_url": "/",
    "display": "standalone",
    "background_color": "#0f172a",
    "theme_color": "#2563eb"
}
os.makedirs('static', exist_ok=True)
open('static/manifest.json', 'w').write(json.dumps(mf, indent=2))

h = open('templates/index.html', encoding='utf-8').read()
if 'manifest.json' not in h:
    h = h.replace('</head>', '<link rel="manifest" href="/static/manifest.json"></head>')
    open('templates/index.html', 'w', encoding='utf-8').write(h)

print('PWA MOBILE APP & GIT CONFIG READY!')