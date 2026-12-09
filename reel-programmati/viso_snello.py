"""Ritocco leggero del viso di Alvaro nei video: guance un po' piu' snelle e pelle un po' piu' uniforme.
Uso: python3 viso_snello.py ingresso.mp4 uscita.mp4 [forza=0.07] [pelle=0.35]
- forza: quanto stringere le guance (frazione della larghezza del viso; 0.07 = 7%)
- pelle: quanto ammorbidire la pelle (0 = niente, 1 = massimo)
Punti del viso: dlib 68 punti (modello di face_recognition_models). L'audio resta uguale."""
import sys, subprocess, numpy as np, cv2, dlib, face_recognition_models as frm

src, dst = sys.argv[1], sys.argv[2]
FORZA = float(sys.argv[3]) if len(sys.argv) > 3 else 0.07
PELLE = float(sys.argv[4]) if len(sys.argv) > 4 else 0.35

det = dlib.get_frontal_face_detector()
pred = dlib.shape_predictor(frm.pose_predictor_model_location())

cap = cv2.VideoCapture(src)
W, H = int(cap.get(3)), int(cap.get(4)); fps = cap.get(5)
enc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24',
                        '-s', f'{W}x{H}', '-r', str(fps), '-i', '-', '-i', src, '-map', '0:v', '-map', '1:a?',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                        '-c:a', 'copy', '-movflags', '+faststart', dst], stdin=subprocess.PIPE)

S = 0.5  # rilevamento su immagine ridotta (piu' veloce)
lm_s = None; rect = None; i = 0; trovati = 0
gx, gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))


def trova(gray):
    small = cv2.resize(gray, None, fx=S, fy=S)
    f = det(small, 0)
    if not f:
        return None
    r = max(f, key=lambda r: r.area())
    return dlib.rectangle(int(r.left() / S), int(r.top() / S), int(r.right() / S), int(r.bottom() / S))


while True:
    ok, fr = cap.read()
    if not ok:
        break
    gray = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
    if i % 5 == 0 or rect is None:
        r = trova(gray)
        if r is not None:
            rect = r
    i += 1
    if rect is None:
        enc.stdin.write(fr.tobytes()); continue
    lm = np.array([[p.x, p.y] for p in pred(gray, rect).parts()], np.float32)
    # segue il viso da un fotogramma all'altro (rettangolo dai punti, smussato)
    x0, y0 = lm.min(0); x1, y1 = lm.max(0)
    rect = dlib.rectangle(int(x0), int(y0 - (y1 - y0) * 0.25), int(x1), int(y1))
    lm_s = lm if lm_s is None or np.abs(lm - lm_s).max() > 40 else lm_s * 0.6 + lm * 0.4
    L = lm_s; trovati += 1
    largh = np.linalg.norm(L[16] - L[0])
    naso = L[30]
    out = fr
    # ammorbidisce la pelle solo dentro il viso (occhi, sopracciglia e bocca restano nitidi)
    if PELLE > 0:
        mask = np.zeros((H, W), np.float32)
        contorno = np.vstack([L[0:17], L[26:16:-1] - [0, largh * 0.12]]).astype(np.int32)
        cv2.fillConvexPoly(mask, cv2.convexHull(contorno), 1.0)
        for a, b in ((36, 42), (42, 48), (17, 22), (22, 27), (48, 60)):
            cv2.fillConvexPoly(mask, cv2.convexHull(L[a:b].astype(np.int32)), 0.0)
        k = int(largh * 0.06) | 1
        mask = cv2.GaussianBlur(mask, (k * 2 + 1, k * 2 + 1), 0) * PELLE
        liscia = cv2.bilateralFilter(fr, 9, 30, 9)
        out = (fr * (1 - mask[..., None]) + liscia * mask[..., None]).astype(np.uint8)
    # guance: i punti della mascella 2-6 e 10-14 si avvicinano al naso (effetto "fluidifica")
    dx = np.zeros((H, W), np.float32); dy = np.zeros((H, W), np.float32)
    rag = largh * 0.22
    bx0, by0 = L[:, 0].min() - rag * 2, L[:, 1].min() - rag * 2
    bx1, by1 = L[:, 0].max() + rag * 2, L[:, 1].max() + rag * 2
    sx, sy = slice(max(0, int(by0)), min(H, int(by1))), slice(max(0, int(bx0)), min(W, int(bx1)))
    X, Y = gx[sx, sy], gy[sx, sy]
    for j, peso in zip(list(range(2, 7)) + list(range(10, 15)), [0.6, 0.9, 1, 0.9, 0.6] * 2):
        p = L[j]; v = naso - p; v = v / (np.linalg.norm(v) + 1e-6)
        spost = largh * FORZA * peso * 0.5
        g = np.exp(-((X - p[0]) ** 2 + (Y - p[1]) ** 2) / (2 * rag ** 2))
        # remap prende il pixel da "dietro": per spingere verso il naso si legge dal lato esterno
        dx[sx, sy] -= v[0] * spost * g; dy[sx, sy] -= v[1] * spost * g
    out = cv2.remap(out, gx + dx, gy + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    enc.stdin.write(out.tobytes())

enc.stdin.close(); enc.wait()
print(f'{src}: viso trovato in {trovati}/{i} fotogrammi')
