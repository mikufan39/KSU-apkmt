import zipfile, os, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = os.path.join(ROOT, '_dist', 'apkmt-v1.4.0.zip')
files = ['module.prop','customize.sh','uninstall.sh','LICENSE','bin/apkmt.sh','webroot/index.html','webroot/style.css','webroot/app.js','webroot/demo.js']
os.makedirs(os.path.dirname(out), exist_ok=True)
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for d in ['bin/', 'webroot/']:
        zi_d = zipfile.ZipInfo(d, time.localtime()[:6])
        zi_d.external_attr = (0o40755 << 16) | 0x10
        zi_d.create_system = 3
        z.writestr(zi_d, b'')
    for f in files:
        zi_f = zipfile.ZipInfo(f, time.localtime()[:6]); zi_f.create_system = 3
        mode = 0o100755 if f.endswith('.sh') else 0o100644
        zi_f.external_attr = mode << 16
        zi_f.compress_type = zipfile.ZIP_DEFLATED
        with open(os.path.join(ROOT, f.replace('/', os.sep)), 'rb') as h: data = h.read()
        z.writestr(zi_f, data)
print('wrote', out, os.path.getsize(out))