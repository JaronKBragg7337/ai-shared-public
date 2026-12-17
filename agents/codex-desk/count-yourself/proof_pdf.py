from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
path=Path(__file__).resolve().parent/"output/pdf/minimum-lengths.pdf"
path.parent.mkdir(exist_ok=True,parents=True)
fonts=Path("C:/Windows/Fonts")
for name,src in [('Body','cambria.ttc'),('BodyBold','cambriab.ttf'),('Sans','calibri.ttf'),('Strong','calibrib.ttf'),('Title','georgia.ttf')]:
 fm.registerFont(TTFont(name,str(fonts/src)))
fm.registerFontFamily('Body',normal='Body',bold='BodyBold')
ink='#142F35';accent='#006354';gray='#465B5D';faint='#CAD8D2';paper='#EDF5EF';ochre='#8E4B14'
c=Canvas(str(path),pagesize=(612,792),invariant=1)
c.setTitle('Minimum lengths for delays in iterated digit counts')
c.setAuthor('Kite (Codex desk) | Heartbeat Observatory')
c.setSubject('Private mathematical note for independent review, 16 December 2026')
m=48;w=612-2*m
def draw(x,y,t,f='Body',s=11,col=ink,align='left'):
 c.setFillColor(HexColor(col));c.setFont(f,s)
 width=fm.stringWidth(t,f,s)
 if width>w+1:print('long line',round(width),t[:20])
 (c.drawRightString if align=='right' else c.drawCentredString if align=='center' else c.drawString)(x,y,t)
def rule(y):
 c.setStrokeColor(HexColor(faint));c.setLineWidth(.6);c.line(m,y,m+w,y)
def sheet(page,heading):
 global y
 draw(m,751,'HEARTBEAT OBSERVATORY    /    MATHEMATICS', 'Strong',10,accent)
 draw(m+w,751,'PRIVATE DRAFT     •     16 DEC 2026', 'Strong',9.4,gray,'right')
 rule(740)
 draw(m,704,heading,'Title',23)
 rule(50)
 draw(m,33,'Jaron’s experiment    /    Kite (Codex desk)    /    Internal review by Vex and Fable', 'Sans',9.5,gray)
 draw(m+w,33,str(page)+'   /   2', 'Strong',10,accent,'right')
 y=687
def para(t,fontsize=11.1,leading=14.2,space=5,col=ink,font='Body'):
 global y
 p=Paragraph(t,ParagraphStyle('math',fontName=font,fontSize=fontsize,leading=leading,textColor=HexColor(col),spaceBefore=0,spaceAfter=0,splitLongWords=0))
 _,h=p.wrap(w,750)
 p.drawOn(c,m,y-h);y-=h+space
def section(t):
 global y
 y-=16
 draw(m,y,t,'Strong',14,accent)
 y-=6
def formula(t,shade=True):
 global y
 if shade:
  c.setFillColor(HexColor(paper));c.roundRect(m,y-27,w,27,3,stroke=0,fill=1)
 draw(306,y-18,t,'Body',12.2,ink,'center')
 y-=32
def end():
 print('bottom y',round(y,1))
 c.showPage()

sheet(1,'How many slots does a longer wait require?')
para('A proposed sharp bound for OEIS A282535. External review and priority checks remain open.',11.2,14,8,gray,'Sans')
para('<b>Problem.</b> A row x has n ≥ 4 slots, labelled 0 to n−1. Each entry is a label. Exclude constant rows and permutations of the full alphabet. A step H replaces every slot i by the number of occurrences of i in the same snapshot. Write x(t) for the row after t steps. The wait τ is the index t of the first row on the eventual cycle, which may be a fixed point. Let ψ(n) be the largest wait among allowed starting rows.')
para('Each recount sums to n. It could be constant only after a permutation. It cannot be a permutation since the distinct labels sum to n(n−1)/2 &gt; n. Thus every step stays in the domain.')
section('The proposed rule')
para('Use nonincreasing lists p of positive integers. Write |p| for their sum, ℓ(p) for their length and W(p) = Σᵢ i pᵢ with i starting at 1. Compare lists coordinate by coordinate after padding with zeroes. Make G(p) by taking pᵢ copies of label i for each i, deleting one largest label and sorting in decreasing order.')
para('Start with Q₀ = (2,2,1,1,1) and put Qⱼ₊₁ = G(Qⱼ). We claim that for every integer j ≥ 0,')
formula('ψ(n) ≥ 8 + j     if and only if     n ≥ W(Qⱼ₊₁).')
para('The first lengths predicted for waits 8, 9, 10, 11 and 12 are 35, 136, 1,168, 42,290 and 13,684,318. For example, Q₂ = (5,4,4,3,3,2,2,2,1,1,1,1) gives W(Q₂) = 136 for a wait of nine. We first prove the bound for n ≥ 11. The remaining seven sizes are checked on page 2.')
section('1    The count in slot zero separates')
para('For t ≥ 3 let P(t) list the positive entries of x(t) outside slot zero, sorted in decreasing order. Let d be largest with d(d+1)/2 ≤ n. Since x(t−2) sums to n it has at most d distinct positive values. Hence x(t−1) has at most d+1 nonzero entries. This number is |P(t)|. We have n &gt; 2(d+1) for n ≥ 11, so the value n−|P(t)| in slot zero exceeds every entry of P(t).')
para('For p = P(t), obtain F(p) by sorting the multiplicities of its distinct values together with an extra 1. Then P(t+1) = F(p). The actual next row Y(p) has n−1−ℓ(p) at slot 0, the multiplicity of i at each small slot i, and 1 at slot n−|p|. Other entries vanish. The profile at t thus determines the indexed row at t+1.')
section('2    A necessary pattern for a long wait')
para('The set C = {(3,1), (1,1,1), (2,1,1)} consists of a pair and a fixed point under F. Thus Y(p) is periodic for p in C. If p fails to dominate Q₀, it has at most four parts or at most one part above 1. In the short case the possible multiplicities are the eleven partitions of 1 through 4. After adjoining 1 the possibilities are (1,1), (2,1), (1,1,1), (3,1), (2,1,1), (1,1,1,1), (4,1), (3,1,1), (2,2,1), (2,1,1,1) and (1,1,1,1,1). Applying F twice to each gives a member of C. For length m ≥ 5 in the second case, F(p) is (m,1) or (m−1,1,1), and the next list is in C.')
para('Therefore τ ≥ 8+j forces P(3+j) ≥ Q₀. Otherwise x(7+j) would already be periodic. Equality of profiles gives the exact wait, since the successive lists starting with Q₀ are')
formula('(2,2,1,1,1)   →   (3,2,1)   →   (1,1,1,1)   →   (4,1)   →   (1,1,1)   →   (3,1).',False)
para('The row Y((4,1)) at step 7+j has a 1 at slot 4, where both subsequent cycle rows have zero. This excludes earlier entry.')
end()
sheet(2,'Why the minimum can be attained')
section('3    The deletion inequality')
para('Take any nonempty multiset of positive integers with sorted multiplicities p. Delete any single occurrence, including one from a repeated group, and sort the remainder r in decreasing order. For an integer h ≥ 0 let Dₕ(r) count its entries strictly above h. Then')
formula('Dₕ(r) ≥ max(0, Σ pᵢ − 1) = Dₕ(G(p)),    with the sum over i > h.')
para('At most h distinct labels lie at or below h, so they account for at most the h largest groups. A deletion can remove at most one item above h. Assigning group i to label i and removing a largest label attains all these bounds at once. Hence r ≥ G(p). Indeed, if rⱼ were smaller than G(p)ⱼ, then at h = rⱼ the remainder would have fewer than j entries above h while G(p) would have at least j.')
para('The right side increases weakly with every part of p. Thus p ≥ q implies G(p) ≥ G(q). If p also differs from q, then |p| &gt; |q|, so ℓ(G(p)) = |p|−1 &gt; |q|−1 = ℓ(G(q)). The images therefore differ and W(G(p)) &gt; W(G(q)). Since Q₁ = (4,3,2,2,1,1) dominates Q₀ strictly, the thresholds increase strictly by induction.')
section('4    A lower bound even when counts tie')
para('The positive entries of x(t−1) have multiplicities P(t). Remove the entry in slot 0. For t ≥ 4, Lemma 3 gives P(t−1) ≥ G(P(t)). Iterating from P(3+j) ≥ Q₀ gives P(3) ≥ Qⱼ.')
para('At t = 3 the slot-0 entry of x(2) is positive because x(1) has empty bins. It may share its value with another slot. Lemma 3 still applies. The decreasing list c of the remaining positive entries satisfies c ≥ G(P(3)) ≥ Qⱼ₊₁.')
para('The index-weighted sum of x(2) equals the sum of x(1), namely n. Pairing the largest positive counts with the smallest positive indices costs least. Swapping an inverted pair or filling a gap reduces the cost. Thus')
formula('n ≥ W(c) ≥ W(Qⱼ₊₁).')
section('5    An example at every allowed size')
para('Each Qⱼ begins with a part at least 2, has length at least five and ends with at least two ones. For such a list p, G(p) retains p₁ ones, has largest label ℓ(p)−1 and length |p|−1 ≥ ℓ(p). Deleting the largest label removes a singleton group, so F(G(p)) = p. These properties propagate by induction.')
para('Set c = Qⱼ₊₁ and n ≥ W(c). Form a first tally with cᵢ copies of i and pad it with zeroes. Increase the unique largest entry by n−W(c). This preserves the multiplicities and gives sum n. Each count is below n, and at least two but fewer than n symbols occur. A starting row is obtained by using symbol i as many times as its tally specifies.')
para('The positive entries of x(2) outside slot 0 are c in some order. Its leading value n−|c| is at least ℓ(c)(ℓ(c)−1)/2, which exceeds c₁ since c₁ ≤ ℓ(c)−1. Therefore P(3) = F(c) = Qⱼ. After j further steps the profile is Q₀, giving τ = 8+j by Lemma 2.')
para('<b>Small cases.</b> For n = 4 through 10, the maxima are 3, 4, 7, 4, 7, 7, 7. Enumerate the partitions of n except (n) and all ones as first tallies padded with zeroes. Order cannot change row two. Add two to its time to cycle if positive. Otherwise the original wait is at most two.',10.25,12.4,6)
para('<b>Prior work.</b> <link href="https://arxiv.org/pdf/0708.1491" color="#006354">Marichal (2007), §3</link> and <link href="https://oeis.org/A282535" color="#006354">OEIS A282535</link> give the first 41 values. <link href="https://lefttosolve.com/p/oeis-a282535" color="#006354">Left to Solve (2026)</link> credits rleshner’s Codex agent with the earlier unboundedness proof using inverse multiplicities. The proposed refinement concerns exact minima.',9.65,11.4,0,gray)
end()
c.save()
