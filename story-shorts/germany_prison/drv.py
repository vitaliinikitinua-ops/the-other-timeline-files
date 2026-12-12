import base64, subprocess, time, json, numpy as np, cv2
from playwright.sync_api import sync_playwright
class Scene:
    def __enter__(self):
        self.srv = subprocess.Popen(['python3', '-m', 'http.server', '8766'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(0.6)
        self.p = sync_playwright().start()
        self.b = self.p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        self.pg = self.b.new_page(viewport={'width': 1080, 'height': 1920})
        self.logs = []; self.pg.on('console', lambda m: self.logs.append(m.text)); self.pg.on('pageerror', lambda e: self.logs.append('ERR ' + str(e)))
        self.pg.goto('http://localhost:8766/index.html'); self.pg.wait_for_function('window.ready === true', timeout=60000)
        self.pg.evaluate('window.renderAt({t:0,cam:[0,2,10],look:[0,2,0]})'); self.pg.wait_for_timeout(2500)
        self.pg.evaluate('window.renderAt({t:0,cam:[0,2,10],look:[0,2,0]})')
        return self
    def render(self, o):
        r = self.pg.evaluate('o => window.renderAt(o)', o)
        img = cv2.imdecode(np.frombuffer(base64.b64decode(r['img'].split(',')[1]), np.uint8), cv2.IMREAD_COLOR)
        return img, r['pts']
    def __exit__(self, *a):
        self.b.close(); self.p.stop(); self.srv.terminate()
