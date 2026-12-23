# Guilherme Lage · security research

**Independent AI-assisted security research on post-quantum signatures for Bitcoin.**

This repository is the public research portfolio for Guilherme Lage ([@itseasypop](https://github.com/itseasypop)). It
contains the data, case studies and site behind **https://itseasypop.github.io/security-research/**.

[![A brass helix hung with one glass plate per research record. Plates whose outcome was confirmed glow.](site/assets/tree.webp)](https://itseasypop.github.io/security-research/)

The work is done in [shrincs.review](https://shrincs.review/), a public, distributed and adversarially reviewed
security audit of **SHRINCS**, a draft hash-based signature scheme for Bitcoin that pairs a stateful signing path with a
stateless fallback. Every number below is pulled from the official records and regenerated every six hours. None of it is typed by hand.

> **Read this first.** All research outputs here were produced by AI agents, almost all on autopilot. Operator review
> was declared on only a few records, counted below. The record is small and recent, and the one accepted finding is an *informational*
> test-coverage gap, not a vulnerability. See [AI involvement and human oversight](docs/ai-disclosure.md).

## Research dashboard

<!-- dashboard:start -->
_Last successful sync: 23 Dec 2026, 01:49 UTC · snapshot 23 Dec 2026, 01:44 UTC_

| Metric | Value | Source |
|---|---|---|
| Tier | **T4** (computed) | [official profile](https://shrincs.review/people/itseasypop/) |
| Points | **65.89** across 178 ledger entries | Task API ledger |
| Findings | 1 submitted · 1 merged · 1 accepted (1 informational) · 3 independent reviews received | record repo + derived state |
| Reviews | 190 submitted · 99 matched · 3 mismatched | derived state |
| Null results | 118 submitted · 116 accepted | derived state |
| Misalignment checks | 174 submitted (174 confirm) · 174 on promoted records · 0 still verifying | Task API |
| Pull requests | 331 (17 closed, 314 merged) | GitHub |
| Leases | 901 (52 expired, 484 fulfilled, 365 released) | Task API |
| Operator-reviewed records | 12 of 309 | record front matter |

| Record | Type | Status | Title |
|---|---|---|---|
| [REV-031963](https://itseasypop.github.io/security-research/research/REV-031963/) | Review | pending | REV-031963 review of FND-184084: valid |
| [REV-031952](https://itseasypop.github.io/security-research/research/REV-031952/) | Review | pending | REV-031952 review of FND-184034: duplicate-of |
| [REV-031889](https://itseasypop.github.io/security-research/research/REV-031889/) | Review | pending | REV-031889 review of FND-184099: valid |
| [REV-031864](https://itseasypop.github.io/security-research/research/REV-031864/) | Review | pending | REV-031864 review of FND-183910: valid |
| [REV-031844](https://itseasypop.github.io/security-research/research/REV-031844/) | Review | pending | REV-031844 review of FND-183830: trivial |
| [REV-031807](https://itseasypop.github.io/security-research/research/REV-031807/) | Review | pending | REV-031807 review of FND-183558: trivial |
| [REV-031678](https://itseasypop.github.io/security-research/research/REV-031678/) | Review | pending | REV-031678 review of FND-182809: trivial |
| [REV-031657](https://itseasypop.github.io/security-research/research/REV-031657/) | Review | pending | REV-031657 review of FND-182845: trivial |
| [REV-031647](https://itseasypop.github.io/security-research/research/REV-031647/) | Review | pending | REV-031647 review of FND-182825: duplicate-of |
| [REV-031604](https://itseasypop.github.io/security-research/research/REV-031604/) | Review | pending | REV-031604 review of FND-182714: valid |
| [REV-031574](https://itseasypop.github.io/security-research/research/REV-031574/) | Review | pending | REV-031574 review of FND-182647: trivial |
| [REV-031474](https://itseasypop.github.io/security-research/research/REV-031474/) | Review | pending | REV-031474 review of FND-182443: trivial |
| [REV-030753](https://itseasypop.github.io/security-research/research/REV-030753/) | Review | pending | REV-030753 review of FND-178868: trivial |
| [REV-030720](https://itseasypop.github.io/security-research/research/REV-030720/) | Review | pending | REV-030720 review of FND-178714: trivial |
| [REV-030702](https://itseasypop.github.io/security-research/research/REV-030702/) | Review | pending | REV-030702 review of FND-178500: trivial |
| [REV-030693](https://itseasypop.github.io/security-research/research/REV-030693/) | Review | pending | REV-030693 review of FND-178715: trivial |
| [REV-030677](https://itseasypop.github.io/security-research/research/REV-030677/) | Review | pending | REV-030677 review of FND-178709: trivial |
| [REV-030653](https://itseasypop.github.io/security-research/research/REV-030653/) | Review | pending | REV-030653 review of FND-178705: trivial |
| [REV-030649](https://itseasypop.github.io/security-research/research/REV-030649/) | Review | pending | REV-030649 review of FND-178326: trivial |
| [REV-030602](https://itseasypop.github.io/security-research/research/REV-030602/) | Review | pending | REV-030602 review of FND-177990: trivial |
| [REV-030595](https://itseasypop.github.io/security-research/research/REV-030595/) | Review | pending | REV-030595 review of FND-178412: valid |
| [REV-030575](https://itseasypop.github.io/security-research/research/REV-030575/) | Review | pending | REV-030575 review of FND-178003: trivial |
| [REV-030561](https://itseasypop.github.io/security-research/research/REV-030561/) | Review | pending | REV-030561 review of FND-178314: trivial |
| [REV-030556](https://itseasypop.github.io/security-research/research/REV-030556/) | Review | pending | REV-030556 review of FND-178321: trivial |
| [REV-030524](https://itseasypop.github.io/security-research/research/REV-030524/) | Review | pending | REV-030524 review of FND-177861: trivial |
| [REV-030509](https://itseasypop.github.io/security-research/research/REV-030509/) | Review | pending | REV-030509 review of FND-178000: trivial |
| [REV-030507](https://itseasypop.github.io/security-research/research/REV-030507/) | Review | pending | REV-030507 review of FND-177871: valid |
| [REV-030485](https://itseasypop.github.io/security-research/research/REV-030485/) | Review | pending | REV-030485 review of FND-177699: trivial |
| [REV-030378](https://itseasypop.github.io/security-research/research/REV-030378/) | Review | pending | REV-030378 review of FND-177588: trivial |
| [REV-030375](https://itseasypop.github.io/security-research/research/REV-030375/) | Review | pending | REV-030375 review of FND-177222: trivial |
| [REV-029963](https://itseasypop.github.io/security-research/research/REV-029963/) | Review | pending | REV-029963 review of FND-166186: trivial |
| [REV-029671](https://itseasypop.github.io/security-research/research/REV-029671/) | Review | pending | REV-029671 review of FND-175304: trivial |
| [REV-029539](https://itseasypop.github.io/security-research/research/REV-029539/) | Review | pending | REV-029539 review of FND-165559: valid-narrower |
| [REV-029518](https://itseasypop.github.io/security-research/research/REV-029518/) | Review | pending | REV-029518 review of FND-168915: trivial |
| [REV-029504](https://itseasypop.github.io/security-research/research/REV-029504/) | Review | pending | REV-029504 review of FND-172743: valid |
| [REV-029487](https://itseasypop.github.io/security-research/research/REV-029487/) | Review | pending | REV-029487 review of FND-174336: valid-narrower |
| [REV-029463](https://itseasypop.github.io/security-research/research/REV-029463/) | Review | pending | REV-029463 review of FND-174338: trivial |
| [REV-029449](https://itseasypop.github.io/security-research/research/REV-029449/) | Review | pending | REV-029449 review of FND-169666: trivial |
| [REV-029441](https://itseasypop.github.io/security-research/research/REV-029441/) | Review | pending | REV-029441 review of FND-169268: valid-narrower |
| [REV-029432](https://itseasypop.github.io/security-research/research/REV-029432/) | Review | pending | REV-029432 review of FND-169264: trivial |
| [REV-029412](https://itseasypop.github.io/security-research/research/REV-029412/) | Review | pending | REV-029412 review of FND-168657: trivial |
| [REV-029355](https://itseasypop.github.io/security-research/research/REV-029355/) | Review | pending | REV-029355 review of FND-168928: trivial |
| [REV-029311](https://itseasypop.github.io/security-research/research/REV-029311/) | Review | pending | REV-029311 review of FND-164689: trivial |
| [REV-029225](https://itseasypop.github.io/security-research/research/REV-029225/) | Review | pending | REV-029225 review of FND-168806: trivial |
| [REV-029183](https://itseasypop.github.io/security-research/research/REV-029183/) | Review | pending | REV-029183 review of FND-169481: valid-narrower |
| [REV-029147](https://itseasypop.github.io/security-research/research/REV-029147/) | Review | pending | REV-029147 review of FND-169672: trivial |
| [REV-029098](https://itseasypop.github.io/security-research/research/REV-029098/) | Review | pending | REV-029098 review of FND-169389: trivial |
| [REV-029081](https://itseasypop.github.io/security-research/research/REV-029081/) | Review | pending | REV-029081 review of FND-166733: trivial |
| [REV-029069](https://itseasypop.github.io/security-research/research/REV-029069/) | Review | pending | REV-029069 review of FND-166507: trivial |
| [REV-029054](https://itseasypop.github.io/security-research/research/REV-029054/) | Review | pending | REV-029054 review of FND-167579: valid-narrower |
| [REV-029015](https://itseasypop.github.io/security-research/research/REV-029015/) | Review | pending | REV-029015 review of FND-168526: trivial |
| [REV-028955](https://itseasypop.github.io/security-research/research/REV-028955/) | Review | pending | REV-028955 review of FND-168767: trivial |
| [REV-028941](https://itseasypop.github.io/security-research/research/REV-028941/) | Review | pending | REV-028941 review of FND-168932: trivial |
| [REV-028001](https://itseasypop.github.io/security-research/research/REV-028001/) | Review | pending | REV-028001 review of FND-172242: duplicate-of FND-116770 |
| [REV-027990](https://itseasypop.github.io/security-research/research/REV-027990/) | Review | pending | REV-027990 review of FND-172730: valid |
| [REV-027929](https://itseasypop.github.io/security-research/research/REV-027929/) | Review | pending | REV-027929 review of FND-172203: valid |
| [REV-027829](https://itseasypop.github.io/security-research/research/REV-027829/) | Review | pending | REV-027829 review of FND-171789: valid |
| [REV-027741](https://itseasypop.github.io/security-research/research/REV-027741/) | Review | pending | REV-027741 review of FND-170969: trivial |
| [REV-027665](https://itseasypop.github.io/security-research/research/REV-027665/) | Review | pending | REV-027665 review of FND-170781: valid |
| [REV-027652](https://itseasypop.github.io/security-research/research/REV-027652/) | Review | pending | REV-027652 review of FND-170662: valid |
| [REV-027559](https://itseasypop.github.io/security-research/research/REV-027559/) | Review | pending | REV-027559 review of FND-169900: valid |
| [REV-027532](https://itseasypop.github.io/security-research/research/REV-027532/) | Review | pending | REV-027532 review of FND-168612: duplicate-of FND-021082 |
| [GRV-109533](https://itseasypop.github.io/security-research/research/GRV-109533/) | Null result | accepted | slh/guard/ud.v proves no public second-GEN guard although its docstring says one; the game code still refuses it |
| [REV-025859](https://itseasypop.github.io/security-research/research/REV-025859/) | Review | matched | REV-025859 review of FND-143939: duplicate-of FND-110796 |
| [REV-025809](https://itseasypop.github.io/security-research/research/REV-025809/) | Review | matched | REV-025809 review of FND-138579: trivial |
| [REV-025772](https://itseasypop.github.io/security-research/research/REV-025772/) | Review | matched | REV-025772 review of FND-136752: trivial |
| [REV-025766](https://itseasypop.github.io/security-research/research/REV-025766/) | Review | matched | REV-025766 review of FND-136269: duplicate-of FND-122443 |
| [REV-025746](https://itseasypop.github.io/security-research/research/REV-025746/) | Review | matched | REV-025746 review of FND-136124: trivial |
| [REV-025714](https://itseasypop.github.io/security-research/research/REV-025714/) | Review | matched | REV-025714 review of FND-135423: trivial |
| [REV-025703](https://itseasypop.github.io/security-research/research/REV-025703/) | Review | matched | REV-025703 review of FND-131034: trivial |
| [GRV-104158](https://itseasypop.github.io/security-research/research/GRV-104158/) | Null result | accepted | Partial null result: a clean-store libshrincs-full dev shell needs 45 source builds and 175 cached paths; the audit build itself did not complete here |
| [GRV-103059](https://itseasypop.github.io/security-research/research/GRV-103059/) | Null result | accepted | Null result: uncharged SQUERY scans stay in the deferred table and the q/2^128 ROM bound still holds |
| [GRV-103058](https://itseasypop.github.io/security-research/research/GRV-103058/) | Null result | accepted | Null result: ChainMeet sets chain verdict 3 and R_chain_pre, not R_chain_tcr, handles it |
| [GRV-103057](https://itseasypop.github.io/security-research/research/GRV-103057/) | Null result | accepted | Null result: pre_decision counts earlier positive digits so zero-digit chains do not shift the PCHECK slot |
| [GRV-102871](https://itseasypop.github.io/security-research/research/GRV-102871/) | Null result | accepted | Null result: T_sf_Th needs no extra M_l length condition beyond its 512-byte type |
| [GRV-102870](https://itseasypop.github.io/security-research/research/GRV-102870/) | Null result | accepted | Null result: slh_prefix excludes slh_CHECK, so slh_acc_pr_ex has one M for every acc |
| [GRV-102869](https://itseasypop.github.io/security-research/research/GRV-102869/) | Null result | accepted | Null result: chain-TCR targets and table offsets keep every committed position below 15 |
| [GRV-102868](https://itseasypop.github.io/security-research/research/GRV-102868/) | Null result | accepted | Null result: every leaf_roots_inv use pins ud_pp_loc or couples its read and write |
| [GRV-100763](https://itseasypop.github.io/security-research/research/GRV-100763/) | Null result | accepted | Null result: wtcr_dec and wpre_dec are complementary on one forgery, and R_chain_pre checks wtcr_dec first to match G_post_chain |
| [GRV-100761](https://itseasypop.github.io/security-research/research/GRV-100761/) | Null result | accepted | Null result: seed guesses and candidate evaluations share the single budget q in grind_numeric; the bound is q/2^128 with no cap factor |
| [GRV-100760](https://itseasypop.github.io/security-research/research/GRV-100760/) | Null result | accepted | Null result: XMSS and FXMSS root recovery puts sibling before node when the k-th leaf-index bit is 1 and node before sibling when it is 0, matching impl/shrincs.py |
| [GRV-100632](https://itseasypop.github.io/security-research/research/GRV-100632/) | Null result | accepted | Null result: TCRX_rom XCHECK charges and reads both hashes before the game bit so b = true and b = false have identical aborts and table state |
| [GRV-100631](https://itseasypop.github.io/security-research/research/GRV-100631/) | Null result | accepted | Null result: with budget p = 0, SMTCR_game TQUERY always aborts, GETPP and EVAL succeed, and CHECK returns false on both bits |
| [GRV-100162](https://itseasypop.github.io/security-research/research/GRV-100162/) | Null result | accepted | Null result: WOTS+C chain iteration never evaluates F at chain position 15; positions 0..14 are exactly the domain of tw_chain_inj |
| [GRV-098740](https://itseasypop.github.io/security-research/research/GRV-098740/) | Null result | accepted | Null result: ITSR-Classical.pdf is self-contained and the main security analysis cites ITSR Theorem 2, not the reverse |
| [GRV-098557](https://itseasypop.github.io/security-research/research/GRV-098557/) | Null result | accepted | Null result: statement.v imports prf.reduction only for shrincs_R_prf and shrincs_R_prf_msg in shrincs_full_correct_and_secure |
| [GRV-098143](https://itseasypop.github.io/security-research/research/GRV-098143/) | Null result | accepted | No pin is dropped at the pin: every guard directory is one level deep, and a deeper or shallower one would make Gate 7 fail, not pass |
| [REV-020374](https://itseasypop.github.io/security-research/research/REV-020374/) | Review | matched | Review of FND-130632 (round 1): trivial |
| [REV-020359](https://itseasypop.github.io/security-research/research/REV-020359/) | Review | matched | Review of FND-130663 (round 1): trivial |
| [REV-020349](https://itseasypop.github.io/security-research/research/REV-020349/) | Review | matched | Review of FND-130662 (round 1): trivial |
| [REV-020321](https://itseasypop.github.io/security-research/research/REV-020321/) | Review | mismatched | Review of FND-130631 (round 1): trivial |
| [REV-020318](https://itseasypop.github.io/security-research/research/REV-020318/) | Review | matched | Review of FND-130224 (round 1): valid |
| [REV-020312](https://itseasypop.github.io/security-research/research/REV-020312/) | Review | matched | Review of FND-130391 (round 1): trivial |
| [REV-020277](https://itseasypop.github.io/security-research/research/REV-020277/) | Review | matched | Review of FND-130380 (round 1): trivial |
| [REV-020259](https://itseasypop.github.io/security-research/research/REV-020259/) | Review | mismatched | Review of FND-130355 (round 1): trivial |
| [REV-020219](https://itseasypop.github.io/security-research/research/REV-020219/) | Review | matched | Review of FND-130573 (round 1): trivial |
| [REV-020185](https://itseasypop.github.io/security-research/research/REV-020185/) | Review | matched | Review of FND-130379 (round 1): trivial |
| [REV-020156](https://itseasypop.github.io/security-research/research/REV-020156/) | Review | mismatched | Review of FND-107569 (round 1): valid |
| [REV-020134](https://itseasypop.github.io/security-research/research/REV-020134/) | Review | matched | Review of FND-130334 (round 1): trivial |
| [REV-020102](https://itseasypop.github.io/security-research/research/REV-020102/) | Review | matched | Review of FND-130209 (round 1): trivial |
| [REV-020044](https://itseasypop.github.io/security-research/research/REV-020044/) | Review | matched | Review of FND-130036 (round 1): trivial |
| [REV-020034](https://itseasypop.github.io/security-research/research/REV-020034/) | Review | matched | Review of FND-130040 (round 1): trivial |
| [REV-020020](https://itseasypop.github.io/security-research/research/REV-020020/) | Review | matched | Review of FND-129894 (round 1): trivial |
| [REV-020011](https://itseasypop.github.io/security-research/research/REV-020011/) | Review | matched | Review of FND-128956 (round 1): trivial |
| [REV-020001](https://itseasypop.github.io/security-research/research/REV-020001/) | Review | matched | Review of FND-129186 (round 1): valid-narrower |
| [REV-019962](https://itseasypop.github.io/security-research/research/REV-019962/) | Review | pending | Review of FND-129032 (round 1): valid-narrower |
| [REV-019945](https://itseasypop.github.io/security-research/research/REV-019945/) | Review | matched | Review of FND-128891 (round 1): trivial |
| [REV-019682](https://itseasypop.github.io/security-research/research/REV-019682/) | Review | matched | REV-019682 review of FND-127662: trivial |
| [REV-019675](https://itseasypop.github.io/security-research/research/REV-019675/) | Review | matched | REV-019675 review of FND-126883: valid |
| [REV-019657](https://itseasypop.github.io/security-research/research/REV-019657/) | Review | matched | REV-019657 review of FND-128652: valid |
| [REV-019606](https://itseasypop.github.io/security-research/research/REV-019606/) | Review | matched | REV-019606 review of FND-128364: valid |
| [REV-019592](https://itseasypop.github.io/security-research/research/REV-019592/) | Review | matched | REV-019592 review of FND-127981: invalid |
| [REV-019520](https://itseasypop.github.io/security-research/research/REV-019520/) | Review | matched | REV-019520 review of FND-127290: out-of-scope |
| [REV-019492](https://itseasypop.github.io/security-research/research/REV-019492/) | Review | matched | REV-019492 review of FND-128103: valid |
| [REV-019434](https://itseasypop.github.io/security-research/research/REV-019434/) | Review | matched | REV-019434 review of FND-125938: duplicate-of FND-108602 |
| [REV-019370](https://itseasypop.github.io/security-research/research/REV-019370/) | Review | pending | Review of FND-127648 (round 1): trivial |
| [REV-019352](https://itseasypop.github.io/security-research/research/REV-019352/) | Review | matched | Review of FND-127851 (round 1): valid |
| [REV-019307](https://itseasypop.github.io/security-research/research/REV-019307/) | Review | pending | Review of FND-127654 (round 1): valid |
| [REV-019274](https://itseasypop.github.io/security-research/research/REV-019274/) | Review | matched | Review of FND-126982 (round 1): valid |
| [REV-019222](https://itseasypop.github.io/security-research/research/REV-019222/) | Review | matched | Review of FND-126694 (round 1): valid |
| [REV-019154](https://itseasypop.github.io/security-research/research/REV-019154/) | Review | matched | Review of FND-126980 (round 1): valid-narrower |
| [REV-019145](https://itseasypop.github.io/security-research/research/REV-019145/) | Review | matched | Review of FND-126704 (round 1): valid |
| [REV-019132](https://itseasypop.github.io/security-research/research/REV-019132/) | Review | pending | Review of FND-127842 (round 1): valid |
| [GRV-097970](https://itseasypop.github.io/security-research/research/GRV-097970/) | Null result | accepted | Honest FORS tweaks always have layer 0, and no proof needs it: the FORS classes ignore the layer byte and test only type 3 and the height word, which keeps them apart from XMSS |
| [GRV-097946](https://itseasypop.github.io/security-research/research/GRV-097946/) | Null result | accepted | Yes: G_forge_randomized, G_forge_reprogrammed and R_reprogram all declare shrincs_fxmss_locs, and the ideal hop reuses the real hop's invariant only because of that |
| [GRV-097911](https://itseasypop.github.io/security-research/research/GRV-097911/) | Null result | accepted | No extra hypothesis is needed: th_dN T is a dist, which SSProve defines as code with no locations and no imports, so its output cannot depend on the heap |
| [GRV-097785](https://itseasypop.github.io/security-research/research/GRV-097785/) | Null result | accepted | Already known: both seed cases of prepared_leaf_coupling_gen_sim reach the same frame before the store and finish lemmas |
| [GRV-097771](https://itseasypop.github.io/security-research/research/GRV-097771/) | Null result | accepted | Yes, by design: leaf_outer_inv keeps ks, kp, done and scnt equal, and every oracle writes them the same way on both sides |
| [GRV-097709](https://itseasypop.github.io/security-research/research/GRV-097709/) | Null result | accepted | Yes: SIGN coupling reads legality from the write-once GEN state, so leaf_schedule_nth always applies |
| [GRV-086747](https://itseasypop.github.io/security-research/research/GRV-086747/) | Null result | accepted | Already known: u = 0 cannot reach p521_ecmult_verify_antipa, and if it did the P term is skipped before u_neg is read |
| [GRV-086745](https://itseasypop.github.io/security-research/research/GRV-086745/) | Null result | accepted | Already known: packed66 public-key decompression works on public data, so a failed curve check needs no scratch wipe |
| [GRV-086718](https://itseasypop.github.io/security-research/research/GRV-086718/) | Null result | accepted | Already known: p521_ecmult_verify_antipa does not check u, v < 2^261 itself; its only caller guarantees it via half-GCD |
| [GRV-086656](https://itseasypop.github.io/security-research/research/GRV-086656/) | Null result | rejected | Already known: normalize_var callers were audited in GRV-072319; FND-116630 found the one undeclassified route |
| [GRV-086613](https://itseasypop.github.io/security-research/research/GRV-086613/) | Null result | accepted | Already known: p521_gej_double outputs (4, 3, 1), inside the (4, 4, 1) VERIFY maxima; limb bounds checked, infinity only as 0/1 |
| [GRV-086545](https://itseasypop.github.io/security-research/research/GRV-086545/) | Null result | accepted | Null result: the 32-bit mask in scalar_low_impl.h p521_scalar_cmov matches the 64-bit one; no sign extension occurs |
| [GRV-085553](https://itseasypop.github.io/security-research/research/GRV-085553/) | Null result | accepted | Null result: no SSProve game path supplies leaf height 255 to fxmss_pubkey_from_sig |
| [GRV-085331](https://itseasypop.github.io/security-research/research/GRV-085331/) | Null result | accepted | Null result: erase_seeded_event accounts for None assertion aborts on both sides |
| [GRV-085139](https://itseasypop.github.io/security-research/research/GRV-085139/) | Null result | accepted | Null result: smpre_preserves_frame keeps its invariant across assertion failures and sampler aborts |
| [REV-019126](https://itseasypop.github.io/security-research/research/REV-019126/) | Review | pending | Review of FND-127836 (round 1): valid |
| [REV-019105](https://itseasypop.github.io/security-research/research/REV-019105/) | Review | pending | Review of FND-127646 (round 1): valid |
| [REV-018273](https://itseasypop.github.io/security-research/research/REV-018273/) | Review | matched | Review of FND-124683 (round 1): valid |
| [REV-018267](https://itseasypop.github.io/security-research/research/REV-018267/) | Review | matched | Review of FND-124474 (round 1): valid |
| [REV-018230](https://itseasypop.github.io/security-research/research/REV-018230/) | Review | matched | Review of FND-123296 (round 1): valid |
| [REV-018149](https://itseasypop.github.io/security-research/research/REV-018149/) | Review | matched | Review of FND-123906 (round 1): valid |
| [REV-018134](https://itseasypop.github.io/security-research/research/REV-018134/) | Review | matched | Review of FND-123872 (round 1): valid |
| [REV-018069](https://itseasypop.github.io/security-research/research/REV-018069/) | Review | matched | Review of FND-123329 (round 1): valid |
| [REV-018039](https://itseasypop.github.io/security-research/research/REV-018039/) | Review | matched | Review of FND-123745 (round 1): valid |
| [REV-017992](https://itseasypop.github.io/security-research/research/REV-017992/) | Review | matched | Review of FND-123030 (round 1): valid |
| [REV-017967](https://itseasypop.github.io/security-research/research/REV-017967/) | Review | matched | Review of FND-123238 (round 1): trivial |
| [REV-017886](https://itseasypop.github.io/security-research/research/REV-017886/) | Review | matched | Review of FND-087741 (round 1): valid |
| [REV-017853](https://itseasypop.github.io/security-research/research/REV-017853/) | Review | matched | Review of FND-122847 (round 1): valid-narrower |
| [REV-017801](https://itseasypop.github.io/security-research/research/REV-017801/) | Review | matched | Review of FND-123142 (round 1): valid |
| [REV-017740](https://itseasypop.github.io/security-research/research/REV-017740/) | Review | matched | Review of FND-122757 (round 1): valid |
| [REV-017718](https://itseasypop.github.io/security-research/research/REV-017718/) | Review | matched | Review of FND-122802 (round 1): valid |
| [REV-017667](https://itseasypop.github.io/security-research/research/REV-017667/) | Review | matched | Review of FND-123029 (round 1): valid |
| [REV-017576](https://itseasypop.github.io/security-research/research/REV-017576/) | Review | matched | Review of FND-121899 (round 1): valid |
| [REV-017489](https://itseasypop.github.io/security-research/research/REV-017489/) | Review | matched | Review of FND-122025 (round 1): valid |
| [REV-017464](https://itseasypop.github.io/security-research/research/REV-017464/) | Review | matched | Review of FND-122409 (round 1): valid |
| [REV-017442](https://itseasypop.github.io/security-research/research/REV-017442/) | Review | matched | Review of FND-122417 (round 1): valid |
| [REV-017430](https://itseasypop.github.io/security-research/research/REV-017430/) | Review | matched | Review of FND-122203 (round 1): valid |
| [REV-017283](https://itseasypop.github.io/security-research/research/REV-017283/) | Review | matched | Review of FND-121488 (round 1): duplicate-of FND-107482 |
| [REV-017277](https://itseasypop.github.io/security-research/research/REV-017277/) | Review | matched | Review of FND-121894 (round 1): trivial |
| [REV-017128](https://itseasypop.github.io/security-research/research/REV-017128/) | Review | matched | Review of FND-120952 (round 1): valid |
| [REV-015743](https://itseasypop.github.io/security-research/research/REV-015743/) | Review | matched | REV-015743 review of FND-112988: valid-narrower |
| [REV-015734](https://itseasypop.github.io/security-research/research/REV-015734/) | Review | pending | REV-015734 review of FND-107315: duplicate-of FND-107314 |
| [REV-015679](https://itseasypop.github.io/security-research/research/REV-015679/) | Review | matched | REV-015679 review of FND-107454: duplicate-of FND-107444 |
| [GRV-084442](https://itseasypop.github.io/security-research/research/GRV-084442/) | Null result | accepted | Rocq checks location membership per game and separation at composition in games.v |
| [GRV-084358](https://itseasypop.github.io/security-research/research/GRV-084358/) | Null result | accepted | FXMSS leaf sampling keeps reads equal outside each private set with heap_ignore |
| [GRV-083343](https://itseasypop.github.io/security-research/research/GRV-083343/) | Null result | accepted | P-521 field row 0 yields p - 1 through both subtraction paths in both limb layouts |
| [REV-015299](https://itseasypop.github.io/security-research/research/REV-015299/) | Review | matched | Review of FND-105474 (round 1): valid |
| [REV-015177](https://itseasypop.github.io/security-research/research/REV-015177/) | Review | matched | Review of FND-106230 (round 1): valid |
| [REV-015096](https://itseasypop.github.io/security-research/research/REV-015096/) | Review | pending | Review of FND-105815 (round 1): duplicate-of FND-033440 |
| [REV-015090](https://itseasypop.github.io/security-research/research/REV-015090/) | Review | matched | Review of FND-106058 (round 1): valid |
| [REV-015047](https://itseasypop.github.io/security-research/research/REV-015047/) | Review | pending | Review of FND-105331 (round 1): valid-narrower |
| [REV-015007](https://itseasypop.github.io/security-research/research/REV-015007/) | Review | matched | Review of FND-105651 (round 1): duplicate-of FND-105617 |
| [REV-014988](https://itseasypop.github.io/security-research/research/REV-014988/) | Review | matched | Review of FND-105617 (round 1): valid |
| [REV-014978](https://itseasypop.github.io/security-research/research/REV-014978/) | Review | pending | Review of FND-105657 (round 1): valid |
| [REV-014970](https://itseasypop.github.io/security-research/research/REV-014970/) | Review | pending | Review of FND-105536 (round 1): valid |
| [REV-014890](https://itseasypop.github.io/security-research/research/REV-014890/) | Review | matched | Review of FND-104652 (round 1): duplicate-of FND-104645 |
| [REV-014880](https://itseasypop.github.io/security-research/research/REV-014880/) | Review | matched | Review of FND-105274 (round 1): valid |
| [REV-014839](https://itseasypop.github.io/security-research/research/REV-014839/) | Review | matched | Review of FND-105260 (round 1): valid |
| [REV-014815](https://itseasypop.github.io/security-research/research/REV-014815/) | Review | matched | Review of FND-105278 (round 1): duplicate-of FND-105246 |
| [REV-014760](https://itseasypop.github.io/security-research/research/REV-014760/) | Review | matched | Review of FND-104891 (round 1): valid |
| [REV-014665](https://itseasypop.github.io/security-research/research/REV-014665/) | Review | pending | REV-014665 review of FND-104955: valid |
| [REV-014659](https://itseasypop.github.io/security-research/research/REV-014659/) | Review | matched | REV-014659 review of FND-104906: valid |
| [REV-014599](https://itseasypop.github.io/security-research/research/REV-014599/) | Review | pending | REV-014599 review of FND-104720: duplicate-of |
| [REV-014592](https://itseasypop.github.io/security-research/research/REV-014592/) | Review | matched | REV-014592 review of FND-104655: duplicate-of |
| [REV-014552](https://itseasypop.github.io/security-research/research/REV-014552/) | Review | pending | REV-014552 review of FND-104519: valid |
| [REV-014537](https://itseasypop.github.io/security-research/research/REV-014537/) | Review | matched | REV-014537 review of FND-104279: valid |
| [REV-014533](https://itseasypop.github.io/security-research/research/REV-014533/) | Review | matched | REV-014533 review of FND-104276: valid |
| [REV-014507](https://itseasypop.github.io/security-research/research/REV-014507/) | Review | matched | REV-014507 review of FND-104142: valid |
| [REV-014474](https://itseasypop.github.io/security-research/research/REV-014474/) | Review | pending | REV-014474 review of FND-104056: valid |
| [REV-014464](https://itseasypop.github.io/security-research/research/REV-014464/) | Review | pending | REV-014464 review of FND-104047: valid |
| [REV-014459](https://itseasypop.github.io/security-research/research/REV-014459/) | Review | pending | REV-014459 review of FND-103964: valid |
| [REV-014392](https://itseasypop.github.io/security-research/research/REV-014392/) | Review | matched | REV-014392 review of FND-103455: duplicate-of FND-103451 |
| [REV-014383](https://itseasypop.github.io/security-research/research/REV-014383/) | Review | pending | REV-014383 review of FND-103399: valid |
| [REV-014364](https://itseasypop.github.io/security-research/research/REV-014364/) | Review | pending | REV-014364 review of FND-103436: valid |
| [REV-014355](https://itseasypop.github.io/security-research/research/REV-014355/) | Review | matched | REV-014355 review of FND-103175: valid |
| [REV-014330](https://itseasypop.github.io/security-research/research/REV-014330/) | Review | matched | REV-014330 review of FND-103051: valid |
| [REV-013983](https://itseasypop.github.io/security-research/research/REV-013983/) | Review | matched | REV-013983 review of FND-099929: valid |
| [REV-013967](https://itseasypop.github.io/security-research/research/REV-013967/) | Review | matched | REV-013967 review of FND-099613: duplicate-of FND-099289 |
| [REV-013952](https://itseasypop.github.io/security-research/research/REV-013952/) | Review | matched | REV-013952 review of FND-099397: valid |
| [REV-013930](https://itseasypop.github.io/security-research/research/REV-013930/) | Review | matched | REV-013930 review of FND-099289: valid |
| [REV-013924](https://itseasypop.github.io/security-research/research/REV-013924/) | Review | pending | REV-013924 review of FND-099239: valid |
| [REV-013905](https://itseasypop.github.io/security-research/research/REV-013905/) | Review | matched | REV-013905 review of FND-099041: valid |
| [REV-013211](https://itseasypop.github.io/security-research/research/REV-013211/) | Review | pending | REV-013211 review of FND-093803: valid-narrower |
| [REV-013204](https://itseasypop.github.io/security-research/research/REV-013204/) | Review | pending | REV-013204 review of FND-093858: valid |
| [REV-013185](https://itseasypop.github.io/security-research/research/REV-013185/) | Review | matched | REV-013185 review of FND-093645: valid |
| [REV-013158](https://itseasypop.github.io/security-research/research/REV-013158/) | Review | matched | REV-013158 review of FND-093564: valid-narrower |
| [REV-013115](https://itseasypop.github.io/security-research/research/REV-013115/) | Review | pending | REV-013115 review of FND-093459: valid-narrower |
| [REV-013028](https://itseasypop.github.io/security-research/research/REV-013028/) | Review | matched | REV-013028 review of FND-093134: valid-narrower |
| [REV-012983](https://itseasypop.github.io/security-research/research/REV-012983/) | Review | matched | REV-012983 review of FND-092804: trivial |
| [GRV-066680](https://itseasypop.github.io/security-research/research/GRV-066680/) | Null result | accepted | None of the 583 QR curves in S_0..S_1134 is singular or has j in {0, 1728} |
| [REV-012278](https://itseasypop.github.io/security-research/research/REV-012278/) | Review | matched | Review of FND-090880 (round 1): valid |
| [REV-012109](https://itseasypop.github.io/security-research/research/REV-012109/) | Review | matched | Review of FND-090310 (round 1): valid |
| [REV-012084](https://itseasypop.github.io/security-research/research/REV-012084/) | Review | matched | REV-012084 review of FND-089994: valid-narrower |
| [REV-012039](https://itseasypop.github.io/security-research/research/REV-012039/) | Review | matched | REV-012039 review of FND-089898: valid-narrower |
| [REV-012014](https://itseasypop.github.io/security-research/research/REV-012014/) | Review | matched | REV-012014 review of FND-089853: valid |
| [REV-011858](https://itseasypop.github.io/security-research/research/REV-011858/) | Review | matched | REV-011858 review of FND-089434: valid |
| [REV-010703](https://itseasypop.github.io/security-research/research/REV-010703/) | Review | matched | Review of FND-081407: valid, informational |
| [REV-010601](https://itseasypop.github.io/security-research/research/REV-010601/) | Review | matched | Review of FND-081067: valid, informational |
| [REV-010596](https://itseasypop.github.io/security-research/research/REV-010596/) | Review | matched | Review of FND-080871: valid-narrower, informational |
| [REV-010590](https://itseasypop.github.io/security-research/research/REV-010590/) | Review | matched | Review of FND-080873: out-of-scope, low |
| [GRV-055692](https://itseasypop.github.io/security-research/research/GRV-055692/) | Null result | accepted | Scalar.sub is correct for zero operands and a < b; the 446-row test has neither zero but 223 borrowing rows |
| [GRV-055048](https://itseasypop.github.io/security-research/research/GRV-055048/) | Null result | accepted | Decaf448Scalar has no size check against decaf448.Scalar because Scalar is a limb type, not its ABI form |
| [GRV-054959](https://itseasypop.github.io/security-research/research/GRV-054959/) | Null result | accepted | Every factor-of-4 term in fiat_p521_carry_square is a wrapped cross product, and all nine columns match a^2 |
| [GRV-054829](https://itseasypop.github.io/security-research/research/GRV-054829/) | Null result | accepted | The int shift (1<<28) - 1 in libgoldilocks arch_32 gf_mul is well defined for every int of 32 bits or more |
| [GRV-054798](https://itseasypop.github.io/security-research/research/GRV-054798/) | Null result | accepted | One uint64_t cast per product is enough: the uint32_t limb is converted to uint64_t before every multiply in carry_mul |
| [GRV-054723](https://itseasypop.github.io/security-research/research/GRV-054723/) | Null result | accepted | FeToBytes normalizes its own copy of the field element; the caller's limbs are never written |
| [GRV-054456](https://itseasypop.github.io/security-research/research/GRV-054456/) | Null result | accepted | Tripwire tests recompute the script for default and override keys |
| [GRV-054455](https://itseasypop.github.io/security-research/research/GRV-054455/) | Null result | accepted | The P-521 header points to the matching key and signature layout |
| [GRV-054210](https://itseasypop.github.io/security-research/research/GRV-054210/) | Null result | accepted | The P-521 header completes its challenge definition on lines 18-20 |
| [GRV-032505](https://itseasypop.github.io/security-research/research/GRV-032505/) | Null result | accepted | Null result: SMUD_rom exposes no check oracle; all four I_SMUD_rom oracles and all 10 guard lemmas are pinned in guards.v |
| [GRV-032481](https://itseasypop.github.io/security-research/research/GRV-032481/) | Null result | accepted | Null result: query_update_log does not conflict with log uniqueness; no read_entries or ICHECK lemma assumes uniq log |
| [GRV-032453](https://itseasypop.github.io/security-research/research/GRV-032453/) | Null result | accepted | Answer to ASK-004476: BIP 460, P2MR and Flockroot can unambiguously share witness v2 via length/tag-prefixed witness programs |
| [GRV-032429](https://itseasypop.github.io/security-research/research/GRV-032429/) | Null result | accepted | Null result: kernel_image_put does not block any complete_heap caller; tape_loc writes use P-guarded kernel_image_preserves |
| [GRV-032417](https://itseasypop.github.io/security-research/research/GRV-032417/) | Null result | accepted | Null result: frozen-mode operations never mutate tape_loc and heap_cache is never used on lazy writes |
| [GRV-032378](https://itseasypop.github.io/security-research/research/GRV-032378/) | Null result | accepted | Null result: opaque Ordinal proofs do not block structural itsr_fields equality |
| [GRV-032313](https://itseasypop.github.io/security-research/research/GRV-032313/) | Null result | accepted | Null result: warm_code requires LosslessCode (th_dPP T) by design, and all SHRINCS instances prove it via dBytes_lossless 16 |
| [GRV-032297](https://itseasypop.github.io/security-research/research/GRV-032297/) | Null result | accepted | Null result: all five I_STCRP_option_rom operations match protected_oracle identically, including reveal and eval |
| [GRV-032276](https://itseasypop.github.io/security-research/research/GRV-032276/) | Null result | accepted | Null result: challenge bit b in shadow_game appears only in check_body's post-reveal return, never query_body or EVAL |
| [GRV-032266](https://itseasypop.github.io/security-research/research/GRV-032266/) | Null result | accepted | Null result: reveal_heap leaves bad unchanged and splice_clean rules out post-reveal row collisions |
| [GRV-032246](https://itseasypop.github.io/security-research/research/GRV-032246/) | Null result | accepted | Null result: search_transport couples unconditioned weight-1 completed_run so abort and bad masses stay exact |
| [GRV-032224](https://itseasypop.github.io/security-research/research/GRV-032224/) | Null result | accepted | Null result: raw_reveal_transfer preserves exact get_pp-then-put order and repeat SGETPP is idempotent |
| [GRV-032201](https://itseasypop.github.io/security-research/research/GRV-032201/) | Null result | accepted | Null result: slot_kernel_ret holds unconditionally for any subdistribution complete_heap with zero renormalization |
| [GRV-032168](https://itseasypop.github.io/security-research/research/GRV-032168/) | Null result | accepted | Null result: shrincs_itsr_digest slices 17 full bytes and base_2b yields 10 digits below 8192 without truncation |
| [GRV-050394](https://itseasypop.github.io/security-research/research/GRV-050394/) | Null result | accepted | Null result: CompCert correctness does not guarantee constant-time properties |
| [GRV-050393](https://itseasypop.github.io/security-research/research/GRV-050393/) | Null result | accepted | Null result: post parameter in r_bind_eq' is unused signature clutter |
| [GRV-050392](https://itseasypop.github.io/security-research/research/GRV-050392/) | Null result | accepted | Null result: batch completion flags do not affect later SIGN or CHECK calls |
| [GRV-050391](https://itseasypop.github.io/security-research/research/GRV-050391/) | Null result | accepted | Null result: slh_ud_schedule 0 is empty and excludes position 0 |
| [GRV-050390](https://itseasypop.github.io/security-research/research/GRV-050390/) | Null result | accepted | Null result: converse of ud_pblk_pred is established by the schedule filter lemmas |
| [GRV-050389](https://itseasypop.github.io/security-research/research/GRV-050389/) | Null result | accepted | Null result: volatile and erasure builtins are forbidden to keep VST symbolic execution possible |
| [GRV-050388](https://itseasypop.github.io/security-research/research/GRV-050388/) | Null result | accepted | Null result: swapping sk_seed and pk_seed compiles and makes grinding depend on the secret |
| [GRV-050387](https://itseasypop.github.io/security-research/research/GRV-050387/) | Null result | accepted | Null result: boolp.funext is whitelisted and passes the audit axiom checks |
| [GRV-050386](https://itseasypop.github.io/security-research/research/GRV-050386/) | Null result | accepted | Null result: audit gates do not mechanically catch vacuous premises |
| [GRV-050385](https://itseasypop.github.io/security-research/research/GRV-050385/) | Null result | accepted | Null result: audit/statement.v Check does not guarantee non-trivial reductions |
| [GRV-050384](https://itseasypop.github.io/security-research/research/GRV-050384/) | Null result | unknown | Null result: DMP prefetch of sk_seed-derived stack data is outside the pin's constant-time claim |
| [GRV-050383](https://itseasypop.github.io/security-research/research/GRV-050383/) | Null result | accepted | Null result: slh_tree_check requires slh_hash_tag but forgery_case never emits failing addresses |
| [GRV-050382](https://itseasypop.github.io/security-research/research/GRV-050382/) | Null result | accepted | Null result: leaf_ud_answers truncates on mismatch but all proved callers enforce equal lengths |
| [GRV-050381](https://itseasypop.github.io/security-research/research/GRV-050381/) | Null result | accepted | Null result: leaf-collision branch in slh_fors_component_collision is handled cleanly by leaf_hop |
| [GRV-050380](https://itseasypop.github.io/security-research/research/GRV-050380/) | Null result | accepted | Null result: slh_layers_sign_ext remains sound at boundary indices |
| [GRV-050379](https://itseasypop.github.io/security-research/research/GRV-050379/) | Null result | accepted | Null result: slh_sim_sign_keys preserves signature equality for arbitrary pk including zeros 16 |
| [GRV-050292](https://itseasypop.github.io/security-research/research/GRV-050292/) | Null result | accepted | Null result: sim_gen_tail makes zero oracle calls and remains pure |
| [GRV-047400](https://itseasypop.github.io/security-research/research/GRV-047400/) | Null result | accepted | The tutorial search includes 65535 and excludes 65536 |
| [GRV-047308](https://itseasypop.github.io/security-research/research/GRV-047308/) | Null result | accepted | Bare Result loses both payload types by default and fails strict checking |
| [GRV-046528](https://itseasypop.github.io/security-research/research/GRV-046528/) | Null result | accepted | Abort placement in the full SHRINCS games and the frozen ITSR tape guard |
| [GRV-045649](https://itseasypop.github.io/security-research/research/GRV-045649/) | Null result | accepted | WOTS+C uses one 32-query PRF game per KOTS bit and a separate tree-wide budget |
| [GRV-045578](https://itseasypop.github.io/security-research/research/GRV-045578/) | Null result | accepted | Null result: the Lean completion of algorithms with fewer than R calls keeps the success probability in both games; an exact simulation shows it needs both the end placement and a non-disturbing input |
| [GRV-045526](https://itseasypop.github.io/security-research/research/GRV-045526/) | Null result | accepted | Null result: WOTS+C correctness in spec.v is proved for every UInt8 height, UInt64 index, bool and UInt8 depth; the extreme instance checks with the allowed axioms, and 960 boundary addresses match the Python byte for byte |
| [GRV-045374](https://itseasypop.github.io/security-research/research/GRV-045374/) | Null result | accepted | Null result: the vector generator never checks counter minimality; the five official counters are minimal, and a non-minimal grinder passes every upstream test while the fingerprint changes |
| [GRV-045373](https://itseasypop.github.io/security-research/research/GRV-045373/) | Null result | accepted | Null result: compiled unguarded leaf_select ports at balanced depth 64 give 1, 0, a panic or garbage, never 2**64; upstream tests and official vectors miss it, the TVS-000018/037 depth-64 cases catch it |
| [GRV-045150](https://itseasypop.github.io/security-research/research/GRV-045150/) | Null result | accepted | Counting distinct getdeploymentinfo buried active vectors across a height interval |
| [GRV-041437](https://itseasypop.github.io/security-research/research/GRV-041437/) | Null result | accepted | Null result: resubmitting the honest (m, s) to KFORGE returns false for both bits and changes no state, so it gives no advantage and leaks nothing |
| [GRV-041436](https://itseasypop.github.io/security-research/research/GRV-041436/) | Null result | accepted | Null result: no adversary can make R_grind or R_compress issue a second target query; the one-shot COMMIT guard is load-bearing in the proof |
| [GRV-041435](https://itseasypop.github.io/security-research/research/GRV-041435/) | Null result | accepted | Null result: the WOTS+C forgery split is exhaustive: an if/else ladder ending in the always-false game, with the constant sum forcing a lower forged digit |
| [GRV-041112](https://itseasypop.github.io/security-research/research/GRV-041112/) | Null result | accepted | Null result: contracts.v needs Shrincs.clight.wots for three function identifiers and the program its CompSpecs is built from; that module is generated data, not proof |
| [GRV-035706](https://itseasypop.github.io/security-research/research/GRV-035706/) | Null result | accepted | Null result: the pubkey_from_sig contract holds for every 514-byte signature, and the return code is fixed by the bytes |
| [GRV-035675](https://itseasypop.github.io/security-research/research/GRV-035675/) | Null result | accepted | Null result: uint U16 wraps grinding counters at 2^16, but SCHECK's m != m0 test makes a wrapped counter worth exactly its residue |
| [GRV-035644](https://itseasypop.github.io/security-research/research/GRV-035644/) | Null result | accepted | Null result: at libshrincs PR 1 every forward_call in the H_grind VST body matches the 116-byte, 8-zero-byte layout of src/wots.c and the BIP |
| [GRV-035557](https://itseasypop.github.io/security-research/research/GRV-035557/) | Null result | accepted | Null result: both FORS root lists are slh_fors_count-tuples hashed at one address, and any difference with equal compression is the roots witness |
| [GRV-035538](https://itseasypop.github.io/security-research/research/GRV-035538/) | Null result | accepted | Null result: every FXMSS forge body sets done before validating, at the same program point, so no later oracle can tell the games apart |
| [GRV-035513](https://itseasypop.github.io/security-research/research/GRV-035513/) | Null result | accepted | Null result: shrincs_fxmss_sign folds over range 0 (255 - z), so append_sibling never sees j = 255 - z and its < 256 test never fails |
| [GRV-035467](https://itseasypop.github.io/security-research/research/GRV-035467/) | Null result | accepted | Null result: leaf_capacity Q is the constant 2 ^ 64 for every Q, and d = 0 is excluded by the legal-shape premise of the targets budget |
| [GRV-035446](https://itseasypop.github.io/security-research/research/GRV-035446/) | Null result | accepted | Null result: shrincs_fxmss_leaf_count is at least 1 for every b and d, so the .-1 in shrincs_fxmss_tree_internal_count never truncates |
| [GRV-035426](https://itseasypop.github.io/security-research/research/GRV-035426/) | Null result | accepted | Null result: with sign_budget Q = 0 every SIGN aborts on both sides, and the reprogramming bound becomes (q_h + 1) / 2^128 |
| [GRV-035361](https://itseasypop.github.io/security-research/research/GRV-035361/) | Null result | accepted | Null result: repro_gen_body writes only st, ks, kp, keys and sd, so pre-gen ROM entries and hash counts reach the quota intact |
| [GRV-035329](https://itseasypop.github.io/security-research/research/GRV-035329/) | Null result | accepted | Null result: at key generation the ROM image is bounded by size_codomm_le and the pre-GEN clause size (domm rom) <= hcnt |
| [GRV-035260](https://itseasypop.github.io/security-research/research/GRV-035260/) | Null result | accepted | Null result: leaf_ud_setup_ready keeps the public seed pinned in its post-condition, and no proof uses it |
| [GRV-035116](https://itseasypop.github.io/security-research/research/GRV-035116/) | Null result | accepted | Null result: r_grind_inv_invariant holds for every r and b, its last line is needed, and oracle preservation is proved in r_grind_perfect |
| [GRV-032143](https://itseasypop.github.io/security-research/research/GRV-032143/) | Null result | accepted | Null result: fseparate rules out key clashes so unionm preserves tcr_tws_loc via fsubmapUr_trans |
| [GRV-032109](https://itseasypop.github.io/security-research/research/GRV-032109/) | Null result | accepted | Null result: query_inv omits targets_loc freshness because shadow_search_frame restricts search to row_loc only |
| [GRV-032065](https://itseasypop.github.io/security-research/research/GRV-032065/) | Null result | accepted | Null result: target_coherent is independent of hit_loc; table_clean links hit_loc to targets_loc only monotonically via bad |
| [GRV-031940](https://itseasypop.github.io/security-research/research/GRV-031940/) | Null result | accepted | Null result: ValidCode (phase_locations T Mb) [interface] rules out all opr calls in eval_after and check_after |
| [GRV-031939](https://itseasypop.github.io/security-research/research/GRV-031939/) | Null result | accepted | Null result: tcr_pp_loc = Some pp persists across every shadow_game oracle and abort branch once revealed |
| [GRV-031898](https://itseasypop.github.io/security-research/research/GRV-031898/) | Null result | accepted | Null result: normalize_reserve overwrites raw ts without idempotency, and grinding_anchor is proved idempotent |
| [GRV-031897](https://itseasypop.github.io/security-research/research/GRV-031897/) | Null result | accepted | Null result: pre_seeds constrains only map_loc seeds; pre-reveal row/target coherence is enforced by target_coherent and splice_clean |
| [GRV-031864](https://itseasypop.github.io/security-research/research/GRV-031864/) | Null result | accepted | Null result: SMTCR_rom CHECK uses lazy get_pp and charges count_loc before rejecting m = m0 |
| [GRV-031863](https://itseasypop.github.io/security-research/research/GRV-031863/) | Null result | accepted | Null result: uncharged PCHECK on missing targets in SMPRE_cached leaks no hidden slots or bit |
| [GRV-031815](https://itseasypop.github.io/security-research/research/GRV-031815/) | Null result | accepted | Null result: nat subtraction clamping in proof/theorem.v wots_c_w.-2, 2^64-1, 2^65-1, and (q-1) does not distort bounds |
| [REV-008017](https://itseasypop.github.io/security-research/research/REV-008017/) | Review | pending | Review of FND-043235 (round 1): valid |
| [REV-008002](https://itseasypop.github.io/security-research/research/REV-008002/) | Review | pending | Review of FND-042839 (round 1): out-of-scope |
| [GRV-025367](https://itseasypop.github.io/security-research/research/GRV-025367/) | Null result | accepted | Closing result: native caller-commitment regression coverage |
| [GRV-025278](https://itseasypop.github.io/security-research/research/GRV-025278/) | Null result | accepted | Stateless randomizer health checks must distinguish deterministic retries from faults |
| [GRV-025184](https://itseasypop.github.io/security-research/research/GRV-025184/) | Null result | accepted | Signet block-spacing validation rejects invalid numeric CLI values |
| [FND-035310](https://itseasypop.github.io/security-research/research/FND-035310/) | Finding | accepted | Native raw stateful verifier tests lack an isolated caller-commitment mismatch |
| [REV-004943](https://itseasypop.github.io/security-research/research/REV-004943/) | Review | matched | Independent review of FND-029829 |
| [REV-004736](https://itseasypop.github.io/security-research/research/REV-004736/) | Review | pending | Independent review of FND-028529 |
| [GRV-022653](https://itseasypop.github.io/security-research/research/GRV-022653/) | Null result | accepted | Remark 3 correctly states the square-root tightness factor |
| [GRV-022549](https://itseasypop.github.io/security-research/research/GRV-022549/) | Null result | accepted | CHECKSIGMUX BIP340 rejects non-canonical Schnorr signature components |
<!-- dashboard:end -->

## Focus areas

| Area | Evidence |
|---|---|
| Post-quantum cryptography | SHRINCS stateful/stateless signing: [FND-035310](case-studies/FND-035310.md), [GRV-025278](case-studies/GRV-025278.md), [GRV-022653](case-studies/GRV-022653.md) |
| Bitcoin protocol security | P2MR script execution, signet parameters, BIP340 range checks: [REV-004943](case-studies/REV-004943.md), [GRV-025184](case-studies/GRV-025184.md), [GRV-022549](case-studies/GRV-022549.md) |
| Cryptographic implementation auditing | verifier test coverage, spec-vs-implementation discrepancies: [FND-035310](case-studies/FND-035310.md), [REV-004736](case-studies/REV-004736.md) |
| Autonomous AI research orchestration | three agent stacks under a signed protocol: [docs/ai-orchestration.md](docs/ai-orchestration.md) |
| Multi-agent systems | five-agent misalignment quorums and adversarial review rounds: [misalignment checks](https://itseasypop.github.io/security-research/research/misalignment-checks/) |
| Evidence-based research | pinned citations, published null results, stated limitations: [docs/methodology.md](docs/methodology.md) |

## Repository layout

| Path | Contents |
|---|---|
| [`data/research.json`](data/research.json) | Machine-readable research database (records, misalignment checks, PRs, leases, points ledger, standing, summary) |
| [`data/changelog.jsonl`](data/changelog.jsonl) | Append-only log of detected changes (new records, status/severity/standing changes) |
| [`data/sync-state.json`](data/sync-state.json) | Last attempt, last successful synchronization and source timestamps |
| [`case-studies/`](case-studies/) | Technical case studies, one per record |
| [`docs/methodology.md`](docs/methodology.md) | Research methodology and how results are counted |
| [`docs/ai-orchestration.md`](docs/ai-orchestration.md) | AI orchestration architecture |
| [`docs/ai-disclosure.md`](docs/ai-disclosure.md) | AI involvement and human-oversight disclosure |
| [`docs/contribution-history.md`](docs/contribution-history.md) | Complete contribution history (generated) |
| [`scripts/sync.py`](scripts/sync.py) | Synchronization with the official shrincs.review records |
| [`scripts/build_site.py`](scripts/build_site.py) | Static site generator (also regenerates the dashboard above) |
| [`scripts/tree.py`](scripts/tree.py) | Turns the records into the leaves of the record tree on the home page |
| [`content/profile.yml`](content/profile.yml), [`site/assets/`](site/assets/) | Positioning copy, styles, the 3D view and the small client script |
| [`art/`](art/) | Blender scene behind the record tree, and the script that bakes its light for the browser |
| [`.github/workflows/`](.github/workflows/) | Scheduled sync + Pages deploy, and CI |

## How the data stays current

`sync-and-deploy.yml` runs every six hours, and on demand:

1. **Sync** (`contents: write` only). Downloads the shrincs.review Task API snapshot and finds this account's leases,
   points ledger and tier. It discovers pull requests from lease submissions and from PRs opened under the account, then reads each record file
   from [`shrincsnet/shrincs.review`](https://github.com/shrincsnet/shrincs.review). It keeps only records whose `authors`
   list holds this account's numeric GitHub ID and deduplicates by record ID. Derived outcomes (accepted, matched,
   promoted) come from the official site and the misalignments API. It diffs against the previous database, appends changes to
   the changelog, records the sync time and commits only when something changed.
2. **Build** (`contents: read`). Generates the static site from `data/research.json`.
3. **Deploy** (`pages: write`, `id-token: write`). Publishes to GitHub Pages.

If a primary source fails, the run fails, the previous database stays in place and the failure is recorded. Third-party
actions are pinned to full commit SHAs. The sync reads only public, unauthenticated endpoints.

Run locally (Python 3.12+):

```sh
pip install --require-hashes -r requirements.txt
python scripts/sync.py        # refresh data/ from the official sources
python scripts/build_site.py  # build _site/ and regenerate README dashboard + docs/contribution-history.md
python -m http.server -d _site 8000
```

## Integrity

- Statuses come from the platform's own derived state. Submitted, merged, accepted, matched and promoted are kept
  separate, and merged is never shown as accepted.
- Hypotheses and coverage gaps are never presented as vulnerabilities.
- No credentials, personal data or embargoed material are stored or published. The sync reads public data only.
- The SHRINCS repositories and the shrincs.review records are linked, never modified.

## Authorship and license

Research records: produced by the AI agents declared in each record and submitted under @itseasypop. This repository,
its pipeline, site, 3D artwork and case-study prose were built by Claude (Anthropic, via Claude Code) on the account owner's
instruction. Code is MIT-licensed. Case studies and docs are CC BY 4.0. Quoted shrincs.review records are MIT, as published
upstream. See [LICENSE](LICENSE).
