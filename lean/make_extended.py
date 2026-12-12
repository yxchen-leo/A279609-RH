"""Generate an auxiliary finite prefix. Floats only propose witnesses.
All rates, factorizations, gaps, and the terminal test are certified in Lean."""
from pathlib import Path
from math import log,log1p,isqrt
import heapq, re
from collections import Counter
root=Path(__file__).resolve().parent
src=(root/'A279609.lean').read_text(encoding='utf-8-sig')
def excerpt(a,b):return src[src.index(a):src.index(b,src.index(a))]
def rate(p,d):return log1p(1/d)/log(p)
def witness(r,d,p,m):
    if r==d and p==m and r<p:return 0
    for i in range(17):
        t=1<<i
        a=(p**t).bit_length()-1
        b=(r**t-1).bit_length()
        if (2*m+1)*(2*d+1)*b < ((2*m+1)**2-1)*a and a<2**20:
            z=i+1+(a<<5)+(b<<25)
            assert z<2**50
            return z
    raise ValueError((r,d,p,m))
limit=75011
primes=bytearray([1])*(limit+1)
for i in range(2,isqrt(limit)+1):
    if primes[i]: primes[i*i::i]=bytes((limit-i*i)//i+1)
P=max(i for i in range(2,limit+1) if primes[i])
limit=P
heap=[(-rate(p,p),p,p,0) for p in range(2,P+1) if primes[p]]
heapq.heapify(heap)
n=1
seq=[]
cs=[]
r,d=2,2
while True:
    _,p,m,a=heapq.heappop(heap)
    n*=p
    seq.append(p)
    if n>12:
        z=witness(r,d,p,m)
        resol=64 if n<549755813888 else 1
        b=(n**resol).bit_length()-1
        lo=b*726817//resol+605217
        hi=(b+1)*726818//resol+605293+1048576//n
        j=(lo**1024).bit_length()-1-20480
        k=(hi**1024-1).bit_length()-20480
        assert b<2**17 and 0<=j<2**15 and 0<=k-j<512
        cs.append(a+(b<<5)+(j<<22)+((k-j)<<37)+(z<<46))
    if p==P:break
    r,d=p,m
    mm=p*(m+1)
    heapq.heappush(heap,(-rate(p,mm),p,mm,a+1))
assert seq[:3]==[2,3,2] and len(cs)==len(seq)-3
assert n.bit_length()<131072 and (n.bit_length()-1)*0.69314718>74500
ps=seq[3:]
def pack(data,bits):
    return ',\n'.join('  '+hex(sum(w<<(bits*j) for j,w in enumerate(data[i:i+64]))) for i in range(0,len(data),64))
# Find all base intervals where the next layer is already below the final one.
bands=[]
for q in range(2,P+2):
    a=0
    m=q
    while rate(q,m)>=rate(P,P):
        a+=1
        m=q*(m+1)
    if not bands or bands[-1][1]!=a:
        bands.append((q,a,m,witness(P,P,q,m)))
print('Limit, multipliers from 12, terminal bit length, log:',P,len(ps),n.bit_length(),log(n))
print('Bands:',bands)
print('Sum of test bit lengths:',sum((1<<(c%32-1))*16 if c else 0 for b,a,m,c in bands))
assert bands[-1][0]==P+1
for q,a,_,_ in bands:
    assert n%q**a==0,(q,a)
print('Checking divisibility for all lower cutoffs...')
for q in range(2,P+1):
    a=next(a for b,a,_,_ in bands[::-1] if b<=q)
    assert n%q**a==0,(q,a)
src1="""module

public import A279609

@[expose] public section

/-!
An independent extension of the finite check to meet the analytic height
in Robin1984. These are witnesses, checked using the kernel only.
-/
namespace A279609Extended
open Real CA279609 OMA.S_oeis_a279609 A279609Certificate A279609Replay
open A279609StepProof A279609Terminal A279609Trace
open ArithmeticFunction (sigma sigma_one_apply_prime_pow)
set_option maxHeartbeats 4000000
set_option maxRecDepth 20000

def blocks : List ℕ := [
"""+pack(ps,17)+f"""
]
def factors : List ℕ := (blocks.flatMap (digits 131072 64)).take {len(ps)}
def witnesses : List ℕ := [
"""+pack(cs,96)+f"""
]
def records : List ℕ := witnesses.flatMap (digits 79228162514264337593543950336 64)
theorem replay : verify start factors records = true := by decide +kernel

def v : ℕ := 12 * factors.prod
theorem product : v = {hex(n)} := by decide +kernel
theorem v_ge : (2 : ℕ) ^ {n.bit_length()-1} ≤ v := by
  rw [product, ← Nat.one_shiftLeft {n.bit_length()-1}]
  decide +kernel

theorem v_pos : 0 < v := (pow_pos (by decide : 0 < (2 : ℕ)) _).trans_le v_ge

theorem v_log : 74500 ≤ log (v : ℝ) := by
  have h : (2 : ℝ)^{n.bit_length()-1} ≤ (v : ℝ) := by exact_mod_cast v_ge
  have hh := log_le_log (by positivity) h
  rw [log_pow, Nat.cast_ofNat] at hh
  linarith only [hh,log_two_gt_d9]

"""
b=274
pr=excerpt('private def smallPrimeOK','noncomputable abbrev nextRate').replace('multipliers','factors').replace('65536',str(b*b)).replace('256',str(b))
pr=re.sub(r'/-- Each of the 6,663.*? -/','',pr,flags=re.S)
src1+=pr.replace('(Nat.sqrt_eq 16).le','(Nat.le_of_lt_succ (Nat.sqrt_lt.mpr (by decide : 274 < 17 * 17)))')
src1+=excerpt('private def every','/-- A lower bound for the exponent of every prime')
src1+='private def needed (q : ℕ) : ℕ :=\n  '+''.join(f'if {q} ≤ q then {a} else ' for q,a,_,_ in bands[-2:0:-1])+str(bands[0][1])+'\n\n'
src1+=f"""private def dividesAt (u q : ℕ) : Bool :=
  if {P} < q then true else if {bands[-2][0]} ≤ q then u % q == 0
  else if 2 ≤ q then u % (q ^ needed q) == 0 else true

"""+excerpt('private theorem join_blocks','private theorem divisions')
src1+=f"""private theorem divisions : every (dividesAt v) 17 0 = true := by
  rw [product]
  iterate 6 all_goals apply join_blocks
  all_goals decide +kernel

private theorem power_divides {{q : ℕ}} (hl : 2 ≤ q) (hu : q ≤ {P}) :
    q ^ needed q ∣ v := by
  have h := of_every 17 0 divisions q (Nat.zero_le q) (by omega)
  have hq' : ¬ {P} < q := by omega
  by_cases hq : {bands[-2][0]} ≤ q
  · simpa [dividesAt, needed, hq', hq, Nat.dvd_iff_mod_eq_zero] using h
  · simpa [dividesAt, hq', hq, hl, Nat.dvd_iff_mod_eq_zero] using h

private theorem band {{q b a k : ℕ}} (hq : q.Prime) (hb : b ≤ q) (hb1 : 1 < b)
    (ht : rateOK {P} {P} b (b * geom b a) k = true) (hdvd : q ^ a ∣ v) :
    nextRate v q < level {P} {P} := by
  have hden : b * geom b a ≤ q * sigma 1 (q ^ a) := by
    rw [← geom_eq hq]
    apply Nat.mul_le_mul hb
    clear ht hdvd
    induction a with
    | zero => exact le_rfl
    | succ a ih => exact Nat.succ_le_succ (Nat.mul_le_mul hb ih)
  have hpos : 0 < b * geom b a := Nat.mul_pos (by omega) (geom_pos b a)
  have hqpos : 0 < q * sigma 1 (q ^ a) := hpos.trans_le hden
  have hlog : 0 < log b := log_pos (by exact_mod_cast hb1)
  have hlog' : log b ≤ log q := log_le_log (by positivity) (by exact_mod_cast hb)
  have hcheck := rateOK_spec (by decide) hb1 (by decide) hpos ht
  refine lt_of_le_of_lt ((rate_antitone hq
    ((hq.pow_dvd_iff_le_factorization v_pos.ne').mp hdvd)).trans ?_) hcheck
  rw [rate_formula hq]
  unfold level
  push_cast
  have hgb := geom_pos b a
  have hbpos : 0 < b := by omega
  have hqp := hq.pos
  refine div_le_div₀ (log_nonneg (le_add_of_nonneg_right (by positivity))) ?_ hlog hlog'
  apply log_le_log (by positivity)
  apply add_le_add le_rfl
  apply one_div_le_one_div_of_le (by positivity)
  exact_mod_cast hden

theorem tail_rates {{q : ℕ}} (hq : q.Prime) : nextRate v q < level {P} {P} := by
  by_cases ht : {P+1} ≤ q
  · exact band (a := 0) (k := 0) hq ht (by decide) (by decide +kernel) (by simp)
  have hdvd := power_divides hq.two_le (by omega)
"""
hyps=[]
for q,a,m,z in bands[-2::-1]:
    if q!=2:
        src1+=f'  by_cases h{q} : {q} ≤ q\n'
        hyps.append('h'+str(q))
    src1+=f'  {"· " if q!=2 else ""}exact band (a := {a}) (k := {z}) hq {"h"+str(q) if q!=2 else "hq.two_le"} (by decide) (by decide +kernel)\n      (by simpa [needed, {", ".join(hyps)}] using hdvd)\n'
src1+=f"""
theorem prev_rate : nextRate (v / {P}) {P} = level {P} {P} := by
  have hp : Nat.Prime {P} := by norm_num
  have hpos : v / {P} ≠ 0 := by rw [product]; decide +kernel
  have hhi : ¬ {P} ^ 1 ∣ v / {P} := by rw [product]; decide +kernel
  rw [hp.pow_dvd_iff_le_factorization hpos] at hhi
  unfold nextRate
  rw [show (v / {P}).factorization {P} = 0 by omega, rate_formula hp]
  norm_num [level]

"""
src1+=excerpt('private theorem order_with_terminal','open A279609Product\n\nprivate theorem last_split')
src1+=f"""private theorem split_last : factors.dropLast ++ [{P}] = factors :=
  List.dropLast_append_getLast? {P} (show {P} ∈ factors.getLast? by decide +kernel)

theorem ordered : Ordered 12 (nextRate 6 2) factors ∧ GapTests 12 factors := by
  have h := verify_spec start factors records sound_start (fun _ h => trace_primes h) replay
  refine ⟨?_,h.2⟩
  have hv : 12 * factors.dropLast.prod * {P} = v := by
    unfold v
    conv_rhs => rw [← split_last, List.prod_append, List.prod_cons, List.prod_nil, Nat.mul_one]
    exact Nat.mul_assoc _ _ _
  have hu : 12 * factors.dropLast.prod = v / {P} := by rw [← hv, Nat.mul_div_cancel _ (by decide)]
  rw [← split_last]
  apply order_with_terminal
  · rw [split_last, initial_rate]
    exact h.1
  · intro q hq
    rw [hv, hu, prev_rate]
    exact tail_rates hq

theorem steps : Steps 12 factors :=
  (steps_of_checks factors (by decide : 0 < 12) (fun _ h => trace_primes h)
    ordered.1 ordered.2).2

end A279609Extended
#print axioms A279609Extended.steps
"""
(root/'Extended.lean').write_text(src1,encoding='utf8')
