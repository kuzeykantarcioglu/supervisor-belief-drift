# Experimental contract

Based on the submitted CS329H pre-analysis plan and TA feedback. The original empirical protocol is the baseline; the core beta/c mismatch and two-feature proof are additions requested by the TA. Real YAM logs were optional, conditional on lab approval, and are explicitly out of scope. Do not claim human or hardware validation.

## Scientific question and hypotheses
Can a model tracking changing supervisor beliefs infer stable reward preferences more accurately than a stationary intervention model? H1: dynamic improves both held-out intervention prediction and reward recovery with substantial belief drift. H2: frozen-policy probes improve separation of supervision shifts and changing robot behavior at equal data budgets. H3: little or no practical advantage under stationary beliefs.

## Environment and model
Small planar object pushing task, with goal and obstacle; state includes robot/object positions, distances and obstacle features. Finite actions for pushing/recovery. Ten scripted checkpoints with increasing competence; inferred rewards do not change policy schedule. Define documented, normalized features for progress, collision avoidance and action cost; fixed true unit-norm reward theta*. Define short-horizon Q_theta(s,a) and known novice/competent reference policies. Choose and document concrete transition rules, action set, feature scales, true rewards, horizon, beta and c before main runs. Validate that features and action gaps are informative and that checkpoint success actually varies; do not substitute independent random success for the task without labeling a deviation.

Supervisor expectation: pi_b(a|s) = b*pi_competent(a|s) + (1-b)*pi_novice(a|s).

Delta(theta,b,s) = max_a Q_theta(s,a) - sum_a pi_b(a|s) Q_theta(s,a).

P(I=1|s,theta,b) = sigmoid(beta*(Delta(theta,b,s)-c)). Here beta is inverse choice-noise, c is intervention cost. Conditional independence given state and episode belief. Belief before episode k+1 is b[k+1]=(1-alpha)*b[k]+alpha*o[k], where o is observed binary success/failure; b0, alpha in [0,1]. This is a recency rule, not Bayesian inference. Fitted theta has unit L2 norm; beta and c fixed in original matched setting. Document how intervention affects dynamics, budget exhaustion and outcomes. If a budget makes intervention impossible, log eligibility and handle forced non-interventions consistently in likelihood and evaluation; do not treat them as unconstrained choices. Keep reaction delay fixed.

## Four estimators
All fit the same eligible decision histories and observed episode outcomes using Bernoulli negative log-likelihood, with documented weak priors/regularization as needed.
A. Stationary: one constant fitted belief (one intervention rule across rounds).
B. Per-round: regularized checkpoint-specific logit intercepts with no shared belief dynamics, and shared reward; document baseline parameterization and held-out intercept prediction policy (same-round held-out data, no fitting on test labels).
C. Dynamic: joint fit of unit-norm theta, b0 and alpha using observed outcomes; reconstruct beliefs causally, without future outcome leakage.
D. Belief oracle: true belief path supplied; still estimates reward. It is not a reward oracle.

Use stable logit NLL, bounded or transformed parameters, documented multi-start optimization and convergence diagnostics. Report sensitivity to initialization and nonsmooth max ties. Baselines need comparable tuning and data access. True parameters may be used for evaluation and explicit oracle only, not selecting fitted solutions.

## Protocol
- 10 checkpoints x 20 episodes x approximately 30 intervention opportunities; 20 paired random seeds per main condition.
- Probe condition: randomly choose three checkpoint rounds, one per third (define partition once); replace five ordinary episodes in each selected round with fixed-policy probes. Matched initial states and controlled robot behavior across probe rounds; matched total episode budget between probe/no-probe. Probe episodes also update beliefs. Keep separate held-out states and labels, with probe evaluation histories available causally to estimators. If executed corrections change trajectories, distinguish fixed autonomy behavior from post-intervention trajectories, or document an observation-only replay design and its limitations.
- Recency supervisor: alpha in {0, 0.05, 0.30}; optimistic/pessimistic initial beliefs and varied intervention budgets. Exact unspecified values must be documented and frozen, not retrospectively selected. Correctly specified data is for parameter recovery/sanity checks, not primary H1 evidence.
- Misspecified supervisor: Beta-Bernoulli posterior mean after observed successes/failures, prior strength 2 (primary fast adaptation H1) and 20; initial mean as configured. Dynamic estimator still assumes recency rule.
- Robustness: threshold supervisor with fatigue-dependent intervention cost and intermittent attention lapses. Document implementation details and distinguish these from the matched logit generator.
- TA addition: promote beta and c mismatch into core. Proposed grid of assumed/true ratios {0.5,1,2} x {0.5,1,2}, including matched cell; compare A/C and ideally all four estimators with shared seeds and data. Exact grid is a new design choice, not prespecified in the original. Optionally fit beta/c in a separately labeled extension; do not confuse it with the required mismatch ablation.

## Endpoints and decision rules (from submitted plan)
Co-primary: mean intervention NLL per decision on held-out probes; cosine between fitted and true normalized rewards. Secondary: Brier score, held-out action-ranking accuracy and recovery decision regret. Define ranking/tie conventions and regret precisely. Report seed-level metrics, paired bootstrap intervals (resample paired seeds, not timesteps), failure cases, and likelihood profiles with/without probes.
- H1: A vs C under Beta-Bernoulli prior strength 2. Both 95% paired bootstrap intervals must be strictly positive for A_NLL - C_NLL and C_cos - A_cos. Report endpoints separately; NLL gains alone do not establish reward recovery.
- H2: C with vs without probes, identical data budgets; report paired estimates and intervals for both endpoints. Original plan does not give a numeric pass threshold beyond comparison; do not invent one retrospectively.
- H3: constant belief; 90% confidence intervals entirely within +/-0.02 nats/decision NLL and +/-0.05 cosine for practical equivalence. Nonsignificance does not establish equivalence.
- Go/no-go: stationary recovery cosine >0.9 at alpha=0; if it fails, diagnose informative feature geometry, confounding, implementation, or optimization; document any simplification and rerun. Do not tune against main test outcomes.

## Theory (TA addition)
Prove sufficient conditions for reward and belief-rate identifiability in a two-feature special case with probes. State known versus unknown parameters and all smoothness, outcome, probe and reward assumptions. Local vs global must be explicit. See THEORY.md. If proof fails, report counterexample or restricted result, not an unsupported theorem.

## Deliverables and scope
Reproducible source, configs, tests, raw/aggregate synthetic results, plotting scripts, figures, README with actual commands, and NeurIPS-style manuscript with methodology, related work, results, limitations and future work. Explain synthetic supervision, fixed schedule, limitations of probe inference and lack of evidence on physical policy improvement. Report deviations and negative outcomes. No hardware or real human logs. Keep private graded documents and lab data out of public git. Verify course policy before public release and disclose AI use as required.

## Implementation sequence (recommended, not original prespecification)
1. Simulation and zero-drift stationary validation.
2. Four estimators, deterministic probe schedule and leakage/paired-seed tests.
3. Small pilot, then freeze configs; main H1-H3 sweeps and mismatch robustness.
4. Seed-level analysis, likelihood profiles and secondary metrics; theory independently reviewed.
5. Re-run a clean configuration and write manuscript based on actual outputs.
