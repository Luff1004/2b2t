"""assets/game 폴더의 사진을 index.html 에 넣어서 play.html 을 만들어요."""
import base64, json, pathlib

root = pathlib.Path(__file__).resolve().parent
MIME = {'.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.gif': 'image/gif',
        '.webp': 'image/webp', '.m4a': 'audio/mp4', '.mp3': 'audio/mpeg', '.wav': 'audio/wav'}

assets = {}
for f in sorted((root / 'assets' / 'game').glob('*')):
    if f.suffix.lower() in MIME:
        assets[f.stem.lower()] = 'data:%s;base64,%s' % (MIME[f.suffix.lower()], base64.b64encode(f.read_bytes()).decode())

src = (root / 'index.html').read_text(encoding='utf-8')
marker = '<script>\n{'
assert src.count(marker) == 1
out = src.replace(marker, '<script>window.ASSETS=%s</script>\n%s' % (json.dumps(assets), marker))
(root / 'play.html').write_text(out, encoding='utf-8', newline='\n')
print('play.html 완성 (파일 %d개)' % len(assets))
