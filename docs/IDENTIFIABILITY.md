# Identifiability: two-feature special case and a three-feature extension

Status: theory draft by an AI agent, written to answer the plan in `docs/THEORY.md`. It was revised after two adversarial math reviews (Phase 1 and a second round); the corrections are listed in §12. The researcher has **not yet independently reviewed** it. Every claim carries one of five labels:

- **Theorem / Proposition / Lemma / Corollary (proved)**: the proof is given here in full and the numerical script also checks it.
- **Counterexample**: an explicit pair (or family) of distinct parameters that give identical population probabilities. The proof is given and the script checks it.
- **Numerical evidence**: output of `experiments/theory/verify_identifiability.py` (pasted verbatim in §11). It covers only the stated designs and seeds and proves nothing in general.
- **Numerical evidence (pilot)**: computations on realised designs of the SPEC pushing simulator for pilot seeds 1000–1009 only, from `experiments/theory/simulator_rank.py` (outputs in `results/pilot/theory/`) or from the second reviewer's independent scratch scripts (named where used; not in the repository). It is local, at the true parameters, conditional on the realised design, and is not H1–H3 evidence.
- **Remark**: an interpretation or caveat. It is not a theorem.

Scope: the stated results cover only **population** identification. They concern the map from parameters to intervention probabilities on a fixed design. They say nothing about finite-sample recovery, estimator consistency or optimizer behaviour. The local results are **sufficient** conditions; they are not necessary. The global results hold only for the specific designs and regions stated. §§1–7 treat two features (the case SPEC asks for); §8 extends the local result, an explicit construction and the global result to the three features of the simulator; §9 states exactly what all of this does and does not cover for the simulator, and §9.1 summarises the rank and Cramér–Rao checks on realised pilot designs.

## 1. Setup and assumptions

**Model.** Rewards are two-dimensional and unit-norm: θ(φ) = (cos φ, sin φ), with θ⊥(φ) = dθ/dφ = (−sin φ, cos φ). The supervisor's expected policy is π_b = b π_C + (1−b) π_N, with known reference policies π_C and π_N. Define

- Δ(θ,b;s) = max_a Q_θ(s,a) − Σ_a π_b(a|s) Q_θ(s,a)
- p = σ(β(Δ − c))
- b_{k+1} = (1−α) b_k + α o_k

The unknown parameter is η = (φ, b0, α). Its parameter space is Θ = S¹ × [0,1] × [0,1].

A **design** D is a finite set of decision cells i = (s_i, k_i): a state and the episode in which it was seen. It comes with a fixed, observed outcome history o_0, …, o_{K−1} ∈ {0,1}. The belief b_{k_i}, and hence p_i, uses only the outcomes o_0, …, o_{k_i−1} that precede the cell's own episode. The **population map** is P_D(η) = (p_i(η))_{i∈D}. η* is **locally identifiable** if some neighbourhood U of η* satisfies P_D(η) ≠ P_D(η*) for every η ∈ U ∩ Θ with η ≠ η*. It is **globally identifiable on a set S** if no η ∈ S with η ≠ η* has P_D(η) = P_D(η*). Local identifiability of η* is weaker than **local injectivity** of P_D near η* (no two distinct points of U ∩ Θ share a value); Counterexample 3 separates the two.

Assumptions (used only where cited):

- **A0 (linear Q).** Q_θ(s,a) = θ·ψ(s,a), with known features ψ(s,a) ∈ ℝ² over a finite action set, and ψ does **not** depend on θ. For a short-horizon Q this holds when Q is evaluated under a fixed, θ-independent rollout (continuation) policy, as in the simulator (`docs/DESIGN.md` §3). If the continuation instead maximised over future actions under θ, Q would only be piecewise linear in θ, and A3 would also be needed for every inner argmax.
- **A1 (known quantities; sequential conditioning).** β > 0 and c ∈ ℝ are known (the matched setting of SPEC). ψ, π_C, π_N, the design cells and the outcome history are known. p_i(η) is the conditional probability of I_i given that decision's own past (the visited states, earlier interventions and the outcomes of earlier episodes). This is sequential conditioning, as in a partial likelihood. Identification is a property of the map η ↦ (p_i(η)) on the realised cells. It is **not** a model for I_i given future outcomes or states: interventions change the later states and the episode's own outcome o_k, so p_i is not the law of I_i given the full outcome history (§9 gives simulator evidence). What the transitions and outcomes reveal about η is ignored.
- **A2 (true recency update).** Beliefs follow the recency rule exactly, with the same α for every episode, including probe episodes.
- **A3 (unique, locally fixed argmax).** At every cell used in a rank argument, argmax_a Q_{θ*}(s_i,a) is unique. Q is continuous in φ, so the same action a*_i remains the strict maximiser on an open interval of φ around φ*. On that interval, max_a Q_θ = θ·ψ(s_i,a*_i) is analytic in φ.
- **A4 (interior where stated).** b0* ∈ (0,1). α* ∈ [0,1] is allowed, with the boundary handled by Lemma 4.

**Notation.** Write m_X(s) = Σ_a π_X(a|s) ψ(s,a) for X ∈ {C, N}. Let g(s) = ψ(s,a*) − m_N(s) be the novice regret vector and h(s) = m_C(s) − m_N(s) the reference-policy contrast. For cell i in episode k:

- w_i = g_i − b_k h_i
- x_i = θ⊥·w_i
- y_i = θ·h_i

Then **Δ_i = θ·w_i = θ·g_i − b_{k_i} θ·h_i**, which is affine in b. Since Δ only involves differences of Q under probability weights, adding a per-state constant vector to all ψ(s,·) leaves Δ unchanged.

**Remark (what a probe is in this model).** The supervisor's Δ depends on the state, θ and the belief. It does not depend on the robot's actual policy. A frozen-policy probe therefore enters the population map in two ways only: it makes identical states (identical g, h) recur in different episodes, and its outcomes enter the belief path. Any mechanism that makes a state recur has the same effect on the rank analysis.

## 2. Derivatives

**Lemma 1 (belief path; proved).** Let a_k = ∂b_k/∂b0 and d_k = ∂b_k/∂α. Then:

- b_k = (1−α)^k b0 + α Σ_{j<k} (1−α)^{k−1−j} o_j
- a_k = (1−α)^k
- d_k = Σ_{j<k} (1−α)^{k−1−j} (o_j − b_j), equivalently d_0 = 0 and d_{k+1} = (1−α) d_k + (o_k − b_k)

*Proof.* Differentiate the recursion b_{k+1} = (1−α)b_k + α o_k. With respect to b0 this gives a_{k+1} = (1−α)a_k with a_0 = 1. With respect to α it gives d_{k+1} = (1−α)d_k − b_k + o_k with d_0 = 0. Unrolling gives the stated sums. ∎

The α-sensitivity is therefore a discounted sum of **surprises** o_j − b_j. Special cases:

- **α = 0:** b_k ≡ b0, a_k = 1 and d_k = S_k − k b0, where S_k is the number of successes before episode k. The α-derivative is still present and is zero only when the empirical success rate of the first k outcomes equals b0.
- **α = 1:** b_k = o_{k−1} for k ≥ 1, a_k = 0 for k ≥ 1, and d_k = o_{k−1} − b_{k−1}. The b0 column is supported only on episode 0.
- **Interior b0:** if b0 ∈ (0,1) and α < 1, then b_k ∈ (0,1) for all k, because b_k is a convex combination with weight (1−α)^k > 0 on b0. Hence o_k − b_k ≠ 0 for every binary o_k.
- **When can o_k = b_k? (exact).** Only if b_k ∈ {0,1}, and then o_k must equal b_k. For α ∈ (0,1) all weights in the convex combination are positive, so b_k ∈ {0,1} iff b0 = o_0 = … = o_{k−1} ∈ {0,1}. The exact conditions for o_k = b_k are therefore:
  - α ∈ (0,1): b0 = o_0 = … = o_k ∈ {0,1};
  - α = 0: b_k = b0, so b0 = o_k ∈ {0,1};
  - α = 1 and k ≥ 1: b_k = o_{k−1}, so o_k = o_{k−1};
  - α = 1 and k = 0: b_0 = b0, so b0 = o_0 ∈ {0,1}.

**Lemma 2 (Jacobian; proved).** Under A0 and A3, for each cell i in episode k:

∂Δ_i/∂(φ, b0, α) = ( x_i, −y_i (1−α)^k, −y_i d_k ).

The logit Jacobian is β times this, and the probability Jacobian is β p_i(1−p_i) times it.

*Proof.* On the interval from A3, Δ_i = θ(φ)·ψ(s_i,a*_i) − Σ_a π_{b_k}(a|s_i) θ(φ)·ψ(s_i,a), with a*_i fixed. Differentiating in φ gives θ⊥·(ψ(a*) − m_{b_k}) = x_i. Differentiating in b gives −θ·(m_C − m_N) = −y_i. Apply the chain rule with Lemma 1. ∎

**Lemma 3 (rank equivalences; proved).** Let J_D be the |D|×3 Δ-Jacobian and suppose each cell has n_i ≥ 1 conditionally independent Bernoulli observations. Then rank(∂P_D/∂η) = rank(J_D). The Fisher information is I = β² J_Dᵀ diag(n_i p_i(1−p_i)) J_D, and rank I = rank J_D.

*Proof.* diag(β p_i(1−p_i)) has strictly positive entries because p_i ∈ (0,1). It is therefore invertible, and Jᵀ W J with W ≻ 0 has the rank of J. ∎

**Lemma 4 (full column rank ⇒ local identifiability and local injectivity, including α ∈ {0,1}; proved).** Assume A0 and A3 at every cell of D. If rank J_D(η*) = 3, then η* is locally identifiable. More strongly, P_D is injective on U ∩ Θ for some open U ∋ η*.

*Proof.* The formulas for Δ_i are polynomial in (b0, α) and analytic in φ near φ*. They therefore define a smooth extension Δ̃ on an open set of ℝ³, even for α < 0, α > 1 or b0 ∉ [0,1]. Pick three rows with a nonzero 3×3 minor; this is possible because rank J_D(η*) = 3. By the inverse function theorem, that 3-row sub-map is injective on an open U ∋ η*, so the full map Δ̃ is injective on U and so is its restriction to U ∩ Θ. Finally, p = σ(β(Δ−c)) is strictly increasing in Δ because β > 0. ∎

**Remark.** Lemma 4 gives local identification of the population map only. When α* or b0* is on the boundary, standard asymptotic-normality and χ² likelihood-ratio approximations do not apply to the MLE, even though identification holds.

**Remark (rank deficiency is not non-identification).** Lemma 4 is one-directional. rank J_D(η*) < 3 means only that Lemma 4 cannot be applied; it does not show that η* is unidentified (for example, x ↦ x³ is injective although its derivative vanishes at 0). A concrete case is in Proposition 2(c). Conversely, full rank everywhere does not give global identification (Counterexample 1). In this document, non-identification is claimed only where an explicit equivalent pair or family is given.

## 3. Local identifiability: sufficient condition with probes

**Theorem 1 (local identifiability; proved).** Assume A0–A3. Suppose the design contains three cells:

- (s_A, k) and (s_P, k), in the same episode k
- (s_Q, k+1), in the next episode

s_Q may equal s_P, which is a probe repeat. Evaluate x and y at η*. If

- (C1) x_A y_P − x_P y_A ≠ 0,
- (C2) y_Q ≠ 0,
- (C3) α* < 1 or k = 0, and
- (C4) o_k ≠ b_k*, which holds automatically when b0* ∈ (0,1) and α* < 1, or when k = 0 and b0* ∈ (0,1) (Lemma 1),

then the 3×3 minor of J_D formed by these rows equals

**det = (x_A y_P − x_P y_A) · y_Q · (1−α*)^k · (o_k − b_k*) ≠ 0,**

and η* is locally identifiable from P_D. If h(s_A) = 0, then y_A = 0, the row of A is (x_A, 0, 0) in every episode, and the cell (s_A, ·) may sit in any episode.

*Proof.* Write a = (1−α)^k and d = d_k. By Lemma 1, a_{k+1} = (1−α)a and d_{k+1} = (1−α)d + (o_k − b_k). By Lemma 2 the three rows are:

- r_A = (x_A, −y_A a, −y_A d)
- r_P = (x_P, −y_P a, −y_P d)
- r_Q = (x_Q, −y_Q(1−α)a, −y_Q d_{k+1})

First suppose y_P ≠ 0. Then r_A − (y_A/y_P) r_P = ((x_A y_P − x_P y_A)/y_P, 0, 0), so

det = ((x_A y_P − x_P y_A)/y_P) · (y_P y_Q)(a d_{k+1} − (1−α)a d) = (x_A y_P − x_P y_A) y_Q a (o_k − b_k).

Now treat the entries x_·, y_· as free variables. The determinant is a polynomial in them, and the identity holds on the dense set y_P ≠ 0, so it holds everywhere. Under C1–C4 every factor is nonzero, and Lemma 4 applies. ∎

**Corollary 1 (explicit construction; proved).** Use two concrete states:

- Calibration state s_A has actions with features {v, 0} and v = (1,0). Both reference policies take action 0, so h_A = 0 and g_A = v.
- Probe state s_P has actions with features {u, 0} and u = (0,1). π_C takes u and π_N takes 0, so g_P = h_P = u: the competent reference policy is optimal.

Observe s_A in any episode, and s_P in consecutive episodes k and k+1, for example two probe episodes of the same round. Then for every φ* ∈ (0, π/2), b0* ∈ (0,1) and α* ∈ [0,1) (α* ∈ [0,1] if k = 0):

- Δ_A = cos φ and Δ_{P,j} = (1−b_j) sin φ
- **det = −sin³φ* · (1−α*)^k · (o_k − b_k*) ≠ 0**

η* is therefore locally identifiable. Example: η* = (π/3, 0.3, 0.2), k = 0 and o_0 = 1 give det = −(√3/2)³·0.7 = −0.454663, which matches the script.

*Proof.* On (0, π/2), cos φ > 0 and sin φ > 0, so the argmax is the unique action u at s_P and v at s_A, and A3 holds. Then x_A = θ⊥·v = −sin φ, y_A = 0 and y_P = y_Q = θ·u = sin φ. Substitute into Theorem 1. ∎

**Remark (meaning of C1).** C1 says that within one episode, the two states' sensitivity vectors (∂Δ/∂φ, ∂Δ/∂b) are linearly independent: data from one belief level separates reward direction from belief level. C2–C4 then let the change in belief between consecutive episodes pin down α.

**Remark (how often C1 and C2 fail; proved).** Fix the design and (b0*, α*), and consider an arc of φ* on which every argmax is fixed. Write θ⊥ = Jθ with J the 90° rotation. Then x_A y_P − x_P y_A = θ*ᵀ S θ* with S = Jᵀ(w_A h_Pᵀ − w_P h_Aᵀ), a quadratic form in θ*, that is, a trigonometric polynomial of degree 2 in φ*. Such a form either **vanishes identically** (exactly when the symmetric part of S is zero) or has at most four zeros on the circle; if it vanishes on an open arc, it vanishes identically. Likewise y_Q = θ*·h_Q has at most two zeros **unless h_Q = 0**, in which case C2 fails for every φ*. Identically-zero cases occur, for example:

- s_A is a scaled copy of s_P (ψ_A = cψ_P with the same reference policies): then w_A = c w_P and h_A = c h_P, so x_A y_P − x_P y_A = c(x_P y_P − x_P y_P) = 0 for every φ*;
- h_A = h_P = 0 (neither state is belief-sensitive);
- h_Q = 0 (C2).

So C1 and C2 fail only for finitely many φ* **unless the relevant expression is identically zero**. In Corollary 1 they fail only where θ* ∥ v or θ* ⊥ u, which lie outside (0, π/2).

**Numerical evidence (§11, block 2).** Over 480 grid points, the closed-form minor matches numpy's determinant to within 3.3e−16. On 200 random 3-action designs, the general formula has a maximum relative error of 2.2e−16. All 64 grid cells with k ≥ 1 and α = 1 give |det| < 1e−12, as predicted. The scaled-copy design (s_A = 2 × s_P) gives max |det| = 7.3e−17 over 716 values of φ in [−π, π], and the h_Q = 0 design gives exactly 0.

## 4. Global identifiability

**Theorem 2 (global identifiability for the Corollary 1 design; proved).** Let the design consist of cells of s_A (in at least one episode) and s_P (in at least the consecutive episodes k and k+1), with an arbitrary outcome history. Let φ* ∈ (0, π/2) and b0* ∈ (0,1), and let α* ∈ [0,1) (or α* ∈ [0,1] when k = 0).

- (a) On the restricted space Θ₊ = (0, π/2) × [0,1] × [0,1], η* is globally identifiable.
- (b) On the full space Θ = S¹ × [0,1] × [0,1], η* is globally identifiable whenever α* > 0, that is, for α* ∈ (0,1), and also for α* = 1 when k = 0.
- (c) If α* = 0, the set of η ∈ Θ with P_D(η) = P_D(η*) is exactly {η*, (−φ*, 1−b0*, 0)}. This is Counterexample 1.
- (d) The flip in (c) is a property of this design, not of α* = 0. If the design also contains a second calibration state s_A2 with actions {(0,1), 0} and both reference policies on action 0 (so h = 0), then η* is globally identifiable on Θ for every admissible α*, including α* = 0.

*Proof.* Probabilities determine Δ because β is known. Write φ' for the angle of a candidate η' = (φ', b0', α'). By Lemma 1 and the hypotheses (b0* ∈ (0,1), and α* < 1 or k = 0), b_k* ∈ (0,1), so o_k ≠ b_k*.

*Case φ' ∈ (0, π/2):* this proves (a) and the first-quadrant part of (b) and (c).

1. Δ_A = cos φ', and cos is injective on this interval, so φ' = φ*.
2. Δ_{P,j} = (1−b'_j) sin φ*, so b'_j = b_j* for j = k and k+1.
3. The recursion gives b'_{k+1} − b'_k = α'(o_k − b'_k). With b'_k = b_k* and o_k ≠ b_k*, α' = (b_{k+1}* − b_k*)/(o_k − b_k*) = α*. This covers α' = 1 as well, so no separate case is needed.
4. If k = 0, then b0' = b'_0 = b0*. If k ≥ 1, then α* < 1 by hypothesis and b0' = (b_k* − α*Σ_{j<k}(1−α*)^{k−1−j} o_j)/(1−α*)^k = b0*.

*Case φ' in the closed second or third quadrant, or φ' = ±π/2:* cos φ' ≤ 0, so action 0 is a maximiser at s_A and Δ_A = 0 < cos φ*. No match.

*Case φ' = 0:* Δ_A = 1 ≠ cos φ*.

*Case φ' ∈ (−π/2, 0):* this is the fourth-quadrant part of (b) and (c).

1. Δ_A = cos φ' forces φ' = −φ*.
2. At s_P, θ'·u = −sin φ* < 0, so action 0 is optimal, g_P = 0 and Δ_{P,j} = −b'_j θ'·u = b'_j sin φ*. Matching requires b'_j = 1 − b_j* at j = k and k+1.
3. Substituting into b'_{k+1} = (1−α')b'_k + α' o_k gives α'(o_k + b_k* − 1) = α*(b_k* − o_k).
4. If α* > 0 (including α* = 1 when k = 0), the right side is nonzero because b_k* ∈ (0,1). Solving gives α' = −α*(1−b_k*)/b_k* when o_k = 1, and α' = −α* b_k*/(1−b_k*) when o_k = 0. Both are negative, which is impossible, so (b) follows.
5. If α* = 0, then α' = 0 and b0' = 1 − b0*. At α = 0 every P cell matches, in any episode, so (c) follows.

*Part (d):* Δ_{A2} = max(sin φ', 0) must equal sin φ* > 0, so sin φ' = sin φ*. Together with Δ_A = max(cos φ', 0) = cos φ* > 0 this gives φ' = φ*, and steps 2–4 of the first case finish the proof. ∎

**Theorem 2′ (general calibrate-then-difference; proved).** Let Φ be an arc on which, for every φ ∈ Φ and every design state, the argmax is unique and does not change with φ. Suppose the design contains:

- two calibration cells with h = 0 whose vectors g are linearly independent;
- belief-sensitive cells in consecutive episodes k and k+1 with θ·h ≠ 0 at φ*. These need not be the same state.

Then every η* ∈ Φ × (0,1) × [0,1) is globally identifiable on Φ × [0,1] × [0,1].

*Proof.* With the argmax fixed, (Δ_{A1}, Δ_{A2}) = (g_{A1}, g_{A2})ᵀ θ is a linear system that determines θ uniquely. Each belief-sensitive cell then gives b_j = (θ·g − Δ)/(θ·h). Recover α and b0 from b_k and b_{k+1} as in Theorem 2. ∎

**Proposition 1 (symmetry gives non-identification; proved).** Let R be an orthogonal reflection of ℝ². Suppose that for each design state s there exist a permutation σ_s of the actions and a vector κ_s such that

- Rψ(s,a) = ψ(s,σ_s(a)) + κ_s for all a, and
- π_X(σ_s(a)|s) = π_X(a|s) for X ∈ {C, N}.

Then Δ(Rθ, b; s) = Δ(θ, b; s) for all θ and b. Hence (φ, b0, α) and (φ_R, b0, α), where θ(φ_R) = Rθ(φ), are observationally equivalent for every outcome history.

*Proof.* Since Rᵀ = R, Q_{Rθ}(s,a) = θ·Rψ(s,a) = Q_θ(s,σ(a)) + θ·κ_s. The maximum over a is unchanged up to the additive constant θ·κ_s. By σ-invariance of π_b, so is the π_b-expectation, and the constant cancels in Δ. ∎

The proof uses only Rᵀ = R, so it also covers R = −I. In any dimension it holds verbatim for an orthogonal R if the condition is imposed on Rᵀψ. Special case: if all within-state feature differences are parallel to one direction e (the two features are effectively one feature), take R to be the reflection across e, σ = id and κ_s = Rψ(s,a₀) − ψ(s,a₀).

**Counterexample 1 (reward sign and belief flip at α = 0).** Use the Corollary 1 design with any number of P cells and any outcomes. Then η = (π/3, 0.3, 0) and η' = (−π/3, 0.7, 0) are observationally equivalent, and the Jacobian has full rank 3 at both. One explanation is "feature 2 is good and the supervisor distrusts the robot". The other is "feature 2 is bad and the supervisor trusts a policy that seeks it". Both give identical intervention probabilities.

This shows that local identifiability does not imply global identifiability. In this design at α = 0 (H3), the reward sign can be identified only with prior sign knowledge, such as Φ = (0, π/2), or with additional states: Theorem 2(d) shows that one more calibration state suffices. **Numerical evidence:** max|p − p'| = 0. A full-circle multistart (108 starts) finds exactly these two solutions at α = 0 and only the truth at α = 0.2. With the second calibration state added, it finds only the truth at α = 0. At α* = 1 with k = 0 (144 starts), it finds only the truth.

**Counterexample 2 (non-consecutive probes; interior parameters; the equivalence class has exactly three points).** Use the Corollary 1 states with cells A@0, P@0 and P@2 and o = (1, 0). Then b_1 = b0 + α(1−b0) and b_2 = (1−α)b_1 = b0 + α(1−2b0) − α²(1−b0), which is quadratic in α. Take η* = (π/3, 0.2, 0.25), so b* = (0.2, ·, 0.3). The set of η ∈ Θ with P_D(η) = P_D(η*) is exactly

{(π/3, 0.2, 0.25), (π/3, 0.2, 0.5), (−π/3, 0.8, 0.158312)}.

*Derivation (proved).* As in the proof of Theorem 2, Δ_A excludes the closed second and third quadrants, φ' = ±π/2 and φ' = 0.
- *First quadrant:* φ' = π/3, P@0 gives b0' = 0.2, and P@2 needs b'_2 = 0.3, i.e. 0.8α'² − 0.6α' + 0.1 = 0, whose roots are α' = 0.25 and 0.5.
- *Fourth quadrant:* φ' = −π/3, and (Theorem 2, step 2) the P cells need b'_j = 1 − b_j*, i.e. b0' = 0.8 and b'_2 = 0.7. That is 0.8 − 0.6α' − 0.2α'² = 0.7, i.e. 0.2α'² + 0.6α' − 0.1 = 0, with roots α' = (−3 ± √11)/2. Only α' = (√11 − 3)/2 = 0.158312 lies in [0,1].

So with non-consecutive probe cells the reward-sign flip occurs at an **interior** α* as well, not only at α* = 0 (contrast Theorem 2(b)). The Jacobian is full rank at all three points (|det| = 0.1299 at the first two and 0.4308 at the third), so each point is locally identified while the class is not a singleton. Adding the cell P@1 separates the first two (max|p − p'| = 0.17). Consecutive episodes are what Theorem 2 uses. **Numerical evidence (block 3):** max|p − p'| = 0 at the third point, and a 108-start full-circle multistart finds exactly these three solutions. The second reviewer's independent multistart found the same three.

**Counterexample 3 (feature-swap symmetric design: global non-identification; at the tie point, η* is identified but P_D is not locally injective).** Use two states and the cells T@0, P@0, P@1, P@2 with o = (1, 0, 1):

- State T has actions {(1,0), (0,1)}, and both reference policies are uniform over them.
- s_P uses u = (1,1)/√2.

*Global non-identification away from the mirror line.* Under R = feature swap, Proposition 1 applies. η = (0.5, 0.3, 0.2) and (π/2 − 0.5, 0.3, 0.2) are equivalent, and both are full rank.

*At the tie, η* = (π/4, 0.3, 0.2) is identified (proved).* Here θ* lies on the mirror line and state T has a tie. Δ_T(φ) = |cos φ − sin φ|/2 = |cos(φ + π/4)|/√2, which is zero only at φ ≡ π/4 (mod π). So P_D(η) = P_D(η*) forces φ ∈ {π/4, −3π/4}.
- At φ = π/4, θ·u = 1 and Δ_{P,j} = 1 − b_j, so b_0, b_1 and b_2 are matched. Then b0' = b0*, and α' = (b_1* − b_0*)/(o_0 − b_0*) = α* because o_0 = 1 ≠ 0.3.
- At φ = −3π/4, θ·u = −1, so action 0 is optimal at s_P and Δ_{P,j} = b'_j. Matching requires b'_j = 1 − b_j*. The fourth-quadrant computation of Theorem 2 (steps 3–4) then forces α' < 0 because α* = 0.2 > 0, which is impossible.

So η* is the unique preimage of P_D(η*) in Θ: it is locally, and in fact globally, identifiable.

*What fails is local injectivity.* For every small ε > 0, the distinct points (π/4 ± ε, 0.3, 0.2) are mirror images under Proposition 1 and have identical probabilities. Their common value differs from P_D(η*). Therefore P_D is not injective on any neighbourhood of η*. This is the "more strongly" conclusion of Lemma 4, and Lemma 4 does not apply at η* because Δ_T is not differentiable there (one-sided derivatives ±0.7071). The failure occurs although the Jacobian has full rank at every nearby non-tie point (smallest singular value about 0.52). Practically, P_D has no smooth local inverse at η*, so the smooth (Fisher-information) asymptotics are unavailable there, even though η* is identified.

**Numerical evidence (block 3).**
- The mirror pair gives max|p − p'| = 5.6e−17.
- The pairs (π/4 ± ε) collide for ε = 1e−1, 1e−2 and 1e−3 (max|Δp| ≤ 1.1e−16). Their distance from p(η*) is 3.3e−2, 3.0e−3 and 3.0e−4.
- A 288-start multistart over the full Θ finds only η*.
- On spheres of radius 1e−1, 1e−2 and 1e−3 around η* (20000 points each), min max|Δ(η) − Δ(η*)| is 3.2e−2, 3.3e−3 and 3.3e−4, which is positive.

## 5. Degeneracies

**Proposition 2 (rank drops; proved, with each case checked numerically in block 4).** In each case below, J_D has rank less than 3, or the minor of Theorem 1 vanishes. These are **rank statements**. By the remark after Lemma 4, they are not by themselves non-identification results. The "Identified?" column says what is known.

| Case | Mechanism | Rank | Identified? |
|---|---|---|---|
| (a) Indistinguishable references (π_C = π_N at every belief-sensitive state, or more generally h_i = 0 for all i) | belief does not enter Δ, so the b0 and α columns vanish | 1 | no: b0 and α do not enter P_D |
| (b) θ*·h_i = 0 for all i (policies differ only along θ⊥) | y_i = 0, so the belief columns vanish | 1 | not shown |
| (c) Calibration gap parallel to θ* (θ⊥·g_A = 0) and no other φ information | C1 fails | 2 | **yes** in the block-4 example (below) |
| (d) o_k = b_k*. Exactly when (Lemma 1): b0 = o_0 = … = o_k ∈ {0,1} (α ∈ (0,1)); b0 = o_k ∈ {0,1} (α = 0); o_k = o_{k−1} (α = 1, k ≥ 1); b0 = o_0 ∈ {0,1} (α = 1, k = 0) | minor contains (o_k − b_k) = 0 | 2 in the block-4 examples (b0 = o_0 = 1 at α = 0.2, and at α = 1 with k = 0) | no in the all-successes case b0 = 1 (Counterexample 4) |
| (e) α = 1 with no belief-sensitive cell in episode 0 | (1−α)^k = 0, so the b0 column vanishes | 2 | no: b0 does not enter P_D |
| (f) Belief-sensitive cells only in a single episode k | rows share one (a_k, d_k), so the belief block has rank ≤ 1; at k = 0, d_0 = 0 | 2 | no: (b0, α) enter only through the scalar b_k |
| (g) A state repeated within the same episode | identical rows add no rank | no gain | — |
| (h) Single repeated state, competent optimal (g = h), all successes | shown below | 2 | no (Counterexample 5) |

*Case (c) is identified despite rank 2 (proved).* Take the design A@0, P@0, P@1 with calibration vector v = θ* and η* = (π/3, 0.3, 0.2). Then Δ_A = max(θ·θ*, 0), which equals its true value 1 only at φ = φ*. The P cells then fix b_0 and b_1, and hence b0 and α (Theorem 2, steps 2–4). So η* is globally identifiable although rank J_D(η*) = 2. As in Counterexample 3, P_D is not locally injective near η*: the points φ* ± ε share Δ_A, and the beliefs can be adjusted to match the P cells. The script's 108-start multistart finds only η*.

Also verified:

- α = 0 is **not** degenerate. It gives rank 3, because d_k = S_k − k b0 ≠ 0.
- α* = 0.999 with probes at k = 3, 4 is **mathematically rank 3**: the minor −sin³φ (1−α)^3 (o_3 − b_3) is nonzero. The script reports rank 2 only because the smallest singular value, 8.7e−13, is below the relative rank tolerance 1e−9; this is a tolerance artefact.
  - The small singular value tracks the minor. The b0 column carries the factor (1−α)^k. Because o_3 = o_2 = 1, the excitation is o_3 − b_3 = (1−α)(o_2 − b_2) with o_2 − b_2 ≈ 1, so the minor scales as (1−α)^{k+1} = (1−α)^4.
  - Block 4 confirms this: sv_min = 8.7e−9, 8.7e−13 and 8.7e−17 at α = 0.99, 0.999 and 0.9999, against (1−α)^4 = 1e−8, 1e−12 and 1e−16. The closed-form minor matches |det J| exactly.
  - In practice, b0 and α are nearly unidentified there, even though the rank is full.

**Counterexample 4 (boundary b0 = 1 with all successes).** b_k ≡ 1 for every α, so (π/3, 1, 0.1) and (π/3, 1, 0.6) are exactly equivalent (rank 2). α is not identified at all.

**Counterexample 5 and Proposition 3 (repeated state without excitation; proved).** Suppose the competent policy is optimal at every design state (g_i = h_i) and all outcomes are successes. Then

Δ_i = (1−b0)(1−α)^{k_i} θ·g_i.

(φ, b0) enter only through the vector v = (1−b0)θ. They are therefore identified, locally, only if the vectors {g_i} span ℝ².

With a single repeated state, the family (φ', b0') satisfying (1−b0') θ(φ')·u = (1−b0) θ(φ)·u is a continuum of observationally equivalent parameters. Example: (π/3, 0.3, 0.2) and (π/4, 0.142679, 0.2) give max|p − p'| = 1.1e−16, and the Jacobian has singular values (3.10, 1.07, 9.8e−17). With mixed outcomes, the same single repeated state is full rank (smallest singular value 0.229).

So repeating a state does not guarantee rank. Conversely, a constant outcome history does not by itself destroy rank: Theorem 1 still applies with all successes when b0 is interior, because then o_k − b_k ≠ 0. What fails in Counterexample 5 is the combination of a single repeated state, an optimal competent policy and all successes.

**Proposition 4 (ties; proved).** If some cells have a tied argmax at η*, Δ is not differentiable there in φ, and Lemmas 2–4 do not apply to those cells. However, if the sub-design D′ ⊂ D of non-tied cells satisfies rank J_{D′}(η*) = 3, then η* is still locally identifiable from P_D, and P_D is locally injective near η*, because injectivity of a sub-vector of P_D implies injectivity of P_D. If the tie cells are the only source of φ information, Lemma 4 cannot be invoked. Counterexample 3 shows that local injectivity of P_D can then fail. In that example, η* itself is still identified, and we do not claim that a tie destroys local identifiability of η*.

## 6. Unknown β and/or c

This section covers what happens when β or c are fitted rather than known. It is outside Theorems 1–4.

**Proposition 5 (b0–c confounding; proved).** Suppose c is unknown, α* = 0, and θ*·h_i = y is the same for every cell (for example, every state has the same reference-policy contrast h). Then (φ, b0, 0, c) and (φ, b0+δ, 0, c − δy) are observationally equivalent for every δ with b0 + δ ∈ [0,1].

*Proof.* Δ_i − c = θ·g_i − b0 y − c, which depends on (b0, c) only through b0 y + c. ∎

**Numerical evidence:** the augmented Jacobian has rank 3/4 at α = 0 and 4/4 at α = 0.2 (smallest singular value 0.0153, so weakly conditioned). The exact equivalence check gives 0.

**Proposition 6 (β–b0–c confounding; proved).** Suppose β and c are unknown, α* = 0, and the competent policy is optimal at every cell (g_i = h_i). Then the logit is β(1−b0)θ·g_i − βc, and (β, b0, c) is equivalent to (β', 1 − β(1−b0)/β', βc/β') whenever these values are feasible. **Numerical evidence:** (4, 0.3, 0.5) and (5, 0.44, 0.40) give max|p − p'| = 2.2e−16. The augmented rank is 4/5 at α = 0 and 5/5 at α = 0.2.

**Remark.** The known-(β, c) results do not extend automatically to unknown β or c. The α > 0 full-rank cases above are numerical evidence only.

**Numerical evidence (exploratory; misspecified β/c; block 7).** The population-optimal η was fitted on a protocol-like toy design (generic, η* = (0.9, 0.3, 0.05)) with assumed β and c set to {0.5, 1, 2} × the true values. The data are generated with the true values; only the fitted model is misspecified, so no exact equivalence is involved and these are pseudo-true values.

*Seed 0, probe arm, full grid (36 starts):*

- In 8 of 9 cells, the pseudo-true direction stays within 0.005 rad of φ* (cos ≥ 0.99999). b0 and α absorb the misspecification instead.
  - b̂0 hits the lower bound 0 in the (0.5, 1), (0.5, 2) and (1, 2) cells.
  - b̂0 rises above b0* = 0.3 in (0.5, 0.5) at 0.39, (1, 0.5) at 0.71, (2, 0.5) at 0.75 and (2, 1) at 0.45.
  - α̂ ranges from 0 to 0.12, against α* = 0.05.
  - No simple monotone rule describes the b0 shifts across the grid. **The belief parameters are not interpretable under misspecified (β, c).**
- In the (2β, 2c) cell, the population optimum is the **reversed reward** (cos = −0.99995). It beats the best aligned local minimum by 43.9 nats over N = 6000 decisions.
  - φ̂ − φ* = −3.131 ≈ −π, so the reversal is approximately the **antipodal map** θ → −θ (φ → φ − π).
  - It is not the reflection φ → −φ of Counterexample 1, which here would give φ̂ − φ* = −1.8.
  - We have not analysed the mechanism.

*Seeds 0–5, both arms, cells with doubled assumed c (192 starts):*
- In the (2β, 2c) cell, the reversed reward is the global population optimum in **3 of 6 probe seeds** (gaps −43.9, −78.8, −118.0 nats) and **4 of 6 no-probe seeds** (−131.6, −133.6, −39.3, −228.4).
- In the (1β, 2c) cell, it is the global optimum in 1 of 6 no-probe seeds (seed 4, −33.4). In several other seeds the aligned optimum wins by only 3–11 nats.
- In the (0.5β, 2c) cell, it is never the global optimum (0 of 12).
- These counts reproduce the reviewer's independent check.

So the reversal is **not a one-seed fluke**. In this toy, over-assuming c (together with β) makes the reversed reward the pseudo-true optimum in about half the seeds, with or without probes. At large N one would expect a lowest-objective multi-start MLE to select it in those designs, but no finite-sample fits were run here. This matters directly for the core TA mismatch ablation (SPEC; `docs/DESIGN.md` §6.3, which already flags anti-aligned optima). It must be checked on the real simulator and must not be presented as a theorem.

## 7. Do probes help?

**Proposition 7 (probes are not necessary under correct specification; proved).** Theorem 1 allows s_Q ≠ s_P, so a different belief-sensitive state in episode k+1 identifies η* just as well as a probe repeat. Theorem 2′ likewise uses any belief-sensitive cells. When features, reference policies and the recency rule are all correct, probes are **not required** for local or global identifiability. Numerical check: with Q ≠ P, det = −0.521231.

**Proposition 8 (Fisher accounting; proved).** Fisher information adds over cells. Suppose a budget-matched probe design replaces a cell set R with a probe cell set P while keeping the outcome history fixed. Then I_probe = I − I_R + I_P.

- If I_P ⪰ I_R (Loewner order), every Cramér–Rao variance weakly decreases.
- If I_R ⪰ I_P, every Cramér–Rao variance weakly increases.
- Otherwise the effect depends on direction.

In particular, the change depends only on which cells are removed and which are added, not on whether the added states are repeats of earlier ones.

*Proof.* Additivity is Lemma 3 summed over independent cells. Matrix inversion is operator-monotone decreasing on positive-definite matrices. ∎

**Counterexample 6 (probes that remove identifiability; proved).** Take the full-rank design {A@0, P@0, Q@1} (Proposition 7). Replace Q@1 with a frozen-policy repeat of the calibration state, A@1. h_A = 0, so the result has belief-sensitive cells in only one episode (Proposition 2(f)), and the rank drops to 2. Fisher eigenvalues go from (0.727, 3.417, 6.611) to (0, 2.528, 6.810). Probes do not always help.

**Proposition 9 (what repetition does buy: robustness to per-state nuisance; proved).** Suppose the true Δ has an additional unknown additive per-state term e(s), for example from unmodeled state effects or feature misspecification.

- (a) If every distinct state occupies exactly one cell (no repeats), then for any η' the choice e'(s) = e(s) + Δ(η*; s,k) − Δ(η'; s,k) reproduces every probability, and η is completely unidentified.
- (b) For a state seen in episodes k ≠ k', the contrast Δ_{s,k} − Δ_{s,k'} = −(b_k − b_{k'})θ·h_s does not depend on e(s). With e profiled out, the information about η is the within-state-centred Fisher matrix.
- (c) If α* = 0, all contrasts vanish for every (φ, b0) with α = 0. Then only α itself is informed, and φ and b0 are unidentified even with probes.

*Proof.* (a) and (c) follow by substitution. (b) follows by subtraction and by profiling a free intercept per state. ∎

**Numerical evidence (block 5, nuisance).** On the generic design (seed 0), the profiled information is 0 without probes (relative norm 1e−33). It is also 0 for the fresh-state control (relative norm 1.4e−33 to 1.6e−33), which has no repeated states, as Proposition 9(a) predicts. With probes:

- α* = 0: rank 1. Only α is informed (SE 0.0026), and φ and b0 have SE of order 1e14.
- α* = 0.05: rank 3, with SE (φ, b0, α) = (0.26, 0.76, 0.016).
- α* = 0.3: the b0 SE is 2.3e5, effectively unidentified. The probe rounds are [2, 3, 9], so the first probe is at k ≥ 40, and (0.7)^40 ≈ 6e−7 means b0 has been forgotten.

**Numerical evidence (block 5, correctly specified; budget-matched; 20 seeds; outcomes held fixed across arms).**

*Design.* The design has 10 rounds × 20 episodes × 30 decisions. Every state has 3 actions with Gaussian features, scaled by 1 − 0.05·round in ordinary episodes. π_C is soft-optimal (τ = 3) under θ*, π_N is uniform, β = 4 and c = 0.5. Four arms fill the same 5 episodes of one round per third:

- **none**: ordinary episodes.
- **probe**: 5 matched trajectories at scale 1, replayed identically in every probe round, so the states repeat.
- **fresh** (control): states from the same distribution as the probe states (scale 1, same disagreement flag), drawn independently in each round, so nothing repeats.
- **fresh_rs** (control): like fresh, but at the ordinary round-matched scale.

*Table.* Values are medians over seeds of per-seed Cramér–Rao SE ratios for (φ, b0, α). "#probe<fresh" counts the seeds out of 20 in which probes give the smaller SE.

| Design | α* | probe/none | fresh/none | probe/fresh (#probe<fresh) | fresh_rs/none |
|---|---|---|---|---|---|
| generic (all states belief-sensitive) | 0 | (0.982, 0.993, 0.967) | (0.981, 0.995, 0.970) | (1.002, 1.000, 0.999) (8, 10, 11) | (0.998, 1.000, 1.000) |
| generic | 0.05 | (0.987, 0.998, 0.973) | (0.985, 0.999, 0.972) | (1.002, 0.998, 1.000) (9, 12, 12) | (0.997, 1.000, 0.999) |
| generic | 0.3 | (0.988, 1.000, 0.979) | (0.986, 1.000, 0.979) | (1.003, 1.000, 0.998) (8, 11, 11) | (0.997, 1.000, 1.002) |
| vanishing (π_C ≠ π_N only in round 0 and half of round 1) | 0 | (0.995, 0.510, 0.111) | (0.993, 0.507, 0.111) | (1.002, 1.003, 1.008) (8, 8, 9) | (1.008, 0.535, 0.152) |
| vanishing | 0.05 | (1.002, 0.911, 0.561) | (1.003, 0.926, 0.527) | (1.001, 1.000, 1.002) (8, 9, 9) | (1.011, 0.944, 0.706) |
| vanishing | 0.3 | (1.007, 0.997, 0.749) | (1.006, 0.999, 0.762) | (1.001, 1.000, 1.004) (8, 9, 8) | (1.013, 0.999, 0.838) |
| uninformative probes (probe states have h = 0) | 0 | (0.970, 1.044, 1.040) | (0.969, 1.044, 1.040) | (1.002, 1.000, 1.000) (8, 8, 8) | (0.987, 1.044, 1.040) |
| uninformative probes | 0.05 | (0.958, 1.031, 1.023) | (0.958, 1.031, 1.023) | (1.002, 1.000, 1.000) (8, 8, 8) | (0.979, 1.031, 1.023) |
| uninformative probes | 0.3 | (0.955, 1.000, 1.038) | (0.956, 1.000, 1.038) | (1.002, 1.000, 1.000) (8, 8, 8) | (0.977, 1.000, 1.038) |

*Reading the table.*

- **Repetition contributes nothing measurable here.** The fresh control, which repeats nothing, reproduces every probe/no-probe ratio. probe/fresh medians lie between 0.998 and 1.008 in all 9 rows, and probes beat the fresh control in only 8–12 of 20 seeds per parameter.
- **The generic 1–3% "probe gain" is a feature-scale artefact.** Probe states are drawn at scale 1 while ordinary states shrink with the round. With fresh states at the round-matched scale, the gain disappears (fresh_rs/none between 0.997 and 1.002). Against that control, probes "win" in 17–20 of 20 seeds, purely because of scale (block 5: probe/fresh_rs ≈ 0.97–0.99).
- **The large α gain in the vanishing design comes from where belief-sensitive states are placed.** It arises because the swap puts belief-sensitive states into later rounds that otherwise have none. Non-repeated states placed in the same slots do as well (fresh/none α ratio 0.111, 0.527 and 0.762). At matched scale, most of the gain remains (0.152, 0.706, 0.838); the rest is the scale effect.
- **The uninformative-probe pattern also comes from the states swapped in.** φ improves while b0 and α get worse, and the fresh control shows the same pattern.

This is what Proposition 8 predicts: under correct specification, the information change depends on **which states are swapped in** (whether they are belief-sensitive, their feature scale and the rounds they land in), not on repetition. At α* = 0 the CRB is a boundary approximation.

Exact version of the vanishing mechanism: when belief-sensitive cells appear only in episode 0 (A@0, P@0, Q@0), the smallest Fisher eigenvalue is 0. Swapping Q@0 for P@1 raises it to 0.761. By Theorem 1 with s_Q ≠ s_P, any belief-sensitive state at episode 1 would do the same; the repeat is not what matters.

**Numerical evidence (block 6, likelihood profiles; seed 0, α* = 0.05; arms none, probe and fresh).** Each profile is N × (population NLL − minimum), with N = 6000. Under a χ²₁ approximation, the 95% threshold is 1.92.

- Generic: the profiles are nearly identical in all three arms. At φ − φ* = −0.05 they are 5.35 (none), 5.42 (probe) and 5.38 (fresh). At α = 0.20 they are 71.9, 79.0 and 77.9.
- Vanishing, φ profile: unchanged by either swap.
- Vanishing, α profile:
  - Without probes it is **flat**: at most 1.26 over α ∈ [0, 0.12], below 1.92 up to α = 0.12, and 4.96 at α = 0.2.
  - With probes it is 2.97 at α = 0.02, 1.20 at α = 0.03 and 2.28 at α = 0.08.
  - With the fresh control it is 2.70, 1.07 and 2.05 at the same points.
  - In both swapped arms, the only grid points below 1.92 are α = 0.03 and 0.05.
  - The sharpening of the α profile is therefore reproduced by non-repeated states: it has the same state-selection explanation as block 5.

**Summary (labelled).**
- Under correct specification, probes are neither necessary (Proposition 7) nor always helpful (Counterexample 6; uninformative-probe numerics).
- In the toy designs, every Fisher-information and profile difference between the probe and no-probe arms is reproduced by a control that puts fresh, non-repeated states from the same distribution into the same episodes (blocks 5–6). The benefit therefore depends on **which states are swapped in** (belief-sensitive or not, their feature scale, which rounds they land in), not on repetition.
- Repetition has identifying value only under the per-state nuisance model of Proposition 9. There, designs without repeats (including the fresh control) carry zero information about η. Probes then identify α, identify φ and b0 only when α* > 0, and identify b0 only if it has not been forgotten.
- One full-rank example is not proof that probes generally help, and these designs are not the SPEC pushing simulator. The same pattern (small probe effects, reproduced by a fresh-state control) appears on realised pilot designs of the simulator (§9.1, Numerical evidence (pilot)).

## 8. Extension to three features (the simulator's dimension)

This section is a clearly separated extension. It keeps assumptions A0–A4, now with ψ(s,a) ∈ ℝ³ and θ ∈ S². All results here are labelled; the numerical checks are block 8.

**Setup.** Use the spherical chart θ(t, f) = (sin t cos f, sin t sin f, cos t), with polar angle t ∈ (0, π) and azimuth f. Write θ_t = ∂θ/∂t = (cos t cos f, cos t sin f, −sin t) and θ_f = ∂θ/∂f = (−sin t sin f, sin t cos f, 0). The chart is a diffeomorphism from (0, π) × (ℝ mod 2π) onto S² minus the poles, and θ_t × θ_f = sin t · θ. The unknown parameter is η = (t, f, b0, α), so the Jacobian has 4 columns. The simulator's θ* = (2,2,1)/3 has t* = arccos(1/3) ≈ 1.2310 and f* = π/4, far from the poles (sin t* = 0.943). Local identifiability in chart coordinates is therefore equivalent to local identifiability of (θ, b0, α) ∈ S² × [0,1]². The global statements below are phrased directly on S² and need no chart.

**Chart-free form.** The chart is a convenience, not part of the model. Let (e_1, e_2) be any orthonormal basis of the tangent plane at θ* with e_1 × e_2 = θ*, and use the projection chart θ(v) = (θ* + v_1 e_1 + v_2 e_2)/‖θ* + v_1 e_1 + v_2 e_2‖, whose derivative at v = 0 is (e_1, e_2). This chart is valid at every θ*, including ±e_3. `simulator_rank.py` uses it, with E = `diagnostics.tangent_basis(θ*)`. At θ*, the unit vectors along θ_t and θ_f are e_t = θ_t and e_f = θ_f / sin t, so the (t, f) Jacobian equals the orthonormal-frame Jacobian with its f-column multiplied by sin t*.

With w_i = g_i − b_k h_i and y_i = θ·h_i as before, Lemma 2 becomes (same proof):

∂Δ_i/∂(t, f, b0, α) = ( θ_t·w_i, θ_f·w_i, −y_i (1−α)^k, −y_i d_k ).

Lemma 4 holds verbatim with 4 rows and a nonzero 4×4 minor. The extension Δ̃ is analytic in (t, f) and polynomial in (b0, α).

**Theorem 3 (local identifiability, three features; proved).** Assume A0–A3 with three features. Suppose the design contains four cells:

- (s_1, k), (s_2, k) and (s_3, k), in the same episode k
- (s_Q, k+1), in the next episode

Let M be the 3×3 matrix with rows (θ_t·w_i, θ_f·w_i, y_i), i = 1, 2, 3, evaluated at η*, and let M_on be the same matrix in an orthonormal frame, with rows (e_1·w_i, e_2·w_i, y_i). If

- (C1′) det M_on ≠ 0, equivalently det M ≠ 0 when θ* ≠ ±e_3,
- (C2) y_Q ≠ 0,
- (C3) α* < 1 or k = 0, and
- (C4) o_k ≠ b_k* (automatic under the conditions in Theorem 1),

then the 4×4 minor of these rows (in the order 1, 2, 3, Q) in the projection chart is

**det J₄^on = (1−α*)^k · (o_k − b_k*) · y_Q · det M_on ≠ 0,**

and η* is locally identifiable, with P_D locally injective near η*. Away from the poles, the same minor in the (t, f) chart is det J₄ = (1−α*)^k (o_k − b_k*) y_Q det M = sin t* · det J₄^on. Moreover,

**det M_on = Σ_cyc (θ*·h_i) (θ*·(w_j × w_l)), and det M = sin t* · det M_on,**

where the sum runs over the cyclic permutations (i, j, l) of (1, 2, 3). The condition C1′ in the form det M_on ≠ 0 does not depend on a chart (any other positively oriented orthonormal frame is a rotation of (e_1, e_2) in the tangent plane, which leaves det M_on unchanged). A cell with h_i = 0 has row (θ_t·g_i, θ_f·g_i, 0, 0) in every episode, so it may sit in any episode.

*Proof.* This is the special case λ = (b0, α) of Proposition 10 below, for which det ∂(b_k, b_{k+1})/∂λ = a_k d_{k+1} − d_k (1−α) a_k = (1−α)^k (o_k − b_k) by Lemma 1.

For the formula for det M, expand along the third column: det M = Σ_i (−1)^{i+3} y_i m_i, where m_i is the 2×2 minor of the other two rows. For rows j < l, the Binet–Cauchy identity (a·c)(b·d) − (a·d)(b·c) = (a×b)·(c×d) gives m = (θ_t·w_j)(θ_f·w_l) − (θ_f·w_j)(θ_t·w_l) = (θ_t × θ_f)·(w_j × w_l) = sin t · θ·(w_j × w_l). The signs (−1)^{i+3} turn the three terms into the cyclic sum. The same computation with (e_1, e_2) in place of (θ_t, θ_f) uses e_1 × e_2 = θ* and gives det M_on without the factor sin t. Lemma 4 (4-row version, in either chart) finishes the proof. ∎

**Remark (the sin t factor is a chart artefact; numerical evidence, block 8).** The factor sin t* in det M and det J₄ comes from the (t, f) chart, whose f-direction degenerates at the poles. It says nothing about identifiability. Theorem 3 in (t, f) form can never certify identification at θ* = ±e_3, but the chart-free form can. In the Corollary 2 design with f = π/4, b0 = 0.3, α = 0.2, k = 0 and o_0 = 1, at t = 0.01 the chart determinant is 7.0e−3 and the orthonormal-frame determinant is 0.70 (= 0.7 cos³ t); at t = 0.001 they are 7.0e−4 and 0.70. The smallest singular values are 1.0e−2 against 0.51, and 1.0e−3 against 0.51. (In that design the calibration gaps also shrink as t → 0, because θ*_1, θ*_2 → 0.) Block 8 also checks the chart-free formula for det J₄ by finite differences in the projection chart on 200 random designs, 50 of them with θ* = e_3 exactly. **Recommendation:** do rank and conditioning checks in an orthonormal tangent frame (as `simulator_rank.py` does), not in raw (t, f) coordinates.

**Remark (meaning and genericity of C1′; proved).** C1′ says that at the belief level of episode k, the three cells' sensitivity vectors in (tangent direction of θ, b) space are linearly independent. Two tangent directions and the belief level must be separated within one episode, so this particular sufficient condition uses three same-episode cells instead of two. Three same-episode cells are **sufficient, not necessary** for rank 4: designs with one cell per episode can have full rank, because the belief rows (a_k, d_k) differ across episodes. **Numerical evidence (block 8):** with K = 4 episodes and one random 3-action cell in each, all 200 random designs have rank 4 in the orthonormal frame (median smallest singular value 0.06); the second reviewer's independent script found 198/198 with median 0.062.

On a region of S² on which every argmax is fixed, and for fixed (b0*, α*), det M_on = θ*ᵀ S θ* with S = Σ_cyc h_i (w_j × w_l)ᵀ. This is a quadratic form in θ*. It either vanishes identically (exactly when the symmetric part of S is zero) or vanishes on a **measure-zero** subset of S², which may be empty, two antipodal points, a great circle, a pair of great circles or a conic curve, depending on the signature of the symmetric part of S. It cannot vanish on an open subset without vanishing identically. Likewise, y_Q = θ*·h_Q vanishes on a great circle unless h_Q = 0. So in three features, the failure set of C1′ and C2 is measure-zero but need not be finite, unless the expression is identically zero. Identically-zero cases include h_1 = h_2 = h_3 = 0 and the case of block 8 below.

**Corollary 2 (explicit construction, three features; proved).** Use three concrete states, with e_1, e_2, e_3 the standard basis:

- Calibration states A1 and A2 have actions {e_1, 0} and {e_2, 0}. Both reference policies take action 0, so h = 0 and g = e_1, e_2.
- Probe state P has actions {e_3, 0}. π_C takes e_3 and π_N takes 0, so g_P = h_P = e_3: the competent policy is optimal.

Observe A1 and A2 in any episodes, and P in consecutive episodes k and k+1. Then for every θ* in the open positive orthant (θ*_1, θ*_2, θ*_3 > 0), b0* ∈ (0,1) and α* ∈ [0,1) (α* ∈ [0,1] if k = 0):

- Δ_{A1} = θ_1, Δ_{A2} = θ_2 and Δ_{P,j} = (1 − b_j) θ_3 = (1 − b_j) cos t
- det M = sin t* cos² t*
- **det J₄ = (1−α*)^k · (o_k − b_k*) · sin t* · cos³ t* ≠ 0**

η* is therefore locally identifiable. Worked example at the simulator's θ* = (2,2,1)/3, with b0* = 0.3, α* = 0.2, k = 0 and o_0 = 1: det = 0.7 · (√8/3) · (1/27) = 0.024443, which matches the script.

*Proof.* In the open positive orthant, each state's argmax is unique (e_j against 0), so A3 holds. The only belief-sensitive row among the three same-episode cells is P's, with y_P = θ·e_3 = cos t. So the cyclic sum is (θ·e_3)(θ·(e_1 × e_2)) = θ_3² = cos² t, and det M = sin t cos² t. Also y_Q = cos t. Substitute into Theorem 3. ∎

**Theorem 4 (global identifiability for the Corollary 2 design; proved).** Let the design consist of cells of A1 and A2 (each in at least one episode) and P (in at least the consecutive episodes k and k+1), with an arbitrary outcome history. Let θ* be in the open positive orthant, b0* ∈ (0,1), and α* ∈ [0,1) (or α* ∈ [0,1] when k = 0). Let S²₊ denote the open positive orthant of S².

- (a) On S²₊ × [0,1]², η* is globally identifiable.
- (b) On S² × [0,1]², η* is globally identifiable whenever α* > 0.
- (c) If α* = 0, the set of η with P_D(η) = P_D(η*) is exactly {η*, ((θ*_1, θ*_2, −θ*_3), 1 − b0*, 0)}: the reflection through the e_1–e_2 plane together with the belief flip. This is the three-feature analogue of Counterexample 1.
- (d) If the design also contains a third calibration state A3 with actions {e_3, 0} and h = 0, then η* is globally identifiable on S² × [0,1]² for every admissible α*, including α* = 0.

*Proof.* Probabilities determine Δ. Let η' = (θ', b0', α') match.

1. Δ_{A1} = max(θ'_1, 0) must equal θ*_1 > 0, so θ'_1 = θ*_1. Likewise θ'_2 = θ*_2. Unit norm then gives θ'_3 = ±θ*_3 ≠ 0.
2. If θ'_3 = θ*_3, then θ' = θ*. The P cells give b'_j = b_j* for j = k and k+1, and steps 3–4 of Theorem 2 give α' = α* and b0' = b0*. Here b_k* ∈ (0,1), so o_k ≠ b_k*.
3. If θ'_3 = −θ*_3 < 0, then action 0 is the unique maximiser at P. So g = 0, h = e_3 and Δ_{P,j} = −b'_j θ'_3 = b'_j θ*_3. Matching (1 − b_j*) θ*_3 requires b'_j = 1 − b_j* at j = k and k+1. Steps 3–5 of Theorem 2's fourth-quadrant case apply word for word. If α* > 0, they force α' < 0, which is impossible. If α* = 0, they give α' = 0 and b0' = 1 − b0*, and every P cell then matches.

This proves (a), (b) and (c). For (d), Δ_{A3} = max(θ'_3, 0) = θ*_3 > 0 excludes θ'_3 = −θ*_3. ∎

**Theorem 2′₃ (calibrate-then-difference, three features; proved; global only relative to a fixed-argmax region).** Let R ⊂ S² be a set on which, for every θ ∈ R and every design state, the argmax is unique and does not change with θ. Suppose the design contains:

- three calibration cells with h = 0 whose vectors g_1, g_2, g_3 (fixed on R) are linearly independent;
- belief-sensitive cells in consecutive episodes k and k+1 with θ*·h ≠ 0. These need not be the same state.

Then every η* ∈ R × (0,1) × [0,1), and also η* ∈ R × (0,1) × [0,1] when k = 0, is globally identifiable **on R × [0,1]²**. Nothing is claimed about candidates θ' ∉ R, where the argmaxes differ; Theorem 4 shows that such candidates can be the problem (the flip in Theorem 4(c) lies outside S²₊).

*Proof.* For θ' ∈ R the calibration cells give Δ_{A_i} = θ'·g_i, because h = 0 and the argmax is fixed. The 3×3 system (g_1, g_2, g_3)ᵀ θ' = (Δ_{A_1}, Δ_{A_2}, Δ_{A_3}) has a unique solution, so θ' = θ*. Each belief-sensitive cell then gives b'_j = (θ*·g − Δ)/(θ*·h) for j = k, k+1, so b'_k = b_k* and b'_{k+1} = b_{k+1}*. By Lemma 1 and the hypotheses, b_k* ∈ (0,1), so o_k ≠ b_k*, and steps 3–4 of Theorem 2 give α' = α* and b0' = b0*. ∎

**Proposition 10 (general two-parameter belief families, including Beta-Bernoulli; proved).** Replace the recency rule by any belief family b_k = b_k(λ), smooth in λ ∈ Λ ⊂ ℝ² open. Write B_k = ∂(b_k, b_{k+1})/∂λ, a 2×2 matrix. Under A0, A1 and A3, for the four cells of Theorem 3,

**det J₄ = y_Q · det M · det B_k,** and likewise det J₄^on = y_Q · det M_on · det B_k in the projection chart.

*Proof.* Rows 1–3 are (θ_t·w_i, θ_f·w_i, −y_i β_k), and row Q is (…, −y_Q β_{k+1}), where β_j = ∇_λ b_j is a row vector. Suppose β_{k,1} ≠ 0. Subtract (β_{k,2}/β_{k,1}) × column 3 from column 4; this does not change the determinant. Column 4 becomes 0 in rows 1–3 and −y_Q det B_k / β_{k,1} in row Q. Expanding along column 4 gives (−y_Q det B_k/β_{k,1}) · det[θ_t·w_i, θ_f·w_i, −y_i β_{k,1}] = (−y_Q det B_k/β_{k,1}) · (−β_{k,1} det M). The identity is polynomial in the free entries, so it extends to β_{k,1} = 0. The argument never uses what the first two columns are, so it holds verbatim with (e_1·w_i, e_2·w_i) in place of (θ_t·w_i, θ_f·w_i). ∎

- *Recency:* det B_k = (1−α)^k (o_k − b_k), which gives Theorem 3.
- *Beta-Bernoulli:* λ = (m0, s) with s > 0, and b_k = (s m0 + S_k)/(s + k). Then ∂b_k/∂m0 = s/(s+k) and ∂b_k/∂s = (k m0 − S_k)/(s+k)². A direct computation, using S_{k+1} = S_k + o_k and s m0 + S_k = (s+k) b_k, gives

  **det B_k = s (b_k − o_k) / ((s+k)(s+k+1)²),**

  which is nonzero whenever m0 ∈ (0,1), since then b_k ∈ (0,1). So a *correctly specified* Beta-Bernoulli model with unknown (θ, m0, s) satisfies the same local sufficient condition, C1′ and C2.
- *Beta-Bernoulli as a recency rule:* b_{k+1} = (1 − α_k) b_k + α_k o_k with the decaying rate α_k = 1/(s+k+1). So the Beta-Bernoulli rule is a recency rule with a time-varying rate, and the study's estimator C, which assumes a constant α, is misspecified for it. Proposition 10 says nothing about C's pseudo-true parameter.

**Numerical evidence (block 8).**

- *Jacobian and shared code.* The analytic 4-column Jacobian matches central finite differences to 4.5e−10, for recency and Beta-Bernoulli beliefs. Δ matches `supervisor_belief_drift.model.delta`, the shared generator/estimator primitive fed by `model.recency_path` and `model.betabern_path`, to 4.4e−16.
- *Closed forms on 300 random 3-action designs.* The cyclic formula for det M has maximum relative error 8.4e−16, Theorem 3's det J₄ 5.6e−16 and Proposition 10's Beta-Bernoulli det J₄ 1.4e−17.
- *Corollary 2 grid.* Over 1440 grid points, the closed form matches to 1.1e−16. The minimum |det| over points with k = 0 or α < 1 is 4.5e−6 > 0. All 192 points with k ≥ 1 and α = 1 give |det| < 1e−12.
- *Worked example.* At θ* = (2,2,1)/3, det = 0.024443, with singular values (1.00, 0.94, 0.19, 0.13).
- *Theorem 4, full-sphere multistart (234 starts).*
  - α* = 0.2: only the truth.
  - α* = 0: exactly the truth and ((2/3, 2/3, −1/3), 0.7, 0).
  - α* = 0 with A3 added: only the truth.
- *Rank drops.*
  - Replacing A2 by {2e_1, 0} makes θ·(g_{A1} × g_{A2}) = 0, so the cyclic sum vanishes identically and the rank is 3/4.
  - With belief-sensitive cells only in episode 0, the rank is 3/4.
- *Simulator-shaped random design.* This is **not** the simulator: 40 episodes × 10 steps, 6 actions, the simulator's fixed novice policy, a competent policy with 0.75 on a random mode, and 70 of 400 steps made ineligible as if by a budget, leaving 330 eligible cells.
  - At θ* = (2,2,1)/3 the 4-column Jacobian has full rank 4/4, under the recency model (smallest singular value 1.88) and under the Beta-Bernoulli model (0.068).
  - β p(1−p) J matches finite differences of `model.intervention_prob` to 2.1e−10.
- *Chart artefact and chart-free Theorem 3 (second review).* In the Corollary 2 design, the (t, f) determinant shrinks like sin t as t → 0 while the orthonormal-frame determinant stays at 0.7 cos³ t (remark after Theorem 3). The chart-free formula for det J₄ in the projection chart matches central finite differences (maximum relative error 2.5e−10) on 200 random designs, 50 of them with θ* = e_3 exactly.
- *One cell per episode.* With K = 4 episodes and one random cell in each, all 200 random designs have rank 4 in the orthonormal frame (median smallest singular value 0.0595, minimum 9.8e−4), so C1′'s three same-episode cells are sufficient, not necessary.

## 9. Relation to the simulator

This section states exactly what the results above do and do not cover for the SPEC pushing simulator (`docs/DESIGN.md` §3). In short, the theorems are conditional statements about population intervention probabilities on a given set of eligible decision cells. They cover the matched recency cells locally, and only as a rank condition to be checked on realised designs; §9.1 reports that check on pilot designs. They do not cover the H1 cell, the mismatch grid or the robustness supervisors.

**What maps exactly.**
- *Same Δ.* The simulator's Δ is the shared `model.delta`, Δ = max_a θ·ψ_a − θ·μ_nov − b θ·(μ_comp − μ_nov). This is the Δ used here, with g(s) = ψ(s,a*) − μ_nov and h(s) = μ_comp − μ_nov (block 8 checks this to 4.4e−16).
- *Dimension and reward.* There are three features, θ ∈ S², and θ* = (2,2,1)/3 lies in the open positive orthant, away from the chart's poles.
- *A0 (linear Q).* It holds by construction: ψ is a 5-step discounted feature sum under the fixed, θ-independent competent-heuristic continuation.
- *A1 (known β and c).* It holds in the matched cells.
- *A2 (true recency update).* It holds for the `recency` supervisor, with beliefs updated after every episode including probes, which is what the theory assumes.

**What is covered, and how.**
- *Theorem 3, Lemma 4 and Lemma 3.* These apply to `recency`-generated data with matched β and c. They give local identifiability of (θ, b0, α) whenever the **realized** eligible design contains three cells in one episode with det M_on ≠ 0 and a belief-sensitive cell in the next episode (and C3, C4). More generally, Lemma 4 needs only rank 4 of the eligible-row Jacobian, which need not come from three same-episode cells.
- *Corollary 2 and Theorem 4 do not apply to the simulator.* They use calibration states with h = m_C − m_N = 0, i.e. states where the supervisor's expected action value does not depend on the belief. The simulator has no such states: π_comp (0.75 on the heuristic mode) and π_nov (fixed [0.40, 0.10, 0.10, 0.10, 0.05, 0.25]) differ at every state. **Numerical evidence (pilot; second reviewer's script `rev_sim.py`):** on the realised designs it checked, min ‖h‖ = 0.024–0.031, so no cell has h = 0. About 1% of cells have |θ*·h| < 1e−3. The explicit construction shows that the sufficient condition is **feasible** in three features; it is not how the simulator satisfies it.
- *The simulator's own designs: checked (§9.1).* On all 480 realised pilot designs of `simulator_rank.py`, the eligible-row 4-column Jacobian has full rank 4 at the truth. The second reviewer's independent check (`rev_sim.py`) also found Theorem 3's sufficient condition in 199 of 199 consecutive-episode pairs per seed (198 of 199 in two budget-3 seeds): some triple of cells in episode k has |det M| > 1e−6 (among up to 300 sampled triples), and episode k+1 has a cell with |θ*·h| > 1e−3. This is **Numerical evidence (pilot)**, local and at the truth only. It is not a proof for other seeds or conditions.
- *A3 on the simulator, and how big the neighbourhood is.* No eligible cell is tied at θ*. The smallest top-2 Q gap over all 480 units is 7.6e−6 (per-seed minima 2.5e−5 to 5e−4 in the reviewer's cells), and at most 0.09% of decisions in any unit have a gap below 1e−4. Small gaps matter for the **size** of the neighbourhood U in Lemma 4, not for whether it exists. By Cauchy–Schwarz, the argmax at cell i stays fixed for ‖θ − θ*‖ < γ_i / L_i, where γ_i is the gap and L_i = max_{a ≠ a*} ‖ψ(s_i,a*) − ψ(s_i,a)‖. So the region on which the frozen-argmax formulas, and hence the local injectivity of Lemma 4, are guaranteed can be very small. We have not computed L_i. Proposition 4 suggests a remedy that we have **not** checked: if the sub-design of cells with gap above some γ still has rank 4, the guaranteed region is governed by γ instead.
- *No global result.* No global result is available for the simulator: its argmax switches across S², and the calibration cells of Theorems 2′ and 2′₃ do not exist there.

**Executed interventions changing states.** An intervention executes argmax Q_θ*, which changes the later states, the episode's outcome and therefore later beliefs.
- *The model still holds per decision, sequentially.* Each decision's probability given its own past (states, earlier I in the run, outcomes of earlier episodes) is p(s_t, b_k; η*), because the supervisor's choice at step t depends only on the current state, the episode belief and fresh randomness. The estimators' likelihood is the product of these conditionals, a partial likelihood. It deliberately ignores what the transitions reveal (post-intervention states reveal argmax Q_θ*; `docs/DESIGN.md` §4.2).
- *p_i is not the law of I_i given future outcomes.* Interventions change o_k, so conditioning on the episode's own outcome (or later ones) changes the distribution of I_i. **Numerical evidence (pilot; second reviewer's script `rev_cond.py`, rerun by the theory agent and by the verifier with identical output):** pooled over pilot seeds 1000–1009 (recency, b0 = 0.2, α = 0.05, unlimited budget, no probes; 51857 eligible cells), mean(I − p) is −0.01043 (z = −4.1, n = 15610) in cells whose own episode failed and +0.00304 (z = +2.1, n = 36247) in cells whose episode succeeded, against −0.00101 (se 0.00127) overall.
- *So the theorems apply in the sequential sense.* They are statements about the map η ↦ (p_i(η)) on the realised cells, where each p_i uses only that decision's past (A1). The realised design itself is random and depends on η*.
- *What they do not say.* They do not say how often a realised design satisfies the conditions. They give no consistency or asymptotic theory for this adaptively generated design. They do not address the matched-prefix structure of probes (probe states repeat only until the first intervention).

**Budget eligibility.** Forced non-interventions are not choices and are not cells: they carry no information about η and are excluded, consistent with `data.py`. Eligibility is a function of earlier observed I in the episode, so the eligible cells keep the model's sequential conditional probability. **Within one run**, eligibility only removes cells, and removing rows cannot increase rank, so all conditions must be checked on eligible cells only. **Across conditions**, a budgeted design is **not** a row-subset of the unlimited one: the budget changes which interventions are executed, and therefore the trajectories, outcomes and beliefs. For example (second reviewer, seed 1000, recency b0 = 0.2, α = 0.05), budget 3 gives 5235 decision rows with success rate 0.64, against 5208 rows and 0.74 unlimited. Rank must therefore be checked on each budgeted design itself. `simulator_rank.py` does this for budget 3 (rank 4 in every unit, §9.1); budget 6 has not been checked.

**What is not covered.**
- *Beta-Bernoulli generator (the primary H1 cell).* Estimator C assumes a constant-α recency rule, whereas Beta-Bernoulli is a recency rule with decaying rate 1/(s+k+1) (Proposition 10). C is therefore misspecified. Nothing here describes its pseudo-true reward direction, or whether that direction is closer to θ* than estimator A's. Proposition 10 shows only that a correctly specified Beta-Bernoulli model would satisfy the same local sufficient condition. **Numerical evidence (pilot; second reviewer's `rev_sim.py`):** a correctly specified (θ, m0, s) model with m0 = 0.5, s = 2 has rank 4 on the realised designs, but the smallest Δ-Jacobian singular value is only 0.057–0.160 and the smallest Fisher eigenvalue 0.035–0.40, so the prior strength s is only weakly identified.
- *Mismatched β/c (the TA's core grid).* Not covered. The toy numerics of §6 show that over-assumed c can make the reversed reward the pseudo-true optimum in about half the seeds. Propositions 5–6 show exact b0–c and β–b0–c confounding at α* = 0 when β or c are free.
- *Robustness supervisors.* Threshold-fatigue (deterministic choice, time-varying cost) and lapses (unobserved forced zeros, a mixture likelihood) violate the choice model and are not covered.
- *Ties.* The simulator uses a hard max with first-argmax tie-breaking. A3 must hold at the cells used in the rank check: `docs/DESIGN.md` §5.3 logs the near-tie fraction. At exact ties, Lemma 2 fails (Proposition 4, Counterexample 3). On the pilot designs there are no exact ties, but the gaps can be small (above).
- *Probes and H2.* Under correct specification, repetition per se adds no information (§7). §7 holds the outcomes fixed; in the simulator, probe episodes also change the outcome history, and so the belief path and the excitation o_k − b_k that enters every belief column. Any H2 effect in the simulator would therefore come from which states the probe policy visits and when, **and through the outcomes they produce**. Only an unmodeled per-state effect (Proposition 9) would give repetition identifying value. On the pilot designs, probes change the Cramér–Rao SEs by at most a few percent, and a fresh-state control reproduces these changes to within a few percent (§9.1).
- *H3 cells (α* = 0).* These are boundary points. Local identification via Lemma 4 still holds where the rank condition holds (rank 4 in every pilot unit at α* = 0, §9.1), but the standard MLE asymptotics do not. The sign-and-belief flip of Counterexample 1 and Theorem 4(c) is design-specific; whether the simulator admits any exact flip has not been analysed.
- *Finite samples.* No finite-sample, optimisation or held-out-prediction statements are made, and the shadow evaluation episodes play no role in the theory.

### 9.1 Numerical evidence on the simulator (pilot)

**Numerical evidence (pilot).** Source: `.venv/bin/python experiments/theory/simulator_rank.py --workers 10`, with outputs in `results/pilot/theory/` (`tables.txt`, `simulator_rank_*.csv/json`, `crb_vs_empirical*.csv`, `manifest.json`). It covers the recency supervisor with matched β = 10, c = 0.5, at α* ∈ {0, 0.05, 0.3} × b0* ∈ {0.2, 0.8} × budget {unlimited, 3} × pilot seeds 1000–1009 × 4 arms, i.e. 480 realised designs. All quantities are population quantities at the true parameters, with the true argmax frozen, conditional on the realised eligible design (sequential conditioning, A1). θ uses the orthonormal projection chart of §8 with E = `diagnostics.tangent_basis(θ*)`. G = ∂p/∂(v_1, v_2, b0, α) over eligible cells, and F = Σ p(1−p) J Jᵀ with J the logit Jacobian. These are not H1–H3 results.

*Arms.* `none` and `probe` are the simulator's own arms. `fresh_probe` replaces each probe slot with the probe policy (w = 0.5) started from a new initial state with new robot uniforms, so nothing repeats across probe rounds. `fresh_ord` resamples the same 15 episodes with the ordinary round policy. The new streams are the registered diagnostic-only components `rng.stream(…, 'fresh_init', e)` and `rng.stream(…, 'fresh_robot', e)`. The two fresh-state control arms and every comparison against them are an **additional exploratory analysis motivated by pilot results** (`docs/DESIGN.md` §0, condition 7). They are not part of the prespecified protocol.

*Script checks (`checks` in `simulator_rank_summary.json`).* All 480 units have rank 4. Analytic G matches central finite differences of the unmodified `model.intervention_prob` and `model.recency_path` (hard max) to relative error 3.7e−8. For the `none` and `probe` arms, the probabilities and beliefs match the generator's to 0.0. The replica loop reproduces `simulate()` bit for bit for the `none` and `probe` arms. Config hashes match the validation runs.

| Quantity | Result |
|---|---|
| Rank of G at the truth | 4/4 in all 480 units, including α* = 0 and budget 3 |
| Smallest singular value of G | per-cell medians 2.06–14.3; overall minimum 1.22 (α* = 0.3, b0* = 0.2, budget 3) |
| Condition number of G with unit-norm columns | per-cell medians 1.3–5.4; maximum 6.1 |
| Consecutive-episode pairs at full rank (Theorem 3 shape) | 100% for α* ≤ 0.05; about 31% at α* = 0.3, because the b0 column decays as 0.7^k below the 1e−10 relative tolerance. The analytic minor ∝ (1−α)^k stays nonzero, so this is numerical forgetting of b0, not a loss of rank |
| Ties (A3) | no gap below 1e−6; smallest gap 7.6e−6; at most 0.09% of decisions with gap < 1e−4 |
| Cramér–Rao SE of θ (median, `none`; sqrt of the trace of the tangent block of F⁻¹) | 1.31–1.54° unlimited, 1.75–1.81° at budget 3 |
| Cramér–Rao SE of b0 (median, `none`) | unlimited budget: 0.028/0.042 at α* = 0; about 0.07 at α* = 0.05; 0.14 at α* = 0.3. Budget 3: 0.033/0.051, 0.092–0.096, 0.18–0.21 |
| Cramér–Rao SE of α (median, `none`) | unlimited budget: 5.0e−4/1.3e−3 at α* = 0; about 0.010 at α* = 0.05; 0.031 at α* = 0.3. Budget 3 at α* = 0.3: 0.040 |

The second reviewer's independent script (`rev_sim.py`, Δ-Jacobian, 10 pilot seeds per cell) agrees: rank 4/4 in every cell, with smallest orthonormal-frame singular values 3.50–4.59 (b0 = 0.2, α = 0.05, with and without probes), 1.80–2.38 (b0 = 0.8, α = 0.3), 9.4–10.7 (α = 0), 2.52–2.96 (budget 3) and 0.057–0.160 (correctly specified Beta-Bernoulli, see above).

*CRB against observed SEs and empirical spread (`crb_vs_empirical.csv`; 32 rows of estimators A, C, D from `results/pilot/validation/`, 10 seeds per row).*
- The validation fits' observed-information SEs agree with the CRB to within 1.8% for θ, 3.2% for b0 and 5.2% for α.
- The empirical θ RMSE divided by the RMS CRB has median 0.86 (range 0.48–1.05). The spread is at or below the bound, never clearly above it.
- θ spread is at or below the bound. Belief-parameter spread exceeds its bound by 18–31% in 5 of the 32 rows:
  - α at α* = 0.3 with probes: RMSE 0.0405 and 0.0375 against CRB 0.0310 and 0.0309 (estimator C, b0* = 0.2 and 0.8).
  - α at α* = 0.05, b0* = 0.8, no probes: 0.0133 against 0.0105 (C).
  - b0 for estimator A at α* = 0: 0.0200 against 0.0170, and 0.0208 against 0.0171.
- b0 spread can be far below the bound, for example 0.024 against 0.067 at α* = 0.05, b0* = 0.2, no probes.
- The mean standardised squared error lies inside the χ² 95% band in most rows. It falls below the band in the α* = 0.3 rows for D (0.34–0.47) and for C without probes at b0* = 0.2 (0.54).
- With 10 seeds per row, and rows that share most episodes through common random numbers, we cannot tell chance from a systematic effect (for example, the adaptive design). In short, the CRB describes θ precision well, sometimes conservatively. For the belief parameters it is neither uniformly conservative nor uniformly optimistic.

*Probes against the fresh-state control (additional exploratory analysis motivated by pilot results; `simulator_rank_paired.csv`; per-seed CRB SE ratios, median over 10 seeds; ranges of those medians across the 12 cells).*

| Comparison | θ | b0 | α |
|---|---|---|---|
| probe/none | 0.994–1.014 | 1.000–1.036 | 0.976–1.062 |
| fresh_probe/none | 0.996–1.008 | 0.995–1.037 | 0.974–1.071 |
| probe/fresh_probe | 1.000–1.009 | 0.998–1.010 | 0.988–1.031 |

The largest probe effect is a 6% **increase** in the α SE at α* = 0, b0* = 0.8 (no seed improves), and `fresh_probe` shows +7%. At α* = 0, b0* = 0.2, budget 3, probes raise the b0 SE by 3.6% and `fresh_probe` by 3.7%. Only a median 40% of eligible probe decisions lie in the matched prefix (range 21–61% over the 120 probe-arm units), so true repetition is limited. Consistent with Proposition 8 and the toy results of §7, the probe effects on these designs come from which states (and outcomes) are swapped in, not from repetition. This is a statement about local Fisher information under correct specification. It is not a test of H2, which concerns fitted estimators under the misspecified H1 generator.

*α* = 0 (boundary).* Rank stays 4 in every unit, because d_k = S_k − k b0 ≠ 0. The α direction is partly collinear with b0: the CRB correlation corr(b0, α) is −0.79 at b0* = 0.2 and +0.92 at b0* = 0.8, and the efficient-information ratio for α is 0.37 and 0.16. The boundary approximation α̂ ≈ max(0, N(0, se²)) predicts RMSE se/√2 (3.5e−4 and 9.0e−4, estimator C, no probes) against empirical 4.2e−4 and 7.0e−4. It also predicts α̂ = 0 in half the fits; the observed counts are 3, 4, 7 and 6 of 10 across the four α* = 0 rows of C. These are local boundary approximations only.

*Limitations.* Local, at the truth, conditional on the realised design; recency with matched β, c only; budget 6, the Beta-Bernoulli H1 generator (pseudo-true values), the mismatch grid and the robustness supervisors are not covered; no global statement.

## 10. Open gaps

1. **Simulator coverage is local, pilot-only and matched.** The rank condition has been checked on realised pilot designs (§9.1: rank 4 in all 480 units, recency, matched β and c, budgets unlimited and 3). Not checked: budget 6, main-seed designs (deliberately not generated), the size of the neighbourhood on which local injectivity holds given the small top-2 gaps, and anything about the Beta-Bernoulli pseudo-true parameters or the mismatch grid.
2. **Global identifiability** is proved only for the Corollary 1 and 2 designs (Theorems 2 and 4) and relative to a fixed-argmax region (Theorems 2′ and 2′₃). No global result exists for general designs where the argmax switches across the parameter space.
3. **Finite samples.** Only population identification and Cramér–Rao bounds are covered. There are no results on consistency or rates for the multi-start MLE, and the MLE at the boundary α* = 0 has non-standard asymptotics.
4. **Outcome endogeneity.** The analysis uses sequential conditioning: each p_i is conditional on that decision's own past (A1, §9). It is not a model given future outcomes, which interventions change (§9 evidence). It gives no theory for the adaptively generated design.
5. **Misspecified supervisor (Beta-Bernoulli, primary H1).** The pseudo-true reward direction of the recency estimator under a Beta-Bernoulli generator is an open question. The misspecified-(β, c) reward reversal recurs across toy seeds (§6) and should be checked on the real simulator before the mismatch results are interpreted.
6. **Unknown β and c with α > 0.** Only examples are covered, with no general rank condition.
7. **Independent review.** Two adversarial AI reviews have checked the proofs (§12). The researcher has not yet checked any proof here.

Background, not used in the proofs: the link between nonsingular information and local identification is classical. Rothenberg (1971, Theorem 1) considers a regular parametric model: an open parameter space, a common support, a smooth density, and an information matrix with continuous entries. He shows that if θ0 is a regular point of the information matrix (constant rank on a neighbourhood of θ0), then θ0 is locally identifiable if and only if the information matrix at θ0 is nonsingular. Nonsingularity at θ0 makes θ0 a regular point automatically, so nonsingular information is sufficient on its own. Rothenberg's result assumes an open parameter space and so does not cover boundary truths such as α* = 0; Lemma 4 covers those through a smooth extension, and Lemma 3 links rank I to rank J_D. Reference: Rothenberg, T. J. (1971). Identification in parametric models. *Econometrica*, 39(3), 577–591. https://doi.org/10.2307/1913267 (JSTOR 1913267). Bibliographic details were checked against Crossref, the Econometric Society and RePEc; the statement of Theorem 1 was checked against the publisher's abstract and a secondary summary, not the full text.

## 11. Reproduction and verbatim output

Revision: `docs/IDENTIFIABILITY.md` and `experiments/theory/verify_identifiability.py` were first committed in `5681302`. This second-review revision of both files and of `experiments/theory/README.md` is uncommitted on branch `phase1-foundation` (HEAD `4182f1b`); `experiments/theory/simulator_rank.py` and `results/pilot/theory/` are untracked. Python 3.13.11, numpy 2.5.5, scipy 1.18.1, Apple Silicon CPU. Run time is about 4 minutes (237 s wall for the run pasted below); blocks 7 (multi-seed misspecification check) and 6 dominate. The toy designs use numpy `default_rng` seeds; these are unrelated to the simulator's `SeedSequence` streams, and this script generates no simulator data (the simulator numerics of §9.1 come from `experiments/theory/simulator_rank.py`, pilot seeds only). Block 8 imports the shared `supervisor_belief_drift.model` primitives (installed package; no new dependencies).

```
.venv/bin/python experiments/theory/verify_identifiability.py
```

Block numbers in the text above refer to the section headers in this output.

```
python 3.13.11, numpy 2.5.5, scipy 1.18.1

==============================================================================
1. Analytic belief derivatives and Jacobian vs finite differences
==============================================================================
max |b_k recursion - closed form|              = 2.220e-16
max |d_k recursion - closed-form deriv / FD|    = 1.685e-10
random design: 18 cells, 6 episodes; min top-2 action gap = 0.017
max |analytic dDelta/deta - central FD|         = 1.942e-10
max |beta p(1-p) dDelta/deta - FD of p|         = 1.378e-10

==============================================================================
2. Theorem 1 / Corollary 1: closed-form 3x3 minor
==============================================================================
outcome history o = [0 0 1 0 1 1 0 1]
grid cells = 480; max |det_numeric - det_closed_form| = 3.331e-16
min |det| over cells with (k = 0 or alpha < 1)       = 4.478e-06  (>0: full rank)
cells with k>=1 and alpha=1 (predicted det=0): 64, numerically |det|<1e-12: 64
worked example eta=(pi/3, 0.3, 0.2), k=0, o_0=1: det = -0.454663, closed form -sin^3(pi/3)*0.7 = -0.454663
general form (x_A y_P - x_P y_A) y_Q (1-a)^k (o_k - b_k), 200 random designs: max rel err = 2.220e-16
no-repeat variant (Q != P at k+1): det = -0.521231 (nonzero: a repeated probe state is not necessary for Theorem 1)
C1 identically zero (s_A = 2 x s_P): max |det| over 716 phi in [-pi, pi] = 7.33e-17
C2 identically zero (h_Q = 0)      : max |det| over 716 phi in [-pi, pi] = 0.00e+00

==============================================================================
3. Global identifiability (Theorem 2) and counterexamples
==============================================================================
Theorem 2 closed-form inverse, 432 grid points: max recovery error = 2.495e-11
full-circle multistart (108 starts), design A@0 + P@0..5, true eta=(1.0472, 0.3, 0.2): exact solutions found:
     [1.047198 0.3      0.2     ]
full-circle multistart (108 starts), design A@0 + P@0..5, true eta=(1.0472, 0.3, 0.0): exact solutions found:
     [1.047198 0.3      0.      ]
     [-1.047198  0.7       0.      ]
full-circle multistart (144 starts), design A@0 + P@0,1, true eta=(1.0472, 0.3, 1.0): exact solutions found:
     [1.047198 0.3      1.      ]
full-circle multistart (108 starts), design A@0 + A2@0 (actions {(0,1),0}, h=0) + P@0..5,
  true eta=(1.0472, 0.3, 0.0): exact solutions found:
     [1.047198 0.3      0.      ]

Counterexample 1 (reward-sign / belief flip at alpha = 0):
  eta=(pi/3,0.3,0) vs eta'=(-pi/3,0.7,0): max|p-p'| = 0.000e+00
  rank J(eta) = 3, rank J(eta') = 3 (both locally identified)

Counterexample 2 (probes only in non-consecutive episodes 0 and 2):
  b_2 path: alpha=0.25 -> [0.2 0.4 0.3], alpha=0.5 -> [0.2 0.6 0.3]
  max|p-p'| = 0.000e+00; |det J| = 0.1299, 0.1299
  adding the episode-1 probe cell: max|p-p'| = 1.685e-01
  third point (-pi/3, 0.8, a'), a' = positive root of 0.2a^2 + 0.6a - 0.1 = 0.158312: b path [0.8      0.831662 0.7     ]; max|p-p'| = 0.000e+00; |det J| = 0.4308
  full-circle multistart (108 starts), design A@0 + P@0 + P@2: exact solutions found:
     [1.047198 0.2      0.5     ]
     [-1.047198  0.8       0.158312]
     [1.047198 0.2      0.25    ]

Counterexample 3 (feature-swap symmetric design; tie at phi = pi/4):
  global: eta=(0.5,0.3,0.2) vs (pi/2-0.5,0.3,0.2): max|p-p'| = 5.551e-17; rank J = 3, 3
  near tie: eps=1e-01: max|p(pi/4+eps)-p(pi/4-eps)| = 0.000e+00 (pair collides); max|p(pi/4+eps)-p(eta*)| = 3.297e-02; smallest sing. value of J at pi/4+eps = 0.5222
  near tie: eps=1e-02: max|p(pi/4+eps)-p(pi/4-eps)| = 0.000e+00 (pair collides); max|p(pi/4+eps)-p(eta*)| = 3.002e-03; smallest sing. value of J at pi/4+eps = 0.5251
  near tie: eps=1e-03: max|p(pi/4+eps)-p(pi/4-eps)| = 1.110e-16 (pair collides); max|p(pi/4+eps)-p(eta*)| = 2.973e-04; smallest sing. value of J at pi/4+eps = 0.5252
  at the tie eta*=(pi/4,0.3,0.2): exact solutions over full Theta (288 starts): [[0.785398, 0.3, 0.2]]
  sphere scan radius 1e-01 (20000 pts in Theta): min max|Delta(eta)-Delta(eta*)| = 3.188e-02 (> 0: no equivalent point)
  sphere scan radius 1e-02 (20000 pts in Theta): min max|Delta(eta)-Delta(eta*)| = 3.279e-03 (> 0: no equivalent point)
  sphere scan radius 1e-03 (20000 pts in Theta): min max|Delta(eta)-Delta(eta*)| = 3.258e-04 (> 0: no equivalent point)
  tie-state Delta one-sided derivatives at pi/4: right = 0.707107, left = -0.707107

Counterexample 4 (boundary b0 = 1 with all successes):
  eta=(pi/3,1,0.1) vs (pi/3,1,0.6): max|p-p'| = 0.000e+00; rank J = 2

Counterexample 5 (single repeated state, competent optimal, all successes):
  eta=(pi/3,0.3,0.2) vs (pi/4,0.142679,0.2): max|p-p'| = 1.110e-16; sing. values J = [3.099578e+00 1.073267e+00 9.774077e-17]
  same single repeated state, mixed outcomes [1 0 1 1 0 1 0 1]: sing. values J = [1.993794 0.921457 0.229142]

==============================================================================
4. Degeneracies: rank of the 3-column Jacobian
==============================================================================
  baseline: A@0, P@0, P@1                                        rank 3  sv=[1.3216 0.7789 0.4417]
  alpha = 0 (boundary), probe at k=3,4                           rank 3  sv=[2.2495 0.8457 0.239 ]
  alpha = 1 (boundary), probe at k=0,1                           rank 3  sv=[1.0585 0.7085 0.6062]
  alpha = 1 (boundary), probe at k=3,4                           rank 2  sv=[0.866 0.866 0.   ]
  alpha = 0.999, probe at k=3,4 (numerical rank, rel tol 1e-9)   rank 2  sv=[8.6606e-01 8.6426e-01 8.6689e-13]
  alpha near 1, probe at k=3,4 (o_2 = o_3 = 1): J is mathematically rank 3; the small
  singular value tracks the minor (1-a)^k (o_k - b_k), with o_3 - b_3 = (1-a)(o_2 - b_2):
    alpha=0.99  : sv_min=8.746e-09  |det J|=6.431e-09  closed form sin^3(phi)(1-a)^3|o_3-b_3| = 6.431e-09  (1-a)^3|o_3-b_3| = 9.901e-09  (1-a)^4 = 1.0e-08
    alpha=0.999 : sv_min=8.669e-13  |det J|=6.489e-13  closed form sin^3(phi)(1-a)^3|o_3-b_3| = 6.489e-13  (1-a)^3|o_3-b_3| = 9.990e-13  (1-a)^4 = 1.0e-12
    alpha=0.9999: sv_min=8.660e-17  |det J|=6.495e-17  closed form sin^3(phi)(1-a)^3|o_3-b_3| = 6.495e-17  (1-a)^3|o_3-b_3| = 9.999e-17  (1-a)^4 = 1.0e-16
  indistinguishable references at P (pi_C = pi_N)                rank 1  sv=[1.118 0.    0.   ]
  theta.h_P = 0 (reference policies differ only along theta_perp) rank 1  sv=[0.9044 0.     0.    ]
  calibration gap parallel to theta (theta_perp.g_A = 0)         rank 2  sv=[1.2640e+00 4.4798e-01 1.1858e-17]
    ...rank 2, yet exact solutions over full Theta (108 starts): [[1.047198, 0.3, 0.2]] (rank deficiency != non-identification)
  b0 = 1 with o_0 = 1 (o_k = b_k)                                rank 2  sv=[1.1091 0.866  0.    ]
  alpha = 1, k = 0, b0 = o_0 = 1 (o_0 = b_0; Prop. 2(d) case alpha=1, k=0) rank 2  sv=[0.866 0.866 0.   ]
  probe repeated 3x within the same episode (no repeat across k) rank 2  sv=[1.6598 0.7826 0.    ]
  belief-sensitive cells only in episode 0                       rank 2  sv=[1.3375 0.909  0.    ]

  Unknown c (augmented Jacobian columns phi, b0, alpha, c):
    common h at every state, alpha=0.0: rank 3/4  sv=[3.6123e+00 1.3236e+00 4.2139e-02 1.0940e-17]
    common h at every state, alpha=0.2: rank 4/4  sv=[3.5657 1.4127 0.0234 0.0153]
    exact equivalence (b0,c)=(0.3,0.5) ~ (0.5,0.504641) at alpha=0: max|p-p'| = 0.000e+00

  Unknown beta and c (logit Jacobian columns phi, b0, alpha, beta, c), competent optimal:
    alpha=0.0: rank 4/5  sv=[3.1852e+01 9.8537e+00 2.7097e+00 2.1893e+00 2.9476e-16]
    alpha=0.2: rank 5/5  sv=[20.7521  7.9514  2.6496  2.3825  0.4603]
    exact equivalence (beta,b0,c)=(4,0.3,0.5) ~ (5,0.44,0.40) at alpha=0: max|p-p'| = 2.220e-16

==============================================================================
5. Fisher information with vs without probes (protocol-like designs)
==============================================================================
R=10 rounds x E=20 episodes x T=30 decisions; probes replace 5 episodes in one round per
third; beta=4.0, c=0.5, phi*=0.9, b0*=0.3; outcomes held fixed across arms; 20 seeds.
SE = sqrt(diag(I^-1)) per full dataset (Cramer-Rao, conditional on states and outcomes).
Control arms (same replaced episodes, NO repeated states): fresh = states from the probe
distribution drawn independently per probe round (scale 1); fresh_rs = same but at the
ordinary round-matched scale 1-0.05r. Ratios are medians over seeds of per-seed SE ratios;
'#X<Y' = number of seeds (of 20) where arm X has the smaller SE, per parameter (phi,b0,alpha).
  generic               alpha=0.0  median SE no-probe (phi,b0,alpha)=(0.0139,0.0127,0.0009)  probe=(0.0137,0.0126,0.0009)
                                   probe/none = (0.982,0.993,0.967); #probe<none = (20,19,20)/20; median lambda_min ratio = 1.032
                                   fresh/none = (0.981,0.995,0.970); probe/fresh = (1.002,1.000,0.999); #probe<fresh = (8,10,11)/20
                                   fresh_rs/none = (0.998,1.000,1.000); probe/fresh_rs = (0.985,0.994,0.969); #probe<fresh_rs = (20,19,20)/20
  generic               alpha=0.05 median SE no-probe (phi,b0,alpha)=(0.0151,0.0453,0.0073)  probe=(0.0150,0.0450,0.0071)
                                   probe/none = (0.987,0.998,0.973); #probe<none = (19,17,20)/20; median lambda_min ratio = 1.004
                                   fresh/none = (0.985,0.999,0.972); probe/fresh = (1.002,0.998,1.000); #probe<fresh = (9,12,12)/20
                                   fresh_rs/none = (0.997,1.000,0.999); probe/fresh_rs = (0.990,0.997,0.975); #probe<fresh_rs = (19,17,20)/20
  generic               alpha=0.3  median SE no-probe (phi,b0,alpha)=(0.0155,0.1030,0.0202)  probe=(0.0154,0.1008,0.0197)
                                   probe/none = (0.988,1.000,0.979); #probe<none = (18,17,20)/20; median lambda_min ratio = 1.000
                                   fresh/none = (0.986,1.000,0.979); probe/fresh = (1.003,1.000,0.998); #probe<fresh = (8,11,11)/20
                                   fresh_rs/none = (0.997,1.000,1.002); probe/fresh_rs = (0.991,1.000,0.976); #probe<fresh_rs = (19,18,20)/20
  vanishing             alpha=0.0  median SE no-probe (phi,b0,alpha)=(0.0124,0.0439,0.0232)  probe=(0.0123,0.0221,0.0021)
                                   probe/none = (0.995,0.510,0.111); #probe<none = (17,20,20)/20; median lambda_min ratio = 4.655
                                   fresh/none = (0.993,0.507,0.111); probe/fresh = (1.002,1.003,1.008); #probe<fresh = (8,8,9)/20
                                   fresh_rs/none = (1.008,0.535,0.152); probe/fresh_rs = (0.987,0.969,0.713); #probe<fresh_rs = (20,20,20)/20
  vanishing             alpha=0.05 median SE no-probe (phi,b0,alpha)=(0.0123,0.0546,0.0385)  probe=(0.0123,0.0495,0.0207)
                                   probe/none = (1.002,0.911,0.561); #probe<none = (5,20,20)/20; median lambda_min ratio = 1.333
                                   fresh/none = (1.003,0.926,0.527); probe/fresh = (1.001,1.000,1.002); #probe<fresh = (8,9,9)/20
                                   fresh_rs/none = (1.011,0.944,0.706); probe/fresh_rs = (0.993,0.974,0.793); #probe<fresh_rs = (20,19,20)/20
  vanishing             alpha=0.3  median SE no-probe (phi,b0,alpha)=(0.0123,0.1038,0.0520)  probe=(0.0124,0.1043,0.0396)
                                   probe/none = (1.007,0.997,0.749); #probe<none = (2,16,20)/20; median lambda_min ratio = 1.008
                                   fresh/none = (1.006,0.999,0.762); probe/fresh = (1.001,1.000,1.004); #probe<fresh = (8,9,8)/20
                                   fresh_rs/none = (1.013,0.999,0.838); probe/fresh_rs = (0.994,0.999,0.903); #probe<fresh_rs = (20,17,20)/20
  uninformative_probes  alpha=0.0  median SE no-probe (phi,b0,alpha)=(0.0139,0.0127,0.0009)  probe=(0.0135,0.0132,0.0009)
                                   probe/none = (0.970,1.044,1.040); #probe<none = (20,0,0)/20; median lambda_min ratio = 1.035
                                   fresh/none = (0.969,1.044,1.040); probe/fresh = (1.002,1.000,1.000); #probe<fresh = (8,8,8)/20
                                   fresh_rs/none = (0.987,1.044,1.040); probe/fresh_rs = (0.985,1.000,1.000); #probe<fresh_rs = (20,20,20)/20
  uninformative_probes  alpha=0.05 median SE no-probe (phi,b0,alpha)=(0.0151,0.0453,0.0073)  probe=(0.0145,0.0481,0.0075)
                                   probe/none = (0.958,1.031,1.023); #probe<none = (20,0,0)/20; median lambda_min ratio = 0.941
                                   fresh/none = (0.958,1.031,1.023); probe/fresh = (1.002,1.000,1.000); #probe<fresh = (8,8,8)/20
                                   fresh_rs/none = (0.979,1.031,1.023); probe/fresh_rs = (0.984,1.000,1.000); #probe<fresh_rs = (20,20,20)/20
  uninformative_probes  alpha=0.3  median SE no-probe (phi,b0,alpha)=(0.0155,0.1030,0.0202)  probe=(0.0149,0.1104,0.0213)
                                   probe/none = (0.955,1.000,1.038); #probe<none = (20,3,0)/20; median lambda_min ratio = 0.999
                                   fresh/none = (0.956,1.000,1.038); probe/fresh = (1.002,1.000,1.000); #probe<fresh = (8,8,8)/20
                                   fresh_rs/none = (0.977,1.000,1.038); probe/fresh_rs = (0.983,1.000,1.000); #probe<fresh_rs = (20,20,20)/20
  min top-2 action gap over all designs at phi* = 6.20e-06 (no exact ties)

  Exact rank example: belief-sensitive states only in episode 0, + probe repeat at episode 1
    no probe: Fisher eigenvalues [0.       3.241105 6.51935 ]
    probe   : Fisher eigenvalues [0.761005 2.423592 6.85278 ]
  Exact counterexample: probe replaces a belief-sensitive ordinary cell Q@1 by a repeat A@1
    no probe (A@0,P@0,Q@1): rank 3, Fisher eigenvalues [0.726854 3.416983 6.610954]
    probe    (A@0,P@0,A@1): rank 2, Fisher eigenvalues [0.       2.527545 6.809575]

  Free additive per-state nuisance e(s) profiled out (Proposition 9), generic seed 0:
    probe rounds (seed 0) = [2, 3, 9]
    alpha=0.0 : ||I_nuis|| / ||I|| no-probe = 1.3e-33; fresh control = 1.4e-33; probe eigenvalues / ||I|| = [9.661e-36 6.754e-18 1.336e-01]
                 probe SE (phi,b0,alpha) = [3.0348e+14 2.4916e+14 2.5801e-03]
    alpha=0.05: ||I_nuis|| / ||I|| no-probe = 1.5e-33; fresh control = 1.5e-33; probe eigenvalues / ||I|| = [6.648e-05 5.425e-04 1.585e-01]
                 probe SE (phi,b0,alpha) = [0.2645 0.7552 0.0155]
    alpha=0.3 : ||I_nuis|| / ||I|| no-probe = 1.6e-33; fresh control = 1.6e-33; probe eigenvalues / ||I|| = [4.415e-15 6.884e-03 3.362e-02]
                 probe SE (phi,b0,alpha) = [1.8625e-01 2.3250e+05 8.4779e-02]

==============================================================================
6. Population likelihood profiles with vs without probes (seed 0, alpha*=0.05)
==============================================================================
Profile = min over the other two parameters of N*(population NLL - min NLL),
N = 6000 decisions; 1.92 = chi2_1(0.95)/2 (asymptotic 95% profile threshold).
Starting points are fixed grids that do not use the true values.

  [generic, no-probe] replaced rounds -; global min fit eta = [0.9  0.3  0.05], N*min NLL excess = 0.00e+00
    phi - phi*:   -0.30   -0.10   -0.05   -0.02   +0.00   +0.02   +0.05   +0.10   +0.30
    N*profile :  162.62   20.47    5.35    0.87    0.00    0.88    5.36   20.84  170.85
    alpha     :    0.00    0.01    0.02    0.03    0.05    0.08    0.12    0.20    0.40
    N*profile :  116.24   56.31   22.02    7.36    0.00    7.62   27.90   71.93  185.41

  [generic, probe] replaced rounds [2, 3, 9]; global min fit eta = [0.9  0.3  0.05], N*min NLL excess = 0.00e+00
    phi - phi*:   -0.30   -0.10   -0.05   -0.02   +0.00   +0.02   +0.05   +0.10   +0.30
    N*profile :  167.05   20.74    5.42    0.88    0.00    0.89    5.42   21.08  173.14
    alpha     :    0.00    0.01    0.02    0.03    0.05    0.08    0.12    0.20    0.40
    N*profile :  122.46   58.57   22.62    7.58    0.00    8.22   30.48   78.96  201.93

  [generic, fresh-state control (same slots, no repeats)] replaced rounds [2, 3, 9]; global min fit eta = [0.9  0.3  0.05], N*min NLL excess = -6.66e-13
    phi - phi*:   -0.30   -0.10   -0.05   -0.02   +0.00   +0.02   +0.05   +0.10   +0.30
    N*profile :  166.22   20.63    5.38    0.88    0.00    0.88    5.38   20.94  172.18
    alpha     :    0.00    0.01    0.02    0.03    0.05    0.08    0.12    0.20    0.40
    N*profile :  123.14   58.63   22.51    7.52    0.00    8.11   30.06   77.92  200.82

  [vanishing, no-probe] replaced rounds -; global min fit eta = [0.9  0.3  0.05], N*min NLL excess = 0.00e+00
    phi - phi*:   -0.30   -0.10   -0.05   -0.02   +0.00   +0.02   +0.05   +0.10   +0.30
    N*profile :  246.03   30.85    7.92    1.28    0.00    1.28    7.84   30.72  245.92
    alpha     :    0.00    0.01    0.02    0.03    0.05    0.08    0.12    0.20    0.40
    N*profile :    1.01    0.63    0.34    0.14    0.00    0.26    1.26    4.96   23.40

  [vanishing, probe] replaced rounds [2, 3, 9]; global min fit eta = [0.9  0.3  0.05], N*min NLL excess = -6.66e-13
    phi - phi*:   -0.30   -0.10   -0.05   -0.02   +0.00   +0.02   +0.05   +0.10   +0.30
    N*profile :  246.24   30.50    7.85    1.28    0.00    1.27    7.74   30.30  246.01
    alpha     :    0.00    0.01    0.02    0.03    0.05    0.08    0.12    0.20    0.40
    N*profile :   25.16    7.89    2.97    1.20    0.00    2.28    9.40   25.80   71.14

  [vanishing, fresh-state control (same slots, no repeats)] replaced rounds [2, 3, 9]; global min fit eta = [0.9  0.3  0.05], N*min NLL excess = 0.00e+00
    phi - phi*:   -0.30   -0.10   -0.05   -0.02   +0.00   +0.02   +0.05   +0.10   +0.30
    N*profile :  242.34   30.33    7.79    1.26    0.00    1.26    7.72   30.27  242.60
    alpha     :    0.00    0.01    0.02    0.03    0.05    0.08    0.12    0.20    0.40
    N*profile :   24.19    7.38    2.70    1.07    0.00    2.05    8.52   23.80   67.75

==============================================================================
7. Pseudo-true eta under misspecified (beta, c) (exploratory, generic seed 0, probes)
==============================================================================
  Global minimum over 36 fixed starts. Diagnostic only (uses truth to label, not to
  select): best local minimum with cos<0 / cos>0 and its excess N*NLL over the global min.
  assumed/true beta c | phi_hat-phi*  cos      b0_hat  alpha_hat | other-sign local min: cos, N*excess
              0.5  0.5 | -0.00469     +0.99999  0.3920  0.1188    | -1.0000, 759.67
              0.5  1.0 | -0.00421     +0.99999  0.0000  0.0571    | -1.0000, 453.92
              0.5  2.0 | -0.00290     +1.00000  0.0000  0.0000    | -1.0000, 46.61
              1.0  0.5 | -0.00420     +0.99999  0.7065  0.0000    | -1.0000, 2312.83
              1.0  1.0 | -0.00000     +1.00000  0.3000  0.0500    | -0.9999, 1145.95
              1.0  2.0 | +0.00254     +1.00000  0.0000  0.0000    | -0.9999, 48.02
              2.0  0.5 | -0.00270     +1.00000  0.7453  0.0000    | -1.0000, 6368.27
              2.0  1.0 | +0.00381     +0.99999  0.4517  0.0183    | -0.9998, 2701.64
              2.0  2.0 | -3.13125     -0.99995  0.2727  0.0000    | +1.0000, 43.94

  Multi-seed check (generic design, seeds 0-5, both arms; 192 fixed starts). Gap =
  N*(best reversed [cos<0] - best aligned [cos>0] population NLL); gap < 0 means the
  REVERSED reward is the global population optimum. Columns: assumed/true (beta, c).
  arm      seed | (2.0,2.0) gap  phi_rev-phi* | (1.0,2.0) gap  phi_rev-phi* | (0.5,2.0) gap  phi_rev-phi*
  probe     0 |    -43.94  -3.131          |    +48.02  -3.131          |    +46.61  -3.135         
  probe     1 |    -78.78  -3.125          |    +25.80  -3.128          |    +39.68  -3.134         
  probe     2 |   +106.59  +3.122          |   +111.62  +3.122          |    +81.81  +3.122         
  probe     3 |    +51.95  -3.119          |    +90.59  -3.120          |    +76.67  -3.125         
  probe     4 |   -117.99  -3.136          |     +7.31  +3.136          |    +20.18  +3.127         
  probe     5 |   +170.78  -3.088          |   +153.73  -3.096          |   +111.19  -3.120         
  none      0 |   -131.63  -3.140          |    +10.92  -3.137          |    +33.15  -3.140         
  none      1 |   -133.64  -3.134          |     +3.12  -3.134          |    +31.05  -3.133         
  none      2 |     +8.14  +3.107          |    +65.83  +3.107          |    +58.16  +3.116         
  none      3 |    -39.34  -3.114          |    +55.80  -3.124          |    +62.88  -3.133         
  none      4 |   -228.37  +3.137          |    -33.41  +3.132          |     +8.40  +3.126         
  none      5 |    +27.08  -3.101          |    +97.39  -3.109          |    +91.05  -3.129         
  probe: #seeds (of 6) with reversed global optimum: (2.0,2.0) 3, (1.0,2.0) 0, (0.5,2.0) 0
  none: #seeds (of 6) with reversed global optimum: (2.0,2.0) 4, (1.0,2.0) 1, (0.5,2.0) 0

==============================================================================
8. Three-feature extension: theta on S^2, eta = (t, f, b0, alpha), 4x4 minor
==============================================================================
Chart theta(t,f) = (sin t cos f, sin t sin f, cos t); simulator theta* = (2,2,1)/3 has
t* = arccos(1/3) = 1.230959, f* = pi/4 = 0.785398.
outcome history o = [0 0 1 1 0 1 1 0 0 0]
random 3-feature design (24 cells, 8 episodes; min top-2 gap 0.040), recency and Beta-Bernoulli:
  max |analytic 4-col Jacobian - central FD|          = 4.541e-10
  max |Delta here - supervisor_belief_drift.model.delta| = 4.441e-16
300 random designs (S1,S2,S3)@k + Q@k+1, 3 actions each:
  det M = sin t * sum_cyc (theta.h_i)(theta.(w_j x w_l)): max rel err = 8.405e-16
  Theorem 3, recency: det J4 = (1-a)^k (o_k-b_k) y_Q det M:  max rel err = 5.551e-16
  Prop. 10, Beta-Bernoulli (m0,s): det J4 = y_Q det M s(b_k-o_k)/((s+k)(s+k+1)^2): max rel err = 1.388e-17
Corollary 2 grid (1440 points, t,f in (0,pi/2)): max |det - (1-a)^k (o_k-b_k) sin t cos^3 t| = 1.110e-16
  min |det| over points with (k = 0 or alpha < 1) = 4.455e-06; points with k>=1, alpha=1: 192, |det|<1e-12: 192
  worked example theta*=(2,2,1)/3, b0=0.3, alpha=0.2, k=0, o_0=1: det = 0.024443; closed form 0.7*sin t* cos^3 t* = 0.024443; sing. values [1.0035 0.9428 0.1922 0.1344]
  full-sphere multistart (234 starts), A1@0 + A2@0 + P@0..5, theta*=(2,2,1)/3, b0*=0.3, alpha*=0.2:
     theta = [0.666667 0.666667 0.333333]  b0 = 0.3  alpha = 0.2
  full-sphere multistart (234 starts), A1@0 + A2@0 + P@0..5, theta*=(2,2,1)/3, b0*=0.3, alpha*=0.0:
     theta = [0.666667 0.666667 0.333333]  b0 = 0.3  alpha = 0.0
     theta = [ 0.666667  0.666667 -0.333333]  b0 = 0.7  alpha = 0.0
  full-sphere multistart (234 starts), A1@0 + A2@0 + A3@0 ({e3,0}, h=0) + P@0..5, theta*=(2,2,1)/3, b0*=0.3, alpha*=0.0:
     theta = [0.666667 0.666667 0.333333]  b0 = 0.3  alpha = 0.0
  baseline Corollary 2 (k=0)                                         rank 4/4  sv=[1.0035 0.9428 0.1922 0.1344]
  A2 replaced by {2 e1, 0} (theta.(g_A1 x g_A2) = 0)                 rank 3/4  sv=[1.6177e+00 8.9546e-01 1.7978e-01 5.5263e-18]
  belief-sensitive cells only in episode 0 (P@0 and P'@0)            rank 3/4  sv=[1.1609 0.9421 0.3023 0.    ]
  simulator-shaped random design: K=40 episodes x T=10, A=6, 330/400 eligible cells used; min top-2 gap 1.05e-03
    recency (b0,alpha)=(0.3,0.05): rank 4/4, sv(J)=[7.0179 5.0566 4.9754 1.8767], max|beta p(1-p) J - FD of model.intervention_prob| = 2.10e-10, Fisher eig min = 1.281e+01
    Beta-Bernoulli (m0,s)=(0.5,2): rank 4/4, sv(J)=[5.0574 4.9992 0.8794 0.0675], max|beta p(1-p) J - FD of model.intervention_prob| = 1.53e-10, Fisher eig min = 1.506e-02
Chart (t,f) vs orthonormal tangent frame, Corollary 2 design (k=0, o_0=1), f=pi/4, b0=0.3, alpha=0.2:
  t=1.230959: det chart = 2.4443e-02, det orthonormal = 2.5926e-02 (closed form 0.7 cos^3 t = 2.5926e-02); sv_min chart = 1.344e-01, orthonormal = 1.344e-01; min top-2 gap = 3.3e-01
  t=0.100000: det chart = 6.8841e-02, det orthonormal = 6.8956e-01 (closed form 0.7 cos^3 t = 6.8956e-01); sv_min chart = 9.983e-02, orthonormal = 5.096e-01; min top-2 gap = 7.1e-02
  t=0.010000: det chart = 6.9988e-03, det orthonormal = 6.9990e-01 (closed form 0.7 cos^3 t = 6.9990e-01); sv_min chart = 1.000e-02, orthonormal = 5.122e-01; min top-2 gap = 7.1e-03
  t=0.001000: det chart = 7.0000e-04, det orthonormal = 7.0000e-01 (closed form 0.7 cos^3 t = 7.0000e-01); sv_min chart = 1.000e-03, orthonormal = 5.122e-01; min top-2 gap = 7.1e-04
Chart-free Theorem 3 (projection chart, 200 random designs, 50 with theta* = e3 exactly):
  det J4 = (1-a)^k (o_k-b_k) y_Q sum_cyc (theta.h_i)(theta.(w_j x w_l)): max rel err = 2.539e-10 (central FD, h=1e-6)
One cell per episode (K=4 episodes, 4 cells, no two cells share an episode), 200 random designs:
  rank 4/4 (sv_min > 1e-8, orthonormal frame) in 200/200; median sv_min = 0.0595, min = 0.000979
```

## 12. Revision log

### 12.1 Phase 1 (first adversarial review)

1. Counterexample 3: η* at the tie point is identified; what fails is local injectivity of P_D. CE3, Proposition 4 and the summary are corrected, and the script adds a full-Θ multistart and sphere scans.
2. "C1/C2 fail only for finitely many φ*" now carries the qualification "unless identically zero", with a proof and two examples that are checked numerically (block 2).
3. Fisher and profile "probe benefit": fresh-state control arms (scale 1 and round-matched scale) were added to blocks 5 and 6, and §7 and its summary were rewritten. The benefit comes from state selection, not repetition.
4. Proposition 2(d): the case α = 1, k ≥ 1 with o_k = o_{k−1} was added, and the condition is now stated exactly (Lemma 1).
5. α = 0.999: J is mathematically rank 3. The small singular value scales as (1−α)^{k+1} because o_k = o_{k−1}, and a scaling table was added (block 4).
6. Misspecified β/c: a multi-seed check was added (block 7). The reversal recurs (3/6 probe and 4/6 no-probe seeds at (2β, 2c), and 1/6 no-probe at (1β, 2c)).
7. Block 7 wording: the incorrect claim about b0 under under-assumed β was removed, and the reversal is identified as approximately antipodal, not the reflection of Counterexample 1.
8. Theorem 2: (b) now includes α* = 1 with k = 0, the redundant step was removed, and (d) was added, showing that the α* = 0 flip is specific to the design.
9. Counterexample 5 wording was fixed.
10. Hidden assumptions stated: A0 (Q linear in θ under a fixed rollout policy), and rank deficiency is not non-identification (remark after Lemma 4, with the identified rank-2 example of Proposition 2(c)).
11. Added: §8 (three-feature extension: Theorem 3, Corollary 2, Theorem 4, Proposition 10) and §9 (relation to the simulator).

### 12.2 Second adversarial review

The second reviewer re-derived every stated theorem, proposition, lemma and corollary and found no mathematical error in a stated result. The corrections below concern stale or overclaimed text, imprecise wording and one incomplete counterexample.

1. **§9/§10 simulator status.** The stale statements "Not yet checked; the simulator modules are not in the repository" (§9) and "No check on the actual simulator" (§10 gap 1) are replaced.
   - The realised-design results now appear in the new §9.1, labelled **Numerical evidence (pilot)**: `experiments/theory/simulator_rank.py`, with outputs in `results/pilot/theory/`, and the reviewer's independent table (`rev_sim.py`).
   - §9 notes that the small top-2 gaps (minimum 7.6e−6) can make the neighbourhood of Lemma 4's local injectivity small, with an explicit radius γ_i / L_i.
   - The §11 commit statement is fixed (first committed in `5681302`; this revision is uncommitted).
2. **Conditioning wording (A1, §9, §10 gap 4).** "Conditional on the realized outcome history" and "outcomes as fixed covariates" are replaced by sequential conditioning, as in a partial likelihood. The reviewer's pilot evidence that p_i is not the law of I_i given the episode's own outcome is added: mean(I − p) = −0.0104 (z = −4.1) when o = 0 and +0.0030 (z = +2.1) when o = 1. I reran that check and got identical output. The theorems are unaffected. The `simulator_rank.py` docstring is aligned.
3. **Probes and H2 (§9).** Added: probe effects in the simulator also act "through the outcomes they produce", via the belief path and the excitation o_k − b_k.
4. **Budget (§9).** A budgeted design is not a row-subset of the unlimited one across conditions, because trajectories and outcomes change (seed 1000: 5235 rows and success 0.64 at budget 3, against 5208 rows and 0.74 unlimited). Rank was checked on budget-3 designs directly; budget 6 was not checked.
5. **Chart (§8).**
   - C1′ is now stated chart-free as det M_on = Σ_cyc (θ*·h_i)(θ*·(w_j × w_l)), and Theorem 3 is given in a projection chart valid at ±e_3.
   - A remark explains that the sin t factor is a chart artefact (t = 0.01: chart determinant 7.0e−3 against 0.70 in an orthonormal frame) and recommends orthonormal-frame rank checks.
   - New block-8 checks: the chart/orthonormal comparison, and the chart-free det J₄ on 200 random designs including θ* = e_3.
6. **Wording.**
   - Proposition 2(d) and Lemma 1 now give the exact condition for o_k = b_k, including the omitted case α = 1, k = 0 (b0 = o_0 ∈ {0,1}; block-4 check added).
   - The genericity remark now says "measure-zero set (possibly empty, two points, a great circle, a pair of great circles or a conic curve)".
   - "Needs three cells" becomes "sufficient, not necessary", with a block-8 check: one cell per episode gives rank 4 in 200/200 random designs.
   - The three-feature calibrate-then-difference result is now stated formally as Theorem 2′₃, global only relative to the fixed-argmax region R, with proof.
7. **Counterexample 2.** The equivalence class is exactly three points. The third point, (−π/3, 0.8, 0.158312), and its derivation (0.2α'² + 0.6α' − 0.1 = 0) are added. It shows that the reward-sign flip occurs at interior α* when the probe cells are non-consecutive. Block 3 now prints it and a multistart that finds exactly the three points.
8. **New §9.1 "Numerical evidence on the simulator (pilot)".** It covers:
   - rank 4 in all 480 units;
   - conditioning;
   - Cramér–Rao SEs against the observed-information SEs (within 1.8% for θ, 3.2% for b0, 5.2% for α) and the empirical spread;
   - probes against the fresh-state control;
   - α* = 0 boundary behaviour.
9. **`simulator_rank.py` streams.** The fresh-state controls now use `rng.stream(…, 'fresh_init', e)` and `rng.stream(…, 'fresh_robot', e)`, registered in `rng.COMPONENT` as 200 and 201, with the same spawn keys as before. I reran it: every CSV, `tables.txt`, both PNGs, `simulator_rank_seeds.json` and `simulator_rank_summary.json` are identical apart from `wall_s`. The manifest records the components as a name-to-id map.
