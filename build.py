import io, json, re, subprocess, os
D = os.path.dirname(os.path.abspath(__file__))
src = io.open(os.path.join(D, 'app.src.html'), encoding='utf-8').read()
courses = io.open(os.path.join(D, 'courses.json'), encoding='utf-8').read().strip()
assert src.count('/*COURSES*/[]') == 1
out = src.replace('/*COURSES*/[]', courses)
io.open(os.path.join(D, 'index.html'), 'w', encoding='utf-8', newline='\n').write(out)
js = '\n'.join(re.findall(r'<script>(.*?)</script>', out, re.S))
chk = os.path.join(D, '_chk.js')
io.open(chk, 'w', encoding='utf-8').write(js)
r = subprocess.run(['node', '--check', chk], capture_output=True, text=True)
os.remove(chk)
print('syntax', 'OK' if r.returncode == 0 else 'FAIL\n' + r.stderr)
print('bytes', len(out.encode('utf-8')))
