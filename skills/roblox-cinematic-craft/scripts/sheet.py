"""Contact sheet of a recording, so one image shows a whole scene.

  python sheet.py VIDEO out.jpg FROM TO STEP [--cols 4] [--width 480]

VIDEO is a file, or "latest" for the newest Roblox Studio MCP recording on Windows.
Needs: pip install opencv-python numpy"""
import argparse, glob, os, sys
import cv2, numpy as np


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('video'); p.add_argument('out')
    for n in ('start', 'end', 'step'): p.add_argument(n, type=float)
    p.add_argument('--cols', type=int, default=4); p.add_argument('--width', type=int, default=480)
    a = p.parse_args()
    if a.step <= 0 or a.end < a.start or a.cols < 1 or a.width < 1: sys.exit('need STEP > 0, TO >= FROM, cols and width >= 1')
    if a.video == 'latest':
        found = glob.glob(os.path.expandvars(r'%LOCALAPPDATA%\Roblox\tmp-capture-storage\mcp\*\*.mp4'))
        if not found: sys.exit('no Studio recording found')
        a.video = max(found, key=os.path.getmtime)
    c = cv2.VideoCapture(a.video); fps, n = c.get(cv2.CAP_PROP_FPS), int(c.get(cv2.CAP_PROP_FRAME_COUNT))
    if not c.isOpened() or not fps or n < 1: sys.exit('cannot read ' + a.video)
    print('%s: %.1f s, %.0f fps' % (os.path.basename(a.video), n / fps, fps))
    want = {}
    for k in range(int(round((a.end - a.start) / a.step)) + 1):
        t = a.start + k * a.step; i = int(round(t * fps))
        if 0 <= i < n: want.setdefault(i, t)
    tiles, i = [], 0
    while c.grab():                                       # frame by frame: seeking is not exact in every codec
        if i in want:
            _, im = c.retrieve(); h = int(im.shape[0] * a.width / im.shape[1]); im = cv2.resize(im, (a.width, h), interpolation=cv2.INTER_AREA)
            cv2.putText(im, '%.2f' % want[i], (8, h - 8), 0, .6, (0, 255, 255), 2); tiles.append(im)
        i += 1
    if not tiles: sys.exit('no picture between these times')
    shown = len(tiles)
    while len(tiles) % a.cols: tiles.append(np.zeros_like(tiles[0]))
    sheet = np.vstack([np.hstack(tiles[k:k + a.cols]) for k in range(0, len(tiles), a.cols)])
    if not cv2.imwrite(a.out, sheet, [cv2.IMWRITE_JPEG_QUALITY, 90]): sys.exit('cannot write ' + a.out)
    print('%d pictures -> %s' % (shown, a.out))


if __name__ == '__main__': main()
