import sys, os; A = sys.argv[1:]; sys.argv = ['film.py', A[0]]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from film import *
a, b, st, w = float(A[1]), float(A[2]), float(A[3]), int(A[4]); T_ = []; t = a
while t < b: T_.append(t); t += st
h = int(w * H / W); n = int(A[5]); S_ = Image.new('RGB', (n * (w + 4), -(-len(T_) // n) * (h + 4)))
for i, t in enumerate(T_): S_.paste(frame(int(t * FPS)).resize((w, h), Image.LANCZOS), (i % n * (w + 4), i // n * (h + 4)))
S_.save(R + '/looks/contact.jpg', quality=88)
