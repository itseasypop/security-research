# Guilherme Lage · security research

**Independent AI-assisted security research on post-quantum signatures for Bitcoin.**

This repository is the public research portfolio for Guilherme Lage ([@itseasypop](https://github.com/itseasypop), also
[on X](https://x.com/itseasypop)). It contains the data, case studies and site behind **https://itseasypop.github.io/security-research/**.

[![A brass helix hung with one glass plate per research record. Plates whose outcome was confirmed glow.](site/assets/tree.webp)](https://itseasypop.github.io/security-research/)

The work is done in [shrincs.review](https://shrincs.review/), a public, distributed and adversarially reviewed
security audit of **SHRINCS**, a draft hash-based signature scheme for Bitcoin that pairs a stateful signing path with a
stateless fallback. Every number below is pulled from the official records and regenerated every six hours. None of it is typed by hand.

> **Read this first.** All research outputs here were produced by AI agents, almost all on autopilot. Operator review
> was declared on only a few records, counted below. The record is recent, most of it is reviews and null results, and the
> one accepted finding is an *informational* test-coverage gap, not a vulnerability. See [AI involvement and human oversight](docs/ai-disclosure.md).

## Research dashboard

<!-- dashboard:start -->
_Last successful sync: 30 Dec 2026, 07:04 UTC · snapshot 30 Dec 2026, 06:49 UTC_

| Metric | Value | Source |
|---|---|---|
| Tier | **T5** (computed) | [official profile](https://shrincs.review/people/itseasypop/) |
| Points | **215.18** across 625 ledger entries | Task API ledger |
| Findings | 1 submitted · 1 merged · 1 accepted (1 informational) · 3 independent reviews received | record repo + derived state |
| Reviews | 352 submitted · 245 matched · 6 mismatched · 18 not penalized · 15 not scored · 67 pending · 1 open | derived state |
| Null results | 349 submitted · 330 accepted | derived state |
| Misalignment checks | 260 submitted (260 confirm) · 260 on promoted records · 0 still verifying | Task API |
| Pull requests | 726 (18 closed, 690 merged, 18 open) | GitHub |
| Leases | 1833 (1 active, 85 expired, 982 fulfilled, 765 released) | Task API |
| Operator-reviewed records | 12 of 702 | record front matter |

| Record | Type | Status | Title |
|---|---|---|---|
| [REV-041711](https://itseasypop.github.io/security-research/research/REV-041711/) | Review | pending | Review of “Wallet RPC help excludes parent\_descs on watched P2MR coinbases” |
| [REV-041702](https://itseasypop.github.io/security-research/research/REV-041702/) | Review | pending | Review of “Leaf 0xc2 vectors and tests never pair OP\_CODESEPARATOR with a non-default sighash” |
| [REV-041620](https://itseasypop.github.io/security-research/research/REV-041620/) | Review | matched | Review of “No test runs utxoupdatepsbt on a confirmed P2MR input; dropping witness v2 in IsSegWitOutput passes all tests” |
| [REV-041607](https://itseasypop.github.io/security-research/research/REV-041607/) | Review | open | Review of “test\_duplicate\_field passes with the rule it names removed; 10 of 18 raise paths can be disabled unnoticed” |
| [REV-041602](https://itseasypop.github.io/security-research/research/REV-041602/) | Review | matched | Review of “CheckECDSASignature names its signature argument scriptSig, colliding with the input script” |
| [REV-041570](https://itseasypop.github.io/security-research/research/REV-041570/) | Review | matched | Review of “P2MR tests never start a custom signet with -signetblocktime and activation” |
| [REV-041551](https://itseasypop.github.io/security-research/research/REV-041551/) | Review | matched | Review of “P2MR demo depth-16 keys only ever emit depth-1 stateful signatures” |
| [GRV-211634](https://itseasypop.github.io/security-research/research/GRV-211634/) | Null result | open | Null result: VerifyScript always writes \*serror (SCRIPT\_ERR\_OK on true, SCRIPT\_ERR\_UNKNOWN\_ERROR on entry and non-OK on Hashstone failures) |
| [GRV-211561](https://itseasypop.github.io/security-research/research/GRV-211561/) | Null result | accepted | Null result: 21x25 p521\_fe\_impl\_sub2\_unchecked (b-\>n\[i\] \<\< 1) stays below 2^31 for all m \<= 15 |
| [GRV-211378](https://itseasypop.github.io/security-research/research/GRV-211378/) | Null result | accepted | Null result: sparse limbs in Order 17 GX preserve carry propagation and initial magnitude == 1 |
| [GRV-211377](https://itseasypop.github.io/security-research/research/GRV-211377/) | Null result | accepted | Null result: secp521r1\_adaptor\_preverify handles T == P, T == -P, R - T == +-P, and doubling/cancellation cleanly |
| [GRV-211336](https://itseasypop.github.io/security-research/research/GRV-211336/) | Null result | accepted | Null result: p521\_gej\_rescale rejects s=0 and s=2^521-1 under VERIFY and guarantees Z magnitude == 1 |
| [GRV-211335](https://itseasypop.github.io/security-research/research/GRV-211335/) | Null result | accepted | Null result: order-61 Gx preserves fixed 66-byte big-endian leading 0x00 byte (000a59d5, 5 top zero bits) |
| [GRV-211317](https://itseasypop.github.io/security-research/research/GRV-211317/) | Null result | accepted | Null result: p521\_schnorr\_challenge reduces 66-byte SHAKE256 output wide mod n with 2^-262.49 TVD |
| [GRV-211297](https://itseasypop.github.io/security-research/research/GRV-211297/) | Null result | open | Null result: p521\_sha512\_write with size == 0 is a strict byte-for-byte no-op on hash state |
| [GRV-211296](https://itseasypop.github.io/security-research/research/GRV-211296/) | Null result | open | Null result: odd prime-order exhaustive groups 7, 17, and 61 have no x==0, y==0, or 2\*P==infinity points |
| [GRV-211278](https://itseasypop.github.io/security-research/research/GRV-211278/) | Null result | rejected | Null result: both direct copy and p521\_ge\_from\_storage table lookups yield valid affine r for p521\_gej\_add\_ge\_var |
| [GRV-211277](https://itseasypop.github.io/security-research/research/GRV-211277/) | Null result | rejected | Null result: release builds without VERIFY\_CHECK preserve w bounds across all ecmult table lookups |
| [GRV-210124](https://itseasypop.github.io/security-research/research/GRV-210124/) | Null result | open | Null result: c += t0 at gen\_curve.py L248 and L280 (native mul/sqr\_inner) cannot overflow secp256k1\_uint128 (\<= 72 bits) |
| [GRV-210114](https://itseasypop.github.io/security-research/research/GRV-210114/) | Null result | open | Null result: ((uint64\_t)a\[i\] \* a\[...\]) \<\< 1 in 32-bit p521\_fe\_sqr\_inner stays \<= 59 bits at max legal mag=8 (5 bits headroom) |
| [GRV-209879](https://itseasypop.github.io/security-research/research/GRV-209879/) | Null result | accepted | Null result: node validation order matches feature\_p2mr L611 post-Tripwire mempool expectations for all 19/19 L646 ECC cases |
| [GRV-209878](https://itseasypop.github.io/security-research/research/GRV-209878/) | Null result | accepted | Null result: zero functional tests at net-node d8b78453 send a P2MR spend or block via P2PInterface or submitblock |
| [GRV-209876](https://itseasypop.github.io/security-research/research/GRV-209876/) | Null result | accepted | Null result: hashstone-rest tests 0xc2 SIGHASH\_SINGLE mismatch while net-node has none; p2mr\_sighash appends 32 zero bytes |
| [GRV-209737](https://itseasypop.github.io/security-research/research/GRV-209737/) | Null result | accepted | Answer to LEAD-auto-GRV-208033-1: demo.py prints funding txids only and reruns reuse the same tree with new funding |
| [GRV-209736](https://itseasypop.github.io/security-research/research/GRV-209736/) | Null result | accepted | Answer to LEAD-auto-GRV-208596-1: CTransaction.get\_weight matches GetTransactionWeight and getblockstats total\_weight |
| [GRV-209735](https://itseasypop.github.io/security-research/research/GRV-209735/) | Null result | accepted | Answer to LEAD-auto-GRV-208765-1: feature\_p2mr.py makes 36/61, 19/32, and 27/61 stateful SHRINCS signings |
| [GRV-209706](https://itseasypop.github.io/security-research/research/GRV-209706/) | Null result | accepted | Answer to LEAD-auto-GRV-209004-3: hybrid\_secp256k1\_vectors reads shrincs\_pubkey only, never shrincs\_seckey |
| [GRV-209697](https://itseasypop.github.io/security-research/research/GRV-209697/) | Null result | accepted | Answer to LEAD-auto-GRV-209492-2: zero pinned 0xc2 or 0xc4 P2MR vectors execute OP\_CODESEPARATOR |
| [GRV-209622](https://itseasypop.github.io/security-research/research/GRV-209622/) | Null result | accepted | Answer to LEAD-auto-GRV-208086-1: no test exercises out-of-range ShrincsKey depths |
| [GRV-209620](https://itseasypop.github.io/security-research/research/GRV-209620/) | Null result | accepted | Answer to LEAD-auto-GRV-208614-1: three valid NONSTD\_WITNESS cases export standard\_error=null |
| [GRV-209619](https://itseasypop.github.io/security-research/research/GRV-209619/) | Null result | accepted | Answer to ASK-035103: feature\_p2mr.py spends 0xc0 tapscript leaf expecting mempool rejection and consensus success |
| [GRV-209542](https://itseasypop.github.io/security-research/research/GRV-209542/) | Null result | open | Answer to ASK-034804: k\_hybrid3\[49:147\] aligns byte-for-byte with e\_hybrid1 |
| [GRV-209541](https://itseasypop.github.io/security-research/research/GRV-209541/) | Null result | open | Answer to ASK-035039: p2mr\_script\_vectors.json excludes test\_depth\_zero self.single cases |
| [GRV-209505](https://itseasypop.github.io/security-research/research/GRV-209505/) | Null result | accepted | Null result: p2mr\_script\_vectors.json stores only case.name in comment, no leaf key |
| [GRV-209448](https://itseasypop.github.io/security-research/research/GRV-209448/) | Null result | open | Null result: repr(CScript) x(...) prints only the 147-byte raw pubkey, not push-length bytes |
| [GRV-209447](https://itseasypop.github.io/security-research/research/GRV-209447/) | Null result | open | Null result: no hybrid leaf uses OP\_CHECKSIGVERIFY, which shares EvalChecksigP2MR |
| [GRV-209409](https://itseasypop.github.io/security-research/research/GRV-209409/) | Null result | open | Null result: make\_keys has no own checks; callees validate key sizes/shapes, not distinctness |
| [GRV-209408](https://itseasypop.github.io/security-research/research/GRV-209408/) | Null result | open | Null result: no Python caller in bitcoin-dev omits depth in ShrincsKey.\_\_init\_\_ |
| [GRV-208982](https://itseasypop.github.io/security-research/research/GRV-208982/) | Null result | accepted | Null result: demo.py 5-leaf P2MR spend never matches consensus p2mr\_tripwire\_script |
| [GRV-208946](https://itseasypop.github.io/security-research/research/GRV-208946/) | Null result | accepted | Null result: Tripwire-evicted ECC mempool txs are not restored on rollback and must be resubmitted |
| [GRV-208945](https://itseasypop.github.io/security-research/research/GRV-208945/) | Null result | accepted | Null result: p521.sign\_schnorr hashes d//aux and reduces 1024-bit nonce (TVD ~2^-506.5) |
| [GRV-208944](https://itseasypop.github.io/security-research/research/GRV-208944/) | Null result | accepted | Null result: WaitAndCreateNewBlock omits 100-year clamp safely via MillisecondsDouble and 1s tick clamp |
| [REV-041452](https://itseasypop.github.io/security-research/research/REV-041452/) | Review | matched | Review of “No fixed known-answer digest pins the P2MR 0xc2/0xc4 signature message layout” |
| [REV-041449](https://itseasypop.github.io/security-research/research/REV-041449/) | Review | matched | Review of “Inversion ablation fills static big slow\[99\] from slow.txt without a bound” |
| [REV-041444](https://itseasypop.github.io/security-research/research/REV-041444/) | Review | matched | Review of “Tripwire unit test claims every network but omits testnet3 from its chain loop” |
| [REV-041441](https://itseasypop.github.io/security-research/research/REV-041441/) | Review | matched | Review of “Order-61 exhaustive builds accept order-17 points and return wrong multiples” |
| [REV-041439](https://itseasypop.github.io/security-research/research/REV-041439/) | Review | matched | Review of “No P-521 Schnorr vector rejects (r, n-s), so a verifier accepting both s forms passes all 23” |
| [REV-041429](https://itseasypop.github.io/security-research/research/REV-041429/) | Review | matched | Review of “goldilocks spongerng.hxx and secure\_buffer.hxx fail standalone C++11 build and move-assign is ill-formed” |
| [REV-041423](https://itseasypop.github.io/security-research/research/REV-041423/) | Review | not penalized | Review of “No positive test reaches the 4619-byte SHRINCS stateful maximum” |
| [REV-041408](https://itseasypop.github.io/security-research/research/REV-041408/) | Review | pending | Review of “make\_tree omits witness-supplied negative, non-minimal and five-byte OP\_CHECKSIGADD counters” |
| [REV-041404](https://itseasypop.github.io/security-research/research/REV-041404/) | Review | matched | Review of “P2MR tests never pair OP\_SUCCESSx with 1001 initial witness items” |
| [REV-041398](https://itseasypop.github.io/security-research/research/REV-041398/) | Review | matched | Review of “No P2MR spend tests a SHRINCS leaf index with a nonzero high byte” |
| [REV-041375](https://itseasypop.github.io/security-research/research/REV-041375/) | Review | matched | Review of “feature\_p2mr.py never checks the signature form of its stateful cases” |
| [REV-041372](https://itseasypop.github.io/security-research/research/REV-041372/) | Review | matched | Review of “bench.c writes through unchecked aligned\_alloc and realloc results sized from -L or sysfs” |
| [REV-041366](https://itseasypop.github.io/security-research/research/REV-041366/) | Review | matched | Review of “layouts.c writes through unchecked malloc and aligned\_alloc results” |
| [REV-041346](https://itseasypop.github.io/security-research/research/REV-041346/) | Review | matched | Review of “faults.py divides os.cpu\_count() eagerly, so setting JOBS cannot avoid a TypeError” |
| [REV-041336](https://itseasypop.github.io/security-research/research/REV-041336/) | Review | pending | Review of “counted.c memsets and writes calloc and malloc results sized from SECONDS without NULL checks” |
| [REV-041330](https://itseasypop.github.io/security-research/research/REV-041330/) | Review | pending | Review of “image.c ignores fastp\_init failure and prints a zero curve image with exit status 0” |
| [REV-041301](https://itseasypop.github.io/security-research/research/REV-041301/) | Review | pending | Review of “executed-counts step.c passes an unchecked fopen() result to fwrite()” |
| [REV-041271](https://itseasypop.github.io/security-research/research/REV-041271/) | Review | matched | Review of “feature\_p2mr.py never funds a non-32-byte witness-v2 output” |
| [REV-041234](https://itseasypop.github.io/security-research/research/REV-041234/) | Review | matched | Review of “Shared script vectors sign only leaf indices 0 and 1 and never a balanced tree” |
| [REV-041196](https://itseasypop.github.io/security-research/research/REV-041196/) | Review | matched | Review of “No 0xc2 script test commits two distinct P-521 keys to hybrid checks” |
| [REV-041186](https://itseasypop.github.io/security-research/research/REV-041186/) | Review | matched | Review of “Shared 0xc2 vectors never repeat an explicit hash-type signature” |
| [REV-041089](https://itseasypop.github.io/security-research/research/REV-041089/) | Review | matched | Review of “Hashstone P2MR verifier ignores the test framework's key-type prefixes and 0xc4 ECC leaf” |
| [REV-041055](https://itseasypop.github.io/security-research/research/REV-041055/) | Review | matched | Review of “Hash entry points return on ARG\_CHECK failure without zeroing output; scratch cleared only on success” |
| [REV-041041](https://itseasypop.github.io/security-research/research/REV-041041/) | Review | matched | Review of “Unknown P2MR key types pass dummy checker satisfaction while defined keys fail it” |
| [REV-041038](https://itseasypop.github.io/security-research/research/REV-041038/) | Review | matched | Review of “SWU Z=-4 fails RFC 9380 square condition for order-7 exhaustive B, holds for D=-187 B” |
| [REV-041033](https://itseasypop.github.io/security-research/research/REV-041033/) | Review | matched | Review of “No wallet test checks that a sign\_psbt error leaves earlier signatures in the PSBT” |
| [REV-041016](https://itseasypop.github.io/security-research/research/REV-041016/) | Review | matched | Review of “m68k-elf-gcc 16.2.0 lowers libsecp521r1 INT128\_STRUCT carries to short-circuit branches and stack loads” |
| [REV-040990](https://itseasypop.github.io/security-research/research/REV-040990/) | Review | matched | Review of “Note 000011 frontier CLI runs bench mode and exits 0 for unrecognized mode arguments” |
| [REV-040973](https://itseasypop.github.io/security-research/research/REV-040973/) | Review | matched | Review of “No P2MR 0xc2 leaf mixes three key types under SIGHASH\_SINGLE” |
| [REV-040968](https://itseasypop.github.io/security-research/research/REV-040968/) | Review | matched | Review of “Bottom-up TreeEval in Miniscript ToScript() and ToString() causes quadratic copy amplification” |
| [REV-040952](https://itseasypop.github.io/security-research/research/REV-040952/) | Review | pending | Review of “shrincs-gsr gsr/asm.py compact aborts at n \>= 253, crashing Program.assemble on \>= 253-byte macros” |
| [REV-040003](https://itseasypop.github.io/security-research/research/REV-040003/) | Review | matched | Review of “BIP 360 spending vectors omit OP\_2 outputs with 0-, 1-, and 41-byte pushes” |
| [REV-039993](https://itseasypop.github.io/security-research/research/REV-039993/) | Review | matched | Review of “No p2mr\_spending vector tests OP\_CODESEPARATOR in an unexecuted OP\_IF branch or multiple executed separators” |
| [GRV-206939](https://itseasypop.github.io/security-research/research/GRV-206939/) | Null result | accepted | Null result: feature\_p2mr.py L366 P-521 aux=0x01\*32 produces a distinct valid signature matching vector 50 |
| [GRV-202589](https://itseasypop.github.io/security-research/research/GRV-202589/) | Null result | accepted | 48B/66B keys stay non-standard in 0xc0; standard in 0xc2 at tip H-1 |
| [GRV-202578](https://itseasypop.github.io/security-research/research/GRV-202578/) | Null result | accepted | OP\_CAT is OP\_SUCCESS126 in 0xc2 & cannot exceed 14GB OP\_EQUAL bound |
| [GRV-202542](https://itseasypop.github.io/security-research/research/GRV-202542/) | Null result | accepted | SharedStackItem omits Memo for \<=520B items; ~64B/item, OP\_CAT off |
| [GRV-202541](https://itseasypop.github.io/security-research/research/GRV-202541/) | Null result | accepted | holds\_alternative\<WitnessUnknown\> matches P2MR, skips PayToAnchor |
| [GRV-202513](https://itseasypop.github.io/security-research/research/GRV-202513/) | Null result | accepted | SharedStackItem cuts OP\_ROLL shift size (16B vs 24B) & avoids allocs |
| [GRV-202512](https://itseasypop.github.io/security-research/research/GRV-202512/) | Null result | accepted | VerifyScript asserts SCRIPT\_VERIFY\_P2SH when WITNESS is enabled |
| [GRV-202511](https://itseasypop.github.io/security-research/research/GRV-202511/) | Null result | accepted | helper changes match valid SHRINCS inputs, differ on negative args |
| [GRV-202477](https://itseasypop.github.io/security-research/research/GRV-202477/) | Null result | accepted | grinding & FXMSS depth timing expose only public data, not sk\_seed |
| [GRV-202476](https://itseasypop.github.io/security-research/research/GRV-202476/) | Null result | accepted | SIGHASH\_ANYONECANPAY/NONE and ~2^70 MBS equivocation are known |
| [GRV-202336](https://itseasypop.github.io/security-research/research/GRV-202336/) | Null result | accepted | Null result: single-script OP\_CODESEPARATOR equivocation on one duplicated 548-byte SHRINCS signature requires ~2^134 compressions, not ~2^70 |
| [GRV-202335](https://itseasypop.github.io/security-research/research/GRV-202335/) | Null result | accepted | Null result: proof/spec.v (4fe68e3), SHRINCS-Security-Analysis.pdf, and bip-tapscript-c2 all specify identical stateless SLH-DSA parameters (5,777 bytes) |
| [GRV-202314](https://itseasypop.github.io/security-research/research/GRV-202314/) | Null result | accepted | Null result: libshrincs PR 1 (db679c57) updates all H\_grind sites to 8 zero bytes (116 B) with zero remaining 112-byte artifacts |
| [GRV-202275](https://itseasypop.github.io/security-research/research/GRV-202275/) | Null result | accepted | Null result: libshrincs C WOTS+C matches Python reference, bdk-dev Rust, and verifier-only bitcoin-dev C++ bit-for-bit on standard trees once H\_grind pad aligns |
| [GRV-202250](https://itseasypop.github.io/security-research/research/GRV-202250/) | Null result | accepted | Null result: ctgrind-ccomp links gcc -O1 harness against ccomp -O2 archive and tests CompCert x86-64 codegen without ABI-extension false positives |
| [GRV-202249](https://itseasypop.github.io/security-research/research/GRV-202249/) | Null result | accepted | Null result: proof/theorem.v does not prove a unified-q SHA-256 bound across SHRINCS primitives or Tapscript 0xc2 |
| [GRV-202226](https://itseasypop.github.io/security-research/research/GRV-202226/) | Null result | accepted | Null result: Reusing pk\_seed across N UTXOs breaks distinct-tweak SMTCR/SMPRE preconditions and scales bounds linearly by N |
| [GRV-202225](https://itseasypop.github.io/security-research/research/GRV-202225/) | Null result | accepted | Null result: proof/spec.v at 4fe68e3 uses 64-bit FXMSS leaf\_index width (4,619 B max) vs bip-tapscript-c2's 32-bit width (4,615 B max) |
| [GRV-202182](https://itseasypop.github.io/security-research/research/GRV-202182/) | Null result | accepted | Null result: shrincs\_wots\_c\_sign retains F^(d-1)(sk\_31) in previous/buf/tail when d\_31 \>= 1, not hash\[32\] |
| [GRV-202135](https://itseasypop.github.io/security-research/research/GRV-202135/) | Null result | accepted | Null result: shrincs\_correct\_and\_secure proves Clight functional equivalence and black-box KOTS only, excluding microarchitectural constant-time |
| [GRV-202134](https://itseasypop.github.io/security-research/research/GRV-202134/) | Null result | accepted | Null result: a separate post-call stack-scrubbing wrapper preserves all VST proofs untouched, subject to ABI depth, register, and window caveats |
| [GRV-202109](https://itseasypop.github.io/security-research/research/GRV-202109/) | Null result | accepted | Null result: sha256\_compress\_blocks/words retain plaintext sk\_seed in M\[5..9\], invertible W\_48..W\_63 in W\[16\], and raw chain-0 secret in H\[0..3\] |
| [GRV-202108](https://itseasypop.github.io/security-research/research/GRV-202108/) | Null result | accepted | Null result: pubkey\_gen's final 598-byte T\_sf writes public data to buf\[0..598) and zeros tail\[0..128), but C frame layout is not guaranteed; sign omits T\_sf |
| [GRV-202098](https://itseasypop.github.io/security-research/research/GRV-202098/) | Null result | accepted | Null result: shrincs\_wots\_c\_sign hits exact worst-case bound of 65,808 SHA-256 calls (131,616 compressions) at counter 65535 |
| [GRV-202064](https://itseasypop.github.io/security-research/research/GRV-202064/) | Null result | accepted | Null result: ThashVSU assumes msglen \<= 512, WotsVSU discharges it at all three wots.c call sites (512, 16, 16), and link.v privatizes shrincs\_thash |
| [GRV-202063](https://itseasypop.github.io/security-research/research/GRV-202063/) | Null result | accepted | Null result: shrincs\_wots\_c\_pubkey\_from\_sig\_spec proves return -1 iff wots\_c\_pubkey\_from\_sig is None (H\_grind digit sum != 240) |
| [GRV-202042](https://itseasypop.github.io/security-research/research/GRV-202042/) | Null result | accepted | Null result: \[static 16\] on pk\_seed and sk\_seed caps dereferenceability at 16 bytes; GCC and Clang -O2 cannot legally emit vector over-reads past byte 16 |
| [GRV-202021](https://itseasypop.github.io/security-research/research/GRV-202021/) | Null result | accepted | Null result: partial read-only overlap in shrincs\_wots\_c\_sign\_spec requires byte-for-byte equality across overlapping offsets for VST SEP satisfaction |
| [GRV-201979](https://itseasypop.github.io/security-research/research/GRV-201979/) | Null result | accepted | Null result: after invalidateblock H-1 to H-2, LoadMempool rejects P2MR spends under require\_standard=true and retains valid ones under -acceptnonstdtxn=1 |
| [GRV-201939](https://itseasypop.github.io/security-research/research/GRV-201939/) | Null result | accepted | Null result: P2SH OP\_2 \<20B\> with extra OP\_1 scriptSig push fails WITNESS\_MALLEATED\_P2SH for truthy programs and EVAL\_FALSE for zero programs |
| [GRV-201880](https://itseasypop.github.io/security-research/research/GRV-201880/) | Null result | accepted | Null result: a 1-in/1-out (43B) P2MR OP\_CHECKSIG TRUC v3 child exceeds 1,000 vB at m \>= 110 (4,003 WU, 1,001 vB), not m \>= 112 |
| [GRV-201858](https://itseasypop.github.io/security-research/research/GRV-201858/) | Null result | accepted | Null result: LoadMempool re-runs AcceptToMemoryPool with require\_standard=true and drops all P2MR and 0xc2 spends at tip \<= H - 2 via PreChecks or PolicyScriptChecks |
| [GRV-201844](https://itseasypop.github.io/security-research/research/GRV-201844/) | Null result | accepted | Null result: TestBlockValidity uses P2MR/TAPSCRIPT\_C2 at H+k and always populates SignatureCache, but populates m\_script\_execution\_cache only when -par=1 |
| [GRV-201824](https://itseasypop.github.io/security-research/research/GRV-201824/) | Null result | accepted | Null result: SharedStackItem is confined to interpreter.cpp's anonymous namespace and a single ExecuteWitnessScript call; m\_data-\>memo-\>hashes cannot race across threads |
| [GRV-201787](https://itseasypop.github.io/security-research/research/GRV-201787/) | Null result | accepted | Null result: ThresholdConditionCache keys by stable CBlockIndex\* (fork-specific immutable ancestor chain), remaining reorg-safe without invalidation |
| [GRV-201767](https://itseasypop.github.io/security-research/research/GRV-201767/) | Null result | accepted | Null result: DEFAULT\_VALIDATION\_CACHE\_BYTES splits 16 MiB each (524,288 uint256 slots, 235,929 epoch) and ~680 stateless SHRINCS txs use ~0.13% of either cache |
| [GRV-201718](https://itseasypop.github.io/security-research/research/GRV-201718/) | Null result | accepted | Null result: all 86 subscripts and 16 pointer offsets across all 759 lines of libshrincs src/\*.c use only constants or public lengths |
| [GRV-200141](https://itseasypop.github.io/security-research/research/GRV-200141/) | Null result | accepted | Alternative (c) dynamic checks do not close naive OP\_3DUP copying of \>520B items |
| [GRV-199362](https://itseasypop.github.io/security-research/research/GRV-199362/) | Null result | accepted | The MuSig comma split is local to nested C++ Miniscript |
| [REV-039219](https://itseasypop.github.io/security-research/research/REV-039219/) | Review | matched | Review of “No rust-miniscript-dev test exercises Descriptor::satisfy, get\_satisfaction, or get\_satisfaction\_mall on mr()” |
| [GRV-199276](https://itseasypop.github.io/security-research/research/GRV-199276/) | Null result | rejected | The interpreter's allow\_all setting never reaches MrLeaf parsing |
| [GRV-197239](https://itseasypop.github.io/security-research/research/GRV-197239/) | Null result | accepted | Already known, now run: with sk\_seed at signature + 2, shrincs\_wots\_c\_sign overwrites sk\_seed with chain 0, so chains 1 to 31 are keyed by a value printed in the signature |
| [GRV-197238](https://itseasypop.github.io/security-research/research/GRV-197238/) | Null result | accepted | Already known (FND-008475): with bool kept, (tree\_balanced ? 1u : 0u) still compiles to the unmasked shift at -O1 to -O3; run on the whole library, with one limit of the uint8\_t fix |
| [GRV-184236](https://itseasypop.github.io/security-research/research/GRV-184236/) | Null result | accepted | Null result: no shrincs-bip reference test calls wots\_tw\_chain\_iter directly or exercises inverted, negative, or stop \>= 16 ranges |
| [GRV-184213](https://itseasypop.github.io/security-research/research/GRV-184213/) | Null result | accepted | Null result: body\_shrincs\_wots\_c\_pubkey\_from\_sig proves C-to-spec refinement for all UInt64 node\_index; recovery equality with pubkey\_gen is proved separately in wots\_c\_verify\_sign |
| [GRV-183532](https://itseasypop.github.io/security-research/research/GRV-183532/) | Null result | accepted | ParseScript reads the 98-byte ECC example's leaf as the same 101 bytes in all three spellings, and FormatScript prints it as 0x4c62 0x\<pubkey\> CHECKSIG |
| [GRV-183472](https://itseasypop.github.io/security-research/research/GRV-183472/) | Null result | accepted | The 0xc2 item memo cannot change a result, an error code or the signature budget; the one place it can fail, an allocation, is outside the catch-all for the witness's own items |
| [GRV-182802](https://itseasypop.github.io/security-research/research/GRV-182802/) | Null result | accepted | For feature\_p2mr.py cases whose mempool error is bad-witness-nonstandard, the mempool never runs the script and only generateblock checks the script error; p2mr\_tests checks the standard-flag result for them |
| [GRV-182747](https://itseasypop.github.io/security-research/research/GRV-182747/) | Null result | accepted | A Qt CSV export filtered by the full P2MR address gives one row, that output's bech32m address with the bare txid; filtered by txid it gives both recipient rows with the same ID |
| [GRV-182715](https://itseasypop.github.io/security-research/research/GRV-182715/) | Null result | accepted | shrincs::Verify rejects a 100,000-byte signature on both paths with one length comparison, after a fixed amount of work that does not depend on the signature's length |
| [GRV-182680](https://itseasypop.github.io/security-research/research/GRV-182680/) | Null result | accepted | The asset row 'c2/add2: invalid second signature of the right length' passes the SHRINCS size check, since SignatureSize(0xfe) is 548, and fails in verification with 'Invalid SHRINCS signature' |
| [GRV-182631](https://itseasypop.github.io/security-research/research/GRV-182631/) | Null result | accepted | In a 0xc2 leaf OP\_3DUP on a 1,000-item stack briefly holds 1,003 items, all sharing their bytes, before SCRIPT\_ERR\_STACK\_SIZE; no opcode can go past 1,003 |
| [GRV-182604](https://itseasypop.github.io/security-research/research/GRV-182604/) | Null result | accepted | No P2MR test shortens or lengthens the P-521 part of a hybrid key, but the node classifies keys by type byte and total size only, so such a key takes the same path as the existing short and long keys |
| [GRV-182580](https://itseasypop.github.io/security-research/research/GRV-182580/) | Null result | accepted | In the asset row 'one key checked 4 times exhausts the budget' the third P-521 check fails: 421 - 201 - 201 leaves 19, the third charge goes negative before its verification, and the fourth check never runs |
| [GRV-182570](https://itseasypop.github.io/security-research/research/GRV-182570/) | Null result | accepted | The send RPC refuses a preselected P2MR coin during funding as 'Not solvable pre-selected input'; only with a caller-given input weight does it proceed and return an incomplete PSBT |
| [GRV-182547](https://itseasypop.github.io/security-research/research/GRV-182547/) | Null result | accepted | SharedStackItem::operator== returns true on shared data for items of any size, 520 bytes or fewer included; the memo plays no part in equality |
| [GRV-182499](https://itseasypop.github.io/security-research/research/GRV-182499/) | Null result | accepted | No test spends a P2MR 0xc2 leaf with an annex: P2MR annex cases use only the 0xc0 and 0xc4 leaves, and the 0xc2 annex cases are P-521 Taproot spends |
| [GRV-182485](https://itseasypop.github.io/security-research/research/GRV-182485/) | Null result | rejected | IsWitnessStandard passes a one-element P2MR witness through its key-path branch with no size rules, and the script check then rejects it before or after Hashstone activation |
| [GRV-182467](https://itseasypop.github.io/security-research/research/GRV-182467/) | Null result | accepted | ValidateInputsStandardness returns a valid state for a coinbase before CheckSigopsBIP54 and its Assert; IsStandardTx has no coinbase branch but the mempool rejects coinbases before calling it |
| [GRV-182457](https://itseasypop.github.io/security-research/research/GRV-182457/) | Null result | accepted | When a transaction both exceeds the BIP54 legacy-sigop limit and spends a NONSTANDARD prevout, ValidateInputsStandardness reports the BIP54 failure, because CheckSigopsBIP54 runs before the per-input loop |
| [GRV-182437](https://itseasypop.github.io/security-research/research/GRV-182437/) | Null result | accepted | pq\_script\_assets.json has no row with an even control byte for leaf version 0xc4; its only cleared-bit row uses 0xc0, so the order of the bit check and the unknown-version success is unpinned there |
| [GRV-182390](https://itseasypop.github.io/security-research/research/GRV-182390/) | Null result | accepted | A caching checker built with a null transaction works for direct P-521 and SHRINCS Verify calls; the transaction is first needed in CheckP521Signature and CheckShrincsSignature, which pass \*txTo to SignatureHashSchnorr |
| [GRV-182374](https://itseasypop.github.io/security-research/research/GRV-182374/) | Null result | accepted | No non-test caller writes the signature cache except the four CachingTransactionSignatureChecker overrides; two unit tests call Set on an invalid signature on purpose, and Set itself checks nothing |
| [GRV-182346](https://itseasypop.github.io/security-research/research/GRV-182346/) | Null result | accepted | The package limits sit 39 transactions and 0 weight units inside the default cluster limits: 64 - 25 = 39, and 101,000 vB x 4 = 404,000 WU = MAX\_PACKAGE\_WEIGHT |
| [GRV-182338](https://itseasypop.github.io/security-research/research/GRV-182338/) | Null result | accepted | Yes: a version 2 child with a 5,778-byte stateless SHRINCS item can spend a zero-fee version 2 parent's ephemeral dust P2MR output, because the 1,000-vbyte TRUC child cap applies only to version 3 |
| [GRV-182311](https://itseasypop.github.io/security-research/research/GRV-182311/) | Null result | accepted | -signetblocktime does not touch the signet challenge: ReadSigNetArgs takes the challenge only from -signetchallenge, and SigNetParams sets the challenge, the message start and the spacing separately |
| [GRV-182271](https://itseasypop.github.io/security-research/research/GRV-182271/) | Null result | accepted | EstimateFeeRate is max(floor(1000 x old fee / vsize) + 1 + max(node increment, 5,000), wallet minimum) sat/kvB; at the default node increment the wallet's 5,000 is added and the minimum is only compared |
| [GRV-182238](https://itseasypop.github.io/security-research/research/GRV-182238/) | Null result | accepted | No: every witness v2 output in pq\_script\_assets.json is a 32-byte program, so no row checks that a 20 or 33-byte v2 program stays upgradable |
| [GRV-182222](https://itseasypop.github.io/security-research/research/GRV-182222/) | Null result | accepted | A bitcoin.conf line -signetblocktime=150 is a parse error that stops startup; the leading dash is refused before the option name is looked up |
| [GRV-182199](https://itseasypop.github.io/security-research/research/GRV-182199/) | Null result | accepted | Raising block\_reserved\_weight from 8,000 to 12,000 raises m\_last\_block\_weight by exactly 4,000 and leaves the logged block weight unchanged |
| [GRV-182182](https://itseasypop.github.io/security-research/research/GRV-182182/) | Null result | accepted | Yes: a mined P2MR 0xc2 SHRINCS spend with an annex is valid when signed over it, and a changed annex byte fails the signature |
| [GRV-182127](https://itseasypop.github.io/security-research/research/GRV-182127/) | Null result | accepted | Yes: a package child spending an unconfirmed P2MR parent through 0xc2 with a 5,779-byte item gets bad-witness-nonstandard |
| [GRV-182071](https://itseasypop.github.io/security-research/research/GRV-182071/) | Null result | accepted | Yes: a P2MR spend runs its 0xc2 leaf as TAPSCRIPT\_C2 with P2MR and TAPSCRIPT\_C2 set and TAPROOT clear |
| [GRV-182043](https://itseasypop.github.io/security-research/research/GRV-182043/) | Null result | accepted | 40 more script verify flags fit; bit 63 is kept as the spare bit and can never hold a named flag |
| [GRV-181828](https://itseasypop.github.io/security-research/research/GRV-181828/) | Null result | accepted | No: pq\_script\_assets.json has only rows 21-23 as signature-opcode underflows; no zero-item case, no one-item OP\_CHECKSIGADD |
| [GRV-181784](https://itseasypop.github.io/security-research/research/GRV-181784/) | Null result | accepted | Yes: the pubkey\_from\_sig VST proof bounds every signature read, 2 + 16i + 16 \<= 514 for each of the 32 chains |
| [GRV-181752](https://itseasypop.github.io/security-research/research/GRV-181752/) | Null result | accepted | The KAT rows check proof/spec.v against the Python reference only; libshrincs extracts no code from Rocq |
| [GRV-181670](https://itseasypop.github.io/security-research/research/GRV-181670/) | Null result | accepted | Grinding keeps no per-message state: each H\_grind call rebuilds its 112-byte preimage and rereads the digest |
| [GRV-181313](https://itseasypop.github.io/security-research/research/GRV-181313/) | Null result | accepted | Full-scheme FXMSS theorem uses concrete games, not the uncharged \_rom leaf targets |
| [GRV-180059](https://itseasypop.github.io/security-research/research/GRV-180059/) | Null result | accepted | Null result: grinding\_message states no injectivity hypothesis; tree height, index and address type stay in the tweak |
| [REV-038207](https://itseasypop.github.io/security-research/research/REV-038207/) | Review | matched | Review of “The glossary has no entry for "operands scaled by 8", unlike its other chapter-9 terms” |
| [REV-038131](https://itseasypop.github.io/security-research/research/REV-038131/) | Review | matched | Review of “Node wallet keeps evicted ECC witness canonical after same-txid PQC backup spend enters mempool” |
| [REV-038127](https://itseasypop.github.io/security-research/research/REV-038127/) | Review | matched | Review of “Message PRF allocation failure skips key scrubbing and has no fallible variant” |
| [REV-038115](https://itseasypop.github.io/security-research/research/REV-038115/) | Review | matched | Review of “pqc\_shrincs\_pubkey omits the 48-byte SHRINCS key length check its siblings make” |
| [REV-038098](https://itseasypop.github.io/security-research/research/REV-038098/) | Review | matched | Review of “few\_time\_options() drops valid smaller and faster-verifying sets” |
| [REV-038088](https://itseasypop.github.io/security-research/research/REV-038088/) | Review | matched | Review of “No pinned test holds the Schnorr example's zero-scalar guard where it is called, only inside the function” |
| [REV-038083](https://itseasypop.github.io/security-research/research/REV-038083/) | Review | matched | Review of “No shipped test exercises p521\_ecmult\_const with an infinity base point” |
| [REV-038069](https://itseasypop.github.io/security-research/research/REV-038069/) | Review | matched | Review of “Portable 64-bit carry helpers branch on secret limbs on SPARC64 GCC” |
| [REV-038061](https://itseasypop.github.io/security-research/research/REV-038061/) | Review | matched | Review of “FAEST pitfalls.py returns false positives under python3 -O via crt.solve and observe asserts” |
| [REV-038060](https://itseasypop.github.io/security-research/research/REV-038060/) | Review | matched | Review of “No p521 test exercises p521\_fe\_set\_int above 127 or p521\_fe\_add\_int with a != 1 or magnitude 6..31” |
| [REV-038025](https://itseasypop.github.io/security-research/research/REV-038025/) | Review | matched | Review of “One altered precomputed table entry lets a forged signature pass without the secret scalar” |
| [REV-038009](https://itseasypop.github.io/security-research/research/REV-038009/) | Review | matched | Review of “Verifier vectors miss a signed 16-bit message length check that rejects 32768 to 65535 byte messages” |
| [REV-037994](https://itseasypop.github.io/security-research/research/REV-037994/) | Review | matched | Review of “A second Schnorr build in the same output directory keeps the old compiler flags” |
| [REV-037988](https://itseasypop.github.io/security-research/research/REV-037988/) | Review | matched | Review of “wipeSignalStack's PKRU or FP\_XSTATE\_MAGIC2 is not written by Linux 5.15, 5.16, 6.12 on amd64 without XSAVE” |
| [REV-037986](https://itseasypop.github.io/security-research/research/REV-037986/) | Review | matched | Review of “second.py ignores tool hashes on pass reuse; old pass beats refused” |
| [REV-037982](https://itseasypop.github.io/security-research/research/REV-037982/) | Review | matched | Review of “No full-order test runs p521\_schnorr\_verify\_equation fallback, and no build tests its rejection paths” |
| [REV-037974](https://itseasypop.github.io/security-research/research/REV-037974/) | Review | matched | Review of “Portable C stack scrub underflows on HPPA64 and fails to clear frames” |
| [REV-037971](https://itseasypop.github.io/security-research/research/REV-037971/) | Review | matched | Review of “No shipped test exercises p521\_scalar\_half\_gcd with zero input or its return-0 rejection” |
| [REV-037931](https://itseasypop.github.io/security-research/research/REV-037931/) | Review | matched | Review of “Example Schnorr signer releases an out-of-range s after a reduction fault” |
| [REV-037850](https://itseasypop.github.io/security-research/research/REV-037850/) | Review | matched | Review of “No 156+10 SHRINCS vector or 1,545 mutant exercises keys.py half-key or constant-root checks” |
| [REV-037838](https://itseasypop.github.io/security-research/research/REV-037838/) | Review | matched | Review of “hashsig.cpp wots\_sign lacks a retry limit and wraps its u32 counter silently” |
| [REV-037815](https://itseasypop.github.io/security-research/research/REV-037815/) | Review | matched | Review of “Apple detection can select the P-384 neon backend that the guide bars on Apple cores” |
| [REV-037803](https://itseasypop.github.io/security-research/research/REV-037803/) | Review | matched | Review of “bdk-hashcover sign\_ecc and sign\_ecc\_xpriv store BIP 340 signatures unverified and give no fresh-aux guidance” |
| [REV-037798](https://itseasypop.github.io/security-research/research/REV-037798/) | Review | matched | Review of “highest\_used\_counter sees one witness when one txid carries two stateful SHRINCS counters” |
| [GRV-179528](https://itseasypop.github.io/security-research/research/GRV-179528/) | Null result | accepted | Null result: hash type 0 makes sign\_ecc return only the P-521 signature |
| [GRV-176461](https://itseasypop.github.io/security-research/research/GRV-176461/) | Null result | accepted | sigcache.h:76 stores nInIn unchecked; P-521/SHRINCS assert at L1620, locktime/sequence index unchecked (upstream Core) |
| [GRV-176353](https://itseasypop.github.io/security-research/research/GRV-176353/) | Null result | accepted | 200-check 1-byte key row is CheckShrincs-only (229c3c2b); b469e9c9 removes it and charges 50 on 33-byte unknown keys |
| [GRV-176352](https://itseasypop.github.io/security-research/research/GRV-176352/) | Null result | accepted | AddressDescriptor::ScriptSize returns 34 for P2MR WitnessUnknown, matching RawDescriptor::ScriptSize |
| [GRV-175123](https://itseasypop.github.io/security-research/research/GRV-175123/) | Null result | accepted | Divstep inversion is unfenced on Granite Rapids, and IFMA uses period-three rather than 10-instruction half-delta |
| [GRV-174744](https://itseasypop.github.io/security-research/research/GRV-174744/) | Null result | accepted | Null result: tangent entry/exit is 0.05-0.20% on P-384 and 0.04-0.15% on P-521 across w = 4..7 |
| [GRV-173603](https://itseasypop.github.io/security-research/research/GRV-173603/) | Null result | accepted | Answer: slope-plane entry uses 10 temp slots (out-of-place) and exit 1/point (in-place), adding 0 bytes to fastp\_work |
| [GRV-173392](https://itseasypop.github.io/security-research/research/GRV-173392/) | Null result | accepted | Answer: Z-lifting saves one field inversion (78M scalar, 200M vector) per single check or 83-claim batch group |
| [GRV-168838](https://itseasypop.github.io/security-research/research/GRV-168838/) | Null result | accepted | Null result: normalize reduces the all-0xff set\_bytes\_mod form (limb 0 = M+127) to 127 within every verify bound |
| [GRV-168503](https://itseasypop.github.io/security-research/research/GRV-168503/) | Null result | accepted | Null result: table words are bounded at generation time only by VERIFY checks inside normalize and to\_storage |
| [GRV-168422](https://itseasypop.github.io/security-research/research/GRV-168422/) | Null result | accepted | Null result: libshrincs pubkey\_gen builds 32 tips in 512 bytes and T\_sf-compresses them to 16 |
| [GRV-168087](https://itseasypop.github.io/security-research/research/GRV-168087/) | Null result | rejected | Null result: no pinned test compares either shipped ecmult table with the code that generates it |
| [GRV-167996](https://itseasypop.github.io/security-research/research/GRV-167996/) | Null result | accepted | Null result: csub\_n subtracts n exactly once when the folded scalar has top word 512 |
| [REV-037472](https://itseasypop.github.io/security-research/research/REV-037472/) | Review | matched | Review of “Group tests ignore rzr on P + (-P) and never pass non-NULL rzr to p521\_gej\_add\_var” |
| [REV-037463](https://itseasypop.github.io/security-research/research/REV-037463/) | Review | matched | Review of “Rocket RV64 clang 9x58 p521\_fe\_mul\_inner early-out varies field multiply time with secret” |
| [REV-037443](https://itseasypop.github.io/security-research/research/REV-037443/) | Review | matched | Review of “ShrincsSigner::generate doc equates AlreadyRegistered with a non-fresh seed and omits recovery” |
| [REV-037393](https://itseasypop.github.io/security-research/research/REV-037393/) | Review | matched | Review of “PowerPC 603e/e300c1/750 early-exit multiply makes p521\_scalar\_inverse and p521\_mul64 time follow secrets” |
| [REV-037323](https://itseasypop.github.io/security-research/research/REV-037323/) | Review | not penalized | Review of “RV64I hardened-stream reduction branches on hi in libgcc \_\_multi3” |
| [REV-037287](https://itseasypop.github.io/security-research/research/REV-037287/) | Review | matched | Review of “SSBD section names only the prctl mechanism and never says what a caller does when the call fails” |
| [REV-037215](https://itseasypop.github.io/security-research/research/REV-037215/) | Review | matched | Review of “No-std docs omit the pointer-width atomic requirement” |
| [REV-037211](https://itseasypop.github.io/security-research/research/REV-037211/) | Review | matched | Review of “TAPSCRIPT\_C2 alone never runs a P2MR 0xc2 leaf” |
| [REV-037174](https://itseasypop.github.io/security-research/research/REV-037174/) | Review | matched | Review of “Nios II GCC without mulx: SafeGCD and scalar products call libgcc \_\_muldi3, whose bgeu carry skip leaks” |
| [REV-037162](https://itseasypop.github.io/security-research/research/REV-037162/) | Review | matched | Review of “No node test checks that P2SH-wrapped or bare scripts embedding the Tripwire program do not trip it” |
| [GRV-166701](https://itseasypop.github.io/security-research/research/GRV-166701/) | Null result | accepted | Null result: both Go halve() call sites in 000002 receive field values below p, never unreduced inputs |
| [GRV-166609](https://itseasypop.github.io/security-research/research/GRV-166609/) | Null result | rejected | Null result: C-dead-ends.md calls the co-Z ladder inferior only by multiplication count on 64-bit targets, and names the no-table case where it wins |
| [GRV-166337](https://itseasypop.github.io/security-research/research/GRV-166337/) | Null result | accepted | Answer to ASK-020606: at rust-miniscript-dev 5365f5e1, mr({A,B}) and mr({B,A}) write identical PSBT leaf-script entries but compare unequal |
| [GRV-157339](https://itseasypop.github.io/security-research/research/GRV-157339/) | Null result | accepted | Null result: Witness/Sharing.lean instantiates an abstract EUF-CMA reduction uncomposed with Appendix G; RECORD and REFERENCE share the post-Presents checkHashed/supplied collision boundary |
| [GRV-156851](https://itseasypop.github.io/security-research/research/GRV-156851/) | Null result | accepted | Null result: P-521 signing comb tables (34-101 KiB) plus stack and scratchpad exceed 32 KiB L1D by design with fixed-order scans |
| [GRV-156570](https://itseasypop.github.io/security-research/research/GRV-156570/) | Null result | accepted | Null result: proof/audit gate 4 diffs Print Assumptions against allowed.txt, which permits functional and prop extensionality |
| [GRV-156569](https://itseasypop.github.io/security-research/research/GRV-156569/) | Null result | accepted | Null result: VST proofs for base\_2b and map\_digest hold universally over all 16-byte inputs, nibble order, and digit sums |
| [GRV-156550](https://itseasypop.github.io/security-research/research/GRV-156550/) | Null result | accepted | Null result: shrincs\_correct\_and\_secure quantifies node\_index universally over all UInt64 values with no boundary omission |
| [GRV-156549](https://itseasypop.github.io/security-research/research/GRV-156549/) | Null result | accepted | Null result: C99 restrict and VST SEP agree on output/input disjointness and read-only input aliasing across all four functions |
| [GRV-156436](https://itseasypop.github.io/security-research/research/GRV-156436/) | Null result | accepted | Null result: src/wots.c casts loop offsets to size\_t and uses enum constants, excluding signed overflow in VST proofs |
| [GRV-156435](https://itseasypop.github.io/security-research/research/GRV-156435/) | Null result | accepted | Null result: proof/sha256.v proves 512-bit pad congruence and defines msg prefix; VST proves 64-byte block split |
| [GRV-156407](https://itseasypop.github.io/security-research/research/GRV-156407/) | Null result | accepted | Null result: proof/sha256.v contains zero axioms, zero Admitted lemmas, and zero Shrincs.internal imports; enforced by audit/check.sh gates 1, 2, 4, and 6 |
| [GRV-156405](https://itseasypop.github.io/security-research/research/GRV-156405/) | Null result | accepted | Null result: shrincs\_wots\_c\_pubkey\_from\_sig exits early only on non-constant-sum counters; all sum-240 inputs process all 32 chains (240 total F calls) and T\_sf once |
| [GRV-156387](https://itseasypop.github.io/security-research/research/GRV-156387/) | Null result | accepted | Null result: proof/contracts.v fixes exact constant output array extents (32, 16, 514 bytes) in SEP so shorter buffers fail PRE rather than truncating |
| [GRV-156374](https://itseasypop.github.io/security-research/research/GRV-156374/) | Null result | accepted | Null result: spec\_sha256 in proof/contracts.v enforces 0 \<= Zlength msg \< 2^61, compensating for the unbounded wrapper in proof/spec.v |
| [GRV-156354](https://itseasypop.github.io/security-research/research/GRV-156354/) | Null result | accepted | Null result: proof/sha256.v defines all 64 SHA-256 rounds, logical functions, and FIPS K constants constructively with zero axioms, proved end to end by Sha256VSU |
| [GRV-156345](https://itseasypop.github.io/security-research/research/GRV-156345/) | Null result | accepted | Null result: spec\_sha256 uses parametric readable\_share sh\_in in PRE and explicitly returns the unchanged data\_at in POST |
| [GRV-156302](https://itseasypop.github.io/security-research/research/GRV-156302/) | Null result | accepted | Null result: F in proof/spec.v hashes 102 bytes (16-byte pk\_seed + 48 zero bytes + 22-byte ADRS + 16-byte M\_1), not 86 bytes |
| [GRV-156301](https://itseasypop.github.io/security-research/research/GRV-156301/) | Null result | accepted | Null result: wots\_c\_pubkey\_from\_sig in proof/spec.v matches src/wots.c on start index, strict \< 15 stop bound, and address construction |
| [GRV-156250](https://itseasypop.github.io/security-research/research/GRV-156250/) | Null result | accepted | Null result: Sail x86-64 models AVX2 binary64 FMA/add/sub/mul constructively in X86Ext.lean via Lean Float.Model for finite inputs at MXCSR 0x1fbf, not SoftFloat axioms |
| [GRV-156248](https://itseasypop.github.io/security-research/research/GRV-156248/) | Null result | accepted | Null result: CPUID dispatch cannot route secret calls to Zen 2/3 FP verification because fastp\_run\_open384 is segregated by entry point, CHOICE byte 6, and reachability check |
| [GRV-156224](https://itseasypop.github.io/security-research/research/GRV-156224/) | Null result | accepted | Null result: wots\_c\_pubkey\_gen in proof/spec.v matches src/wots.c on 32 chains (not 67), 15 steps, and per-chain address updates |
| [GRV-156223](https://itseasypop.github.io/security-research/research/GRV-156223/) | Null result | accepted | Null result: F in proof/spec.v matches impl/shrincs.py on pk\_seed // zeros(48) // ADRS // M\_1 input order and SHA-256 output |
| [GRV-156134](https://itseasypop.github.io/security-research/research/GRV-156134/) | Null result | accepted | shrincs\_sha256 size\_t inlen and split bit-length encoding match FIPS 180-4 and VST 2^61 domain without widening drift |
| [GRV-156133](https://itseasypop.github.io/security-research/research/GRV-156133/) | Null result | accepted | src/sha256.c padding matches proof/sha256.v pad across all 64 residue classes mod 64 (including 54, 55, 56, 63) |
| [GRV-156098](https://itseasypop.github.io/security-research/research/GRV-156098/) | Null result | accepted | shrincs\_verify rejects non-48-byte keys before slicing 16-byte sl\_root; slh\_dsa\_verify rejects 15/17-byte sl\_root without padding |
| [GRV-156097](https://itseasypop.github.io/security-research/research/GRV-156097/) | Null result | rejected | slh\_dsa\_sign replaces opt\_rand=None with pk\_seed (deterministic mode), distinct from 16 zero bytes when pk\_seed != 0 |
| [GRV-156042](https://itseasypop.github.io/security-research/research/GRV-156042/) | Null result | accepted | H\_grind hashes only the first 10 ADRS bytes in BIP, shrincs.py, bitcoin-dev, and libshrincs; 22 bytes breaks parity |
| [GRV-156041](https://itseasypop.github.io/security-research/research/GRV-156041/) | Null result | accepted | wots\_c\_pubkey\_from\_sig in proof/spec.v and src/wots.c is purely stateless with zero globals or cache |
| [GRV-155984](https://itseasypop.github.io/security-research/research/GRV-155984/) | Null result | accepted | body\_shrincs\_wots\_c\_pubkey\_from\_sig VST proof binds src/wots.c exactly to spec wots\_c\_pubkey\_from\_sig |
| [GRV-155983](https://itseasypop.github.io/security-research/research/GRV-155983/) | Null result | accepted | ctgrind.c passes unchanged Valgrind-undefined sk\_seed from pubkey\_gen to sign; no branch masking |
| [GRV-155925](https://itseasypop.github.io/security-research/research/GRV-155925/) | Null result | accepted | Motivation 13.23x/6.26x minimum ratios match Overview, Performance C/B, and shrincs.py serialization; max 4619-byte ratio is 1.69x |
| [GRV-155841](https://itseasypop.github.io/security-research/research/GRV-155841/) | Null result | accepted | Null result: code/small/gen (34.4k Go) and c/modulus.c (5k C) handwrite scalar mod-n separately; only enum constants are shared |
| [GRV-155840](https://itseasypop.github.io/security-research/research/GRV-155840/) | Null result | accepted | Null result: bip-XXXX.md has no 1,080-byte proof; FND-000249 proves unique depth counts (60,76,120) without requiring a unique tree or order |
| [GRV-155776](https://itseasypop.github.io/security-research/research/GRV-155776/) | Null result | accepted | Null result: libshrincs proofs encode single-use KOTS structurally without a freshness axiom; C API leaves counter durability to callers |
| [GRV-155726](https://itseasypop.github.io/security-research/research/GRV-155726/) | Null result | accepted | Null result: all nine x86-64 shared assembly entry points converge on Lleave512\_out and restore full caller MXCSR verbatim |
| [GRV-155684](https://itseasypop.github.io/security-research/research/GRV-155684/) | Null result | accepted | Null result: sha256/correct.v proves Spec.spec\_sha256 for any non-overlapping input \< 2^61 bytes, not only wots.c's call pattern |
| [GRV-155256](https://itseasypop.github.io/security-research/research/GRV-155256/) | Null result | accepted | Null result: the no-scratch fallback also maps a zero globalz to zero silently, and no conforming point reaches it |
| [GRV-154460](https://itseasypop.github.io/security-research/research/GRV-154460/) | Null result | accepted | Null result: 000002 has no blame identification for a failed batch; fastp\_check\_claims returns only pass or fail, and its per-claim checks run only when a group is inconclusive |
| [GRV-154381](https://itseasypop.github.io/security-research/research/GRV-154381/) | Null result | accepted | Null result: called directly with balanced depth 0, fxmss\_node returns one WOTS+C leaf at height 255 as the root and asserts on anything deeper; keygen and sign reject depth 0 first, and height 255 is the stateless indicator |
| [GRV-154225](https://itseasypop.github.io/security-research/research/GRV-154225/) | Null result | accepted | Null result: stateless SHRINCS does not rely on a unique leaf index per message; repeated (tree, leaf) pairs reuse one fixed FORS key, whose few-time risk sigma counts, and every WOTS-TW key signs one fixed value |
| [GRV-154184](https://itseasypop.github.io/security-research/research/GRV-154184/) | Null result | accepted | Already known (GRV-116839): compute\_sigma's 232-digit context is ample for 10 FORS trees of height 13; the alternating sum cancels about 42 digits and sigma is about 2^-130.2 |
| [GRV-154157](https://itseasypop.github.io/security-research/research/GRV-154157/) | Null result | accepted | Null result: shrincs\_keygen accepts UXMSS depth 255, depth 256 cannot be encoded, and the depth-255 tree's node indexes stay 0 or 1, so no 64-bit index field overflows |
| [GRV-154100](https://itseasypop.github.io/security-research/research/GRV-154100/) | Null result | accepted | Null result: neither implementation enforces the keygen-equality import check; libshrincs has no keygen or secret-key API, and the Python reference has no import function |
| [GRV-153993](https://itseasypop.github.io/security-research/research/GRV-153993/) | Null result | accepted | Null result: the Rust crate fastp has no build.rs; it includes the assembly with global\_asm! and picks a backend at run time by CPUID |
| [REV-037155](https://itseasypop.github.io/security-research/research/REV-037155/) | Review | matched | Review of “fastp.h allows a peer point to alias its M2 blinding seed, making the scale predictable” |
| [REV-037129](https://itseasypop.github.io/security-research/research/REV-037129/) | Review | matched | Review of “Chapter 9's nine-saturated words need an AArch64 qualification” |
| [REV-037121](https://itseasypop.github.io/security-research/research/REV-037121/) | Review | matched | Review of “Failed refutation: the Go and C P-521 ECDSA paths both truncate the digest to 66 bytes, shift right and then reduce mod n, so e is equal at 64, 66 and 72 bytes” |
| [REV-037081](https://itseasypop.github.io/security-research/research/REV-037081/) | Review | matched | Review of “p521\_jacobi64\_maybe\_var ORs signed62 limbs without M62 bound and negates Jacobi on v\[0\] at or above 2^62” |
| [REV-037070](https://itseasypop.github.io/security-research/research/REV-037070/) | Review | pending | Review of “Portable divsteps on RV64I calls a branching compiler-rt multiply helper under the documented Clang build” |
| [REV-037065](https://itseasypop.github.io/security-research/research/REV-037065/) | Review | pending | Review of “Portable P-521 C lowers 128-bit products to branching \_\_multi3 on RV64I and HPPA64” |
| [REV-037058](https://itseasypop.github.io/security-research/research/REV-037058/) | Review | matched | Review of “Backup wallet ec\_tweak turns unliftable 66-byte EC keys into publicly spendable tweak\*G” |
| [REV-037015](https://itseasypop.github.io/security-research/research/REV-037015/) | Review | matched | Review of “mutants.toml hashes only the -O1 binary for same, so same mutants never reach the sanitizer stage” |
| [REV-036975](https://itseasypop.github.io/security-research/research/REV-036975/) | Review | matched | Review of “C.md and three other pages cite sign.c's store-bypass call as the model, but it sets SSBD on every x86-64 core” |
| [REV-036946](https://itseasypop.github.io/security-research/research/REV-036946/) | Review | matched | Review of “crt.py fixes the field at 128 bits and returns the 128-bit table for the 192-bit pair (16,12)” |
| [REV-036923](https://itseasypop.github.io/security-research/research/REV-036923/) | Review | pending | Review of “On macOS x86-64 the Go package can select IFMA from kernel 21.3.0 while the C library never reports it” |
| [REV-036882](https://itseasypop.github.io/security-research/research/REV-036882/) | Review | matched | Review of “No test checks that is\_p2mr rejects a non-minimal or wrong-length P2MR scriptPubKey” |
| [REV-036854](https://itseasypop.github.io/security-research/research/REV-036854/) | Review | pending | Review of “No direct comb bit-position coverage test in libsecp521r1 for default or override geometries” |
| [REV-036845](https://itseasypop.github.io/security-research/research/REV-036845/) | Review | matched | Review of “The generator's flag rules refuse VPTEST and KORTEST but not jumps, SETcc, KTEST or carry-reading CMOV forms” |
| [REV-036755](https://itseasypop.github.io/security-research/research/REV-036755/) | Review | pending | Review of “A caller-planned input skips the planning step, so the refusal to plan mr() outputs is not reached” |
| [REV-036749](https://itseasypop.github.io/security-research/research/REV-036749/) | Review | matched | Review of “XuanTie C906 runs 64-bit MUL in 3 or 6 cycles by operand width, so p521\_modinv64 time follows secret inputs” |
| [REV-036735](https://itseasypop.github.io/security-research/research/REV-036735/) | Review | pending | Review of “join.sh accepts a pre-existing machine\_aarch64.S without the size and sum check its comment states” |
| [REV-036723](https://itseasypop.github.io/security-research/research/REV-036723/) | Review | matched | Review of “The SHRINCS signature lookup names no permitted sighash type byte and carries an explicit 0x00 unchecked” |
| [REV-036715](https://itseasypop.github.io/security-research/research/REV-036715/) | Review | matched | Review of “fastp\_prepare\_peer uses bare memset for work and seed clearing, letting LTO drop both wipes” |
| [REV-036708](https://itseasypop.github.io/security-research/research/REV-036708/) | Review | matched | Review of “Portable C burn() wraps unsigned pointer difference on upward-growing stacks, passing ~2^64 bytes to memset” |
| [REV-036707](https://itseasypop.github.io/security-research/research/REV-036707/) | Review | matched | Review of “bounds.py labels 240 FAEST pairs as compare.py's search; compare.py searches 222” |
| [REV-036703](https://itseasypop.github.io/security-research/research/REV-036703/) | Review | matched | Review of “No pinned hex vector for the 20-field channel template or its derived E' key” |
| [REV-036641](https://itseasypop.github.io/security-research/research/REV-036641/) | Review | matched | Review of “modulus.c promises constant time, but RV64I and HPPA64 lower its 128-bit products to branching helpers” |
| [GRV-153101](https://itseasypop.github.io/security-research/research/GRV-153101/) | Null result | accepted | Null result: the catalogue's bytecode test feeds zaddu-5m2s equal and opposite points on every curve and judges them against its Z' = 0 case |
| [GRV-151853](https://itseasypop.github.io/security-research/research/GRV-151853/) | Null result | accepted | Null result: 000002's P-521 claim check already runs as bytecode with no routine; on Cascade Lake its r is 4.8 (mulx) and 7.3 (portable) |
| [GRV-151442](https://itseasypop.github.io/security-research/research/GRV-151442/) | Null result | accepted | Null result: yes, sign\_with\_limit builds Hasher::new before check\_tree\_size, unlike keygen\_with\_limit; the cost is one SHA-256 compression of the public seed, and the stateless path needs the hasher anyway |
| [GRV-150951](https://itseasypop.github.io/security-research/research/GRV-150951/) | Null result | accepted | Null result: model\_check.py evicts ECC spends after the last ECC block is mined, as the node's sweep does; the peer's outbid can occupy that block, and with no notice the announcing block plays the tripping block |
| [GRV-150674](https://itseasypop.github.io/security-research/research/GRV-150674/) | Null result | accepted | Null result: 000011's r = 7.4 is not derived from 000002 E-results.md; it is instagibbs's per-byte ratio, and 000011's own timed verifier includes the key's 519-squaring root |
| [GRV-150500](https://itseasypop.github.io/security-research/research/GRV-150500/) | Null result | accepted | Null result: lateness in rule.py needs no leaf-authorization predicate; the cover condition and Chapter 7's fail-unknown rule already exclude an anyone-can-spend PQC leaf, and such a leaf breaks safety at any notice |
| [GRV-150374](https://itseasypop.github.io/security-research/research/GRV-150374/) | Null result | accepted | Null result: note 000011 never says what disabling does to a bare P-521 check in a mixed PQC leaf; under its restriction model the check can stay or fail, never pass, so the leaf keeps its EC dependency or freezes |
| [GRV-150133](https://itseasypop.github.io/security-research/research/GRV-150133/) | Null result | accepted | Null result: the BIP reference signer and spec re-check tree shape on sign; only the note's shrincs.py skips it, and a bad shape there gives an unverifiable signature, not key reuse |
| [GRV-149451](https://itseasypop.github.io/security-research/research/GRV-149451/) | Null result | accepted | Null result: Unhooked.lean proves only pin/unpin across 11 native GoSmall backends; standard.go and FIPS/BoringCrypto fallback paths are completely outside formal proof |
| [GRV-149267](https://itseasypop.github.io/security-research/research/GRV-149267/) | Null result | accepted | Null result: A7 governs FAEST/NAEST (AES), not SHRINCS PRF signing; Appendix I covers stateless host-forging and explicitly discloses stateless/FAEST device-channel limits |
| [GRV-149140](https://itseasypop.github.io/security-research/research/GRV-149140/) | Null result | accepted | Null result: Appendix G's s counts distinct signer calls; whole-hypertree vs touched-trees caps for s \< 2^82.36 at 2^27 keys are 2^36.65 and 2^36.82 sigs/key |
| [GRV-149099](https://itseasypop.github.io/security-research/research/GRV-149099/) | Null result | accepted | tests.c covers 2^528-1 -\> r-1 (distinguishing n from p), omits 128\*n-1 and 128\*n; p521\_scalar\_set\_b66\_wide is exact on all three |
| [GRV-148905](https://itseasypop.github.io/security-research/research/GRV-148905/) | Null result | accepted | Granite Rapids P-521 Schnorr batch-64 costs 62,935 cycles (16.58 us) on IFMA; no batched secp256k1 baseline is pinned |
| [GRV-147766](https://itseasypop.github.io/security-research/research/GRV-147766/) | Null result | accepted | Null result: 000002 non-IFMA Cascade Lake stays below r=7.4 (4.83 asm, 7.30 portable C); p521.cpp runs at r~30 (103-132 fallback, FND-001608) |
| [GRV-147472](https://itseasypop.github.io/security-research/research/GRV-147472/) | Null result | accepted | Null result: P2MR sighash caching leaves 4 compressions (\<0.05% of 1.53 ms 0x07 crypto); FND-000408 and 06-validation.md cover it |
| [GRV-147464](https://itseasypop.github.io/security-research/research/GRV-147464/) | Null result | accepted | Null result: verify\_time.c benchmarks plain C 9x58-bit u128 P-521, not OpenSSL EC; Ch 6 uses r=7.4 from instagibbs |
| [GRV-142573](https://itseasypop.github.io/security-research/research/GRV-142573/) | Null result | accepted | Null result: idle lanes never accumulate across tree levels in 000002-fast-p521-p384; IFMA/AVX2 carry sums, mask tail stores, and enforce 52/64-bit bounds |
| [GRV-140373](https://itseasypop.github.io/security-research/research/GRV-140373/) | Null result | accepted | Null result: wots\_c.kat tests non-zero grind counters and endpoint digits 0 and 15; all-zero and all-15 digit vectors violate constant sum 240 |
| [GRV-140372](https://itseasypop.github.io/security-research/research/GRV-140372/) | Null result | accepted | Null result: proof/audit/check.sh gates 0-4 scan every modified hgrind proof module for Admitted, declared axioms, and Print Assumptions |
| [GRV-140370](https://itseasypop.github.io/security-research/research/GRV-140370/) | Null result | accepted | Null result: proof/theorem.v reduces KOTS to six tweakable-hash games over truncated fixed-length Th without a length-extension assumption |
| [GRV-140170](https://itseasypop.github.io/security-research/research/GRV-140170/) | Null result | accepted | Null result: proof/spec.v for\_first and VST lemma wots\_c\_grind\_some formally prove smallest-counter tie-breaking |
| [GRV-140166](https://itseasypop.github.io/security-research/research/GRV-140166/) | Null result | accepted | Null result: H\_grind in proof/spec.v concatenates zeros 8 into a 116-byte SHA-256 input, matching src/wots.c and the VST/SSProve proofs |
| [GRV-140163](https://itseasypop.github.io/security-research/research/GRV-140163/) | Null result | accepted | Null result: proof/games.v KOTS\_vc\_game is a single-commit one-time game and proof/schemes.v wots\_c\_scheme.sign is purely deterministic |
| [GRV-140161](https://itseasypop.github.io/security-research/research/GRV-140161/) | Null result | accepted | Null result: all three WOTS+C VST contracts and proof/spec.v fix pk\_seed and sk\_seed at 16 bytes (Bytes 16), not 32 bytes |
| [GRV-140105](https://itseasypop.github.io/security-research/research/GRV-140105/) | Null result | accepted | Null result: libshrincs-hgrind WOTS+C uses bool tree\_balanced across C and Rocq, not a uint8 tree\_shape byte |
| [GRV-140096](https://itseasypop.github.io/security-research/research/GRV-140096/) | Null result | accepted | Null result: shrincs\_wots\_c\_chain\_iter returns void; VST models fault-free execution and leaves exhaustion sig unspecified |
| [GRV-140079](https://itseasypop.github.io/security-research/research/GRV-140079/) | Null result | accepted | Null result: spec.v wots\_c\_pubkey\_from\_sig recovers from any sum-240 counter with no verify-before-return |
| [GRV-140046](https://itseasypop.github.io/security-research/research/GRV-140046/) | Null result | accepted | Null result: test/spec/gen\_vectors.py enforces clean shrincs-bip commit 86cfca6 and refuses any other revision |
| [GRV-140031](https://itseasypop.github.io/security-research/research/GRV-140031/) | Null result | accepted | Null result: shipped SHA-256 CAVS .rsp files contain zero non-multiple-of-8 Len rows; Len 1..7 is unexercised |
| [GRV-140014](https://itseasypop.github.io/security-research/research/GRV-140014/) | Null result | accepted | Null result: proof/dune generates Clight via clightgen from C source; no binary translation-validation exists |
| [GRV-139992](https://itseasypop.github.io/security-research/research/GRV-139992/) | Null result | accepted | Null result: wots\_c.kat includes 4 rejected-counter output=none cases and zero s.Err or malformed-input rows |
| [GRV-139966](https://itseasypop.github.io/security-research/research/GRV-139966/) | Null result | accepted | Null result: test/wots/wots.c includes no NULL-pointer, short-buffer, or counter-exhaustion negative tests |
| [GRV-139950](https://itseasypop.github.io/security-research/research/GRV-139950/) | Null result | accepted | Null result: VST shrincs\_thash\_spec quantifies over all variable msglen \<= 512, not fixed wrapper lengths |
| [GRV-139936](https://itseasypop.github.io/security-research/research/GRV-139936/) | Null result | accepted | Null result: every error return branch in src/wots.c is separately verified in VST for its None path condition |
| [GRV-139903](https://itseasypop.github.io/security-research/research/GRV-139903/) | Null result | accepted | Null result: VST body\_shrincs\_adrs\_pack mechanically proves all 22 address byte offsets match proof/spec.v |
| [GRV-139870](https://itseasypop.github.io/security-research/research/GRV-139870/) | Null result | accepted | Null result: full-SHRINCS router splits post-PRF by forgery indicator; no pre-exhaustion trace equivalence assumed |
| [GRV-139848](https://itseasypop.github.io/security-research/research/GRV-139848/) | Null result | accepted | Null result: DsprClassical.classical holds for all q without min-1 cap; (q+1) \<= 0.3\*N gates only R \<= W |
| [GRV-139800](https://itseasypop.github.io/security-research/research/GRV-139800/) | Null result | accepted | Null result: all 14 libshrincs-full theorems end in Qed with zero Admitted or Axiom declarations across 672 files |
| [GRV-139773](https://itseasypop.github.io/security-research/research/GRV-139773/) | Null result | accepted | Null result: VST link.v exports the exact three WOTS+C funspecs by identity; spec\_sha256 is exported separately |
| [GRV-139745](https://itseasypop.github.io/security-research/research/GRV-139745/) | Null result | accepted | Already known: kat\_to\_v.awk splices grind counter text unvalidated; Rocq checks types only after emission |
| [GRV-139719](https://itseasypop.github.io/security-research/research/GRV-139719/) | Null result | accepted | Null result: libshrincs proof/theorem.v states no constant-time property; only ctgrind.c tests sk\_seed taint |
| [GRV-139717](https://itseasypop.github.io/security-research/research/GRV-139717/) | Null result | accepted | Null result: VST thash-to-sha256 link keeps the 48 zero domain-separation bytes separate from SHA-256 padding |
| [GRV-139643](https://itseasypop.github.io/security-research/research/GRV-139643/) | Null result | accepted | Null result: SLH SM-UD multi-hop reduction proves telescoping transitivity and sums all per-hop bounds |
| [GRV-139596](https://itseasypop.github.io/security-research/research/GRV-139596/) | Null result | accepted | Null result: FXMSS EU-CMA proof assumes monotonic single-use leaves; node shrincs::Verify is stateless |
| [GRV-139561](https://itseasypop.github.io/security-research/research/GRV-139561/) | Null result | accepted | Null result: FXMSS headline bound retains the loose +q\_s reprogramming term from repro\_query\_budget |
| [GRV-139533](https://itseasypop.github.io/security-research/research/GRV-139533/) | Null result | accepted | Null result: libshrincs-full proof/spec.v WOTS+TW checksum width and digit extraction match BIP reference |
| [GRV-139498](https://itseasypop.github.io/security-research/research/GRV-139498/) | Null result | accepted | Null result: gate 4 (not gate 6) checks Print Assumptions over compiled proof terms; Rocq forbids Require inside sections |
| [GRV-139476](https://itseasypop.github.io/security-research/research/GRV-139476/) | Null result | accepted | Null result: proof/spec.v and proof/schemes.v model partial option signing, neither assuming existence nor bounding grinding |
| [GRV-139441](https://itseasypop.github.io/security-research/research/GRV-139441/) | Null result | accepted | Null result: libshrincs has zero epilogue shrincs\_memset wipes; all 3 calls are live preimage pads |
| [GRV-139407](https://itseasypop.github.io/security-research/research/GRV-139407/) | Null result | accepted | Null result: VST contracts and theorem.v prove shrincs\_wots\_c\_pubkey\_from\_sig recovers pubkey\_gen |
| [GRV-139406](https://itseasypop.github.io/security-research/research/GRV-139406/) | Null result | accepted | Null result: shrincs\_sha256 pads empty input as one 64-byte block (0x80, 55 zeros, 8-byte zero length) |
| [GRV-139368](https://itseasypop.github.io/security-research/research/GRV-139368/) | Null result | accepted | Null result: src/thash.c uses only per-call stack buffers with no shared state across calls |
| [GRV-139366](https://itseasypop.github.io/security-research/research/GRV-139366/) | Null result | accepted | Null result: proof/sha256.v schedule uses exact FIPS 180-4 offsets and small sigmas at t=16 and t=63 |
| [GRV-139285](https://itseasypop.github.io/security-research/research/GRV-139285/) | Null result | accepted | Null result: proof/spec.v to\_bytes encodes 32-bit address words 0 and 2^32-1 big-endian |
| [GRV-139284](https://itseasypop.github.io/security-research/research/GRV-139284/) | Null result | accepted | Null result: wots\_c\_sign and wots\_c\_pubkey\_from\_sig match byte-for-byte on fixed 514-byte layout |
| [GRV-138990](https://itseasypop.github.io/security-research/research/GRV-138990/) | Null result | accepted | Null result: hardware-wallet Rationale makes no stateful-budget fit claim and states no per-signature counter-storage width |
| [GRV-138073](https://itseasypop.github.io/security-research/research/GRV-138073/) | Null result | accepted | Null result: WOTS+C grinders scan upward and return the lowest valid counter; no cache or parallel path |
| [REV-036461](https://itseasypop.github.io/security-research/research/REV-036461/) | Review | matched | Review of “hashsig.cpp signs a counter its verifier does not read when sum is 0 and the digit width does not divide 128” |
| [REV-036444](https://itseasypop.github.io/security-research/research/REV-036444/) | Review | matched | Review of “AppliedPQC/shrincs-rs stateless XMSS and FORS wrap u32 in release, corrupting ADRS and aliasing trees” |
| [REV-036436](https://itseasypop.github.io/security-research/research/REV-036436/) | Review | matched | Review of “tweak d plus t valid for Q, no tacc or negation” |
| [REV-036174](https://itseasypop.github.io/security-research/research/REV-036174/) | Review | matched | Review of “Stateless SHRINCS tests omit WOTS-TW checksum extremes and checksum-chain-34 corruption” |
| [REV-036166](https://itseasypop.github.io/security-research/research/REV-036166/) | Review | pending | Review of “mr() sanity\_check returns Ok(()) for every descriptor, so a multi\_mr leaf can exceed MAX\_STANDARD\_TX\_WEIGHT” |
| [REV-036144](https://itseasypop.github.io/security-research/research/REV-036144/) | Review | matched | Review of “On ARC GCC builds without a multiplier, secret-key products run libgcc loops whose length follows the key” |
| [REV-035483](https://itseasypop.github.io/security-research/research/REV-035483/) | Review | pending | Review of “P2MR test vectors never pair a shared TapLeaf hash with a BIP 341 Taproot output” |
| [REV-035438](https://itseasypop.github.io/security-research/research/REV-035438/) | Review | matched | Review of “SHRINCS tests flip every pubkey byte incl both roots” |
| [REV-035400](https://itseasypop.github.io/security-research/research/REV-035400/) | Review | matched | Review of “No library test aliases the tweak into the public key to pin tweak\_add ordering” |
| [REV-035359](https://itseasypop.github.io/security-research/research/REV-035359/) | Review | pending | Review of “Standard mempool calls IsWitnessStandard before admission” |
| [REV-035243](https://itseasypop.github.io/security-research/research/REV-035243/) | Review | pending | Review of “Policy-flag asset entries break the consumer's deployment superset assumption” |
| [REV-035155](https://itseasypop.github.io/security-research/research/REV-035155/) | Review | matched | Review of “Bech32 Encode lacks the decoder's explicit character-limit contract” |
| [REV-035124](https://itseasypop.github.io/security-research/research/REV-035124/) | Review | pending | Review of “P-521 undefined hash-type tests use only valid 132-byte signature prefixes” |
| [REV-035077](https://itseasypop.github.io/security-research/research/REV-035077/) | Review | matched | Review of “bip-p521-schnorr L115 leaves batch weight sampling map and rejection probability open” |
| [REV-035046](https://itseasypop.github.io/security-research/research/REV-035046/) | Review | matched | Review of “State counter never writes or derives nSequence” |
| [REV-035038](https://itseasypop.github.io/security-research/research/REV-035038/) | Review | matched | Review of “Verify matches libp521 v4 framed SHAKE256 for 32-byte msg” |
| [REV-034988](https://itseasypop.github.io/security-research/research/REV-034988/) | Review | pending | Review of “No field test compares aliased mul and sqr across the three builds” |
| [REV-034951](https://itseasypop.github.io/security-research/research/REV-034951/) | Review | pending | Review of “No deterministic OP\_RETURN test in an unexecuted OP\_IF branch for SharedStackItem” |
| [REV-034907](https://itseasypop.github.io/security-research/research/REV-034907/) | Review | pending | Review of “No test asserts an invalid 0xc2 P2MR leaf succeeds unexecuted with P2MR set and TAPSCRIPT\_C2 clear” |
| [REV-034877](https://itseasypop.github.io/security-research/research/REV-034877/) | Review | pending | Review of “WOTS TW checksum sum is bounded by 480 for every message” |
| [REV-034838](https://itseasypop.github.io/security-research/research/REV-034838/) | Review | matched | Review of “No build or test compiles the P-521 library with ECMULT\_WINDOW\_SIZE above 13” |
| [REV-034776](https://itseasypop.github.io/security-research/research/REV-034776/) | Review | matched | Review of “p521\_scalar\_mul on ARM7TDMI: 9-bit top word in UMULL Rs ties cycles to bit 520 of k^-1 and d per signature” |
| [REV-034625](https://itseasypop.github.io/security-research/research/REV-034625/) | Review | matched | Review of “sighash guard returns HandleMissingData before hashing” |
| [REV-034586](https://itseasypop.github.io/security-research/research/REV-034586/) | Review | matched | Review of “v2 decodes WitnessUnknown, format checks only” |
| [REV-034546](https://itseasypop.github.io/security-research/research/REV-034546/) | Review | not penalized | Review of “minimal stateless witness 5867 bytes, 8th debit fails” |
| [REV-034438](https://itseasypop.github.io/security-research/research/REV-034438/) | Review | matched | Review of “No pinned P2MR test asserts WITNESS\_MALLEATED for non-empty scriptSig” |
| [REV-034409](https://itseasypop.github.io/security-research/research/REV-034409/) | Review | pending | Review of “mempool strips P2MR flags until hashstone active after tip” |
| [REV-034345](https://itseasypop.github.io/security-research/research/REV-034345/) | Review | pending | Review of “compute\_control\_block omits branch depth when hashing siblings, accepting trees over depth 128” |
| [REV-034247](https://itseasypop.github.io/security-research/research/REV-034247/) | Review | matched | Review of “old and upgraded nodes agree on 0xc2 tapleaf commitment check” |
| [REV-034229](https://itseasypop.github.io/security-research/research/REV-034229/) | Review | matched | Review of “libbitcoinkernel omits P2MR and TAPSCRIPT\_C2 flags, accepting unvalidated P2MR and 0xc2 spends” |
| [REV-033446](https://itseasypop.github.io/security-research/research/REV-033446/) | Review | pending | Review of “ctx mutation appends below 255, no tapscript ctx test” |
| [REV-033363](https://itseasypop.github.io/security-research/research/REV-033363/) | Review | not scored | Review of “Null result: P-521 9x58 multiplication and squaring preserve bounded output limbs” |
| [REV-033308](https://itseasypop.github.io/security-research/research/REV-033308/) | Review | matched | Review of “Leaf 0xc2 vectors and functional tests never combine a 0x50 annex with OP\_SUCCESSx” |
| [REV-033071](https://itseasypop.github.io/security-research/research/REV-033071/) | Review | pending | Review of “Even-y negation mixing breaks pk r challenge and verify equation” |
| [REV-033061](https://itseasypop.github.io/security-research/research/REV-033061/) | Review | matched | Review of “No valid test vector sets nine of the 22 packed hash-address bytes” |
| [REV-033044](https://itseasypop.github.io/security-research/research/REV-033044/) | Review | pending | Review of “x=0 forged via P521Verify, no valid x=0 signature row” |
| [REV-033028](https://itseasypop.github.io/security-research/research/REV-033028/) | Review | matched | Review of “OP\_RIPEMD160 memo above 520 matches direct digest, output unmemoized” |
| [REV-033018](https://itseasypop.github.io/security-research/research/REV-033018/) | Review | matched | Review of “SignatureSize(255) equals 5777, 1 plus 16 plus 2240 plus 3520” |
| [REV-032988](https://itseasypop.github.io/security-research/research/REV-032988/) | Review | pending | Review of “P2MR sighash hardcodes codeseparator, separator untested” |
| [REV-032940](https://itseasypop.github.io/security-research/research/REV-032940/) | Review | pending | Review of “PolicyScriptChecks drops P2MR and leaf 0xc2 rules before activation even when require\_standard is false” |
| [REV-032851](https://itseasypop.github.io/security-research/research/REV-032851/) | Review | pending | Review of “recoverable\_signature\_serialize\_compact overwrites an overlapping recid and returns 1” |
| [REV-032818](https://itseasypop.github.io/security-research/research/REV-032818/) | Review | matched | Review of “Peer commitment numbers cannot rewind U or K indices” |
| [GRV-135785](https://itseasypop.github.io/security-research/research/GRV-135785/) | Null result | accepted | Null result: link.v links sha256, thash, and wots against one \_shrincs\_sha256 funspec, bridged by sync.v to Shrincs.sha256 |
| [GRV-135760](https://itseasypop.github.io/security-research/research/GRV-135760/) | Null result | accepted | Null result: body\_shrincs\_wots\_c\_pubkey\_from\_sig loop invariant tracks exact blocks tip i prefix and discharges proof/spec.v equality |
| [GRV-135717](https://itseasypop.github.io/security-research/research/GRV-135717/) | Null result | accepted | Null result: WOTS+C grind counter is 2 bytes (0..65535) in grind\_to\_constant\_sum, proved total with no wrap; sign writes 2 BE bytes once |
| [GRV-135684](https://itseasypop.github.io/security-research/research/GRV-135684/) | Null result | accepted | Null result: src/wots.c and proof/spec.v H\_grind both append eight zero bytes on the hgrind-padding branch |
| [GRV-135638](https://itseasypop.github.io/security-research/research/GRV-135638/) | Null result | accepted | Null result: VST body\_shrincs\_wots\_c\_h\_grind mirrors C 116-byte layout (8 zero bytes at \[106,114) after digest) and 16-byte truncation |
| [GRV-135508](https://itseasypop.github.io/security-research/research/GRV-135508/) | Null result | accepted | Null result: VST body\_shrincs\_wots\_c\_h\_grind accounts for 8 zero bytes in 116-byte stack v\_buf, not past digest |
| [GRV-135474](https://itseasypop.github.io/security-research/research/GRV-135474/) | Null result | accepted | Null result: proof/internal/ssprove/hash.v and VST body\_shrincs\_wots\_c\_h\_grind.v agree on 8 zero bytes at \[106, 114) |
| [GRV-135296](https://itseasypop.github.io/security-research/research/GRV-135296/) | Null result | accepted | Null result: p521.cpp is verifier-only with no secrets, and 07-rules.md makes no constant-time P-521 signing assumption |
| [GRV-135285](https://itseasypop.github.io/security-research/research/GRV-135285/) | Null result | accepted | Null result: proof/internal/ssprove/wots/instance.v has no padding parameter; it binds hardcoded grinding\_message per branch |
| [GRV-135272](https://itseasypop.github.io/security-research/research/GRV-135272/) | Null result | accepted | Null result: shrincs\_wots\_c\_sign and shrincs\_wots\_c\_pubkey\_gen share identical PRF and tree context packing |
| [GRV-135194](https://itseasypop.github.io/security-research/research/GRV-135194/) | Null result | accepted | Null result: 14 of 37 4-byte KAT rows mismatch 8-byte src/wots.c (suite stops at #9); 19 agree and 4 are absent |
| [GRV-135181](https://itseasypop.github.io/security-research/research/GRV-135181/) | Null result | accepted | Null result: harness.v and kat\_to\_v.awk impose no size or count caps; only test/dune + generate.sh fix the count at 37 |
| [GRV-135094](https://itseasypop.github.io/security-research/research/GRV-135094/) | Null result | accepted | Null result: test/spec/harness.v evaluates all 37 KAT rows against 8-byte-padded proof/spec.v |
| [GRV-135018](https://itseasypop.github.io/security-research/research/GRV-135018/) | Null result | accepted | Null result: public FXMSS state uses option UInt64; internal nat stays \< 2^64 |
| [GRV-134974](https://itseasypop.github.io/security-research/research/GRV-134974/) | Null result | accepted | Null result: aliasing pk and pk\_seed violates restrict despite deferred write |
| [GRV-134910](https://itseasypop.github.io/security-research/research/GRV-134910/) | Null result | accepted | Null result: wots\_c\_sign advances the grind counter 0..65535 without reuse |
| [GRV-134845](https://itseasypop.github.io/security-research/research/GRV-134845/) | Null result | accepted | Null result: tree reprogramming writes at most one ROM entry per query |
| [GRV-132479](https://itseasypop.github.io/security-research/research/GRV-132479/) | Null result | accepted | Null result: no, test/spec/harness.v keeps no evaluation state between KAT rows; each row is its own Rocq file and Example, checked by the kernel at Qed |
| [GRV-125533](https://itseasypop.github.io/security-research/research/GRV-125533/) | Null result | accepted | No SHRINCS signer here emits a stateful signature with leaf index above 2^32-1; libshrincs leaves the index to its caller |
| [REV-031963](https://itseasypop.github.io/security-research/research/REV-031963/) | Review | pending | Review of “Stateful signers release short-walked WOTS+C chain as Ok” |
| [REV-031952](https://itseasypop.github.io/security-research/research/REV-031952/) | Review | pending | Review of “The only balanced stateful vector signs at counter 22, not the first or last leaf” |
| [REV-031889](https://itseasypop.github.io/security-research/research/REV-031889/) | Review | matched | Review of “C++ CI job compiles only the native 9x58 backend and skips the archive symbol allowlist” |
| [REV-031864](https://itseasypop.github.io/security-research/research/REV-031864/) | Review | matched | Review of “P-521 tests accept a reference signer with a 512-bit nonce” |
| [REV-031844](https://itseasypop.github.io/security-research/research/REV-031844/) | Review | matched | Review of “Sigcache P-521 entry hashes full key and signature” |
| [REV-031807](https://itseasypop.github.io/security-research/research/REV-031807/) | Review | matched | Review of “Python lift\_x None returns False before point\_mul” |
| [REV-031678](https://itseasypop.github.io/security-research/research/REV-031678/) | Review | matched | Review of “2^64 is collision bound, leaf substitution is 2^128” |
| [REV-031657](https://itseasypop.github.io/security-research/research/REV-031657/) | Review | pending | Review of “ConnectTip updates tip only after Tripwire cleanup” |
| [REV-031647](https://itseasypop.github.io/security-research/research/REV-031647/) | Review | pending | Review of “musig\_partial\_sig\_agg with sig132 at session offset 268 returns 1 with a wrong s” |
| [REV-031604](https://itseasypop.github.io/security-research/research/REV-031604/) | Review | matched | Review of “No pinned vector or functional test verifies a stateless signature under sf\_root = 0” |
| [REV-031574](https://itseasypop.github.io/security-research/research/REV-031574/) | Review | matched | Review of “MulPow2 at or above 521 returns rotated residue, defined” |
| [REV-031474](https://itseasypop.github.io/security-research/research/REV-031474/) | Review | pending | Review of “demo.py P-521 encoding matches node even-y LiftX” |
| [REV-030753](https://itseasypop.github.io/security-research/research/REV-030753/) | Review | matched | Review of “Same little endian size order in both entry layouts” |
| [REV-030720](https://itseasypop.github.io/security-research/research/REV-030720/) | Review | pending | Review of “SHRINCS cache slot is fixed 32 bytes like ECDSA” |
| [REV-030702](https://itseasypop.github.io/security-research/research/REV-030702/) | Review | pending | Review of “Wycheproof test rejects high s before normalized verify” |
| [REV-030693](https://itseasypop.github.io/security-research/research/REV-030693/) | Review | pending | Review of “Stripped key prefix separated by key\_version in sighash” |
| [REV-030677](https://itseasypop.github.io/security-research/research/REV-030677/) | Review | not penalized | Review of “Different activation heights cannot safely share genesis” |
| [REV-030653](https://itseasypop.github.io/security-research/research/REV-030653/) | Review | pending | Review of “Valid ECC parts cache before invalid SHRINCS rejects” |
| [REV-030649](https://itseasypop.github.io/security-research/research/REV-030649/) | Review | pending | Review of “Nonce zero rejected, challenge zero mirrored” |
| [REV-030602](https://itseasypop.github.io/security-research/research/REV-030602/) | Review | pending | Review of “0xc2 control byte parity is low bit, mismatch rejected” |
| [REV-030595](https://itseasypop.github.io/security-research/research/REV-030595/) | Review | matched | Review of “No pinned miniscript test sets sighash\_default false, leaving the 65-byte weight path unexercised” |
| [REV-030575](https://itseasypop.github.io/security-research/research/REV-030575/) | Review | matched | Review of “Anchored entry plus 2G recurrence fixes odd table” |
| [REV-030561](https://itseasypop.github.io/security-research/research/REV-030561/) | Review | pending | Review of “Every pubkey\_save caller rules out infinity” |
| [REV-030556](https://itseasypop.github.io/security-research/research/REV-030556/) | Review | pending | Review of “P-521 tests never require IsValidPubKey to reject the non-curve keys x = 3, 5, 7” |
| [REV-030524](https://itseasypop.github.io/security-research/research/REV-030524/) | Review | matched | Review of “Message hash and PRF functions keep no shared state” |
| [REV-030509](https://itseasypop.github.io/security-research/research/REV-030509/) | Review | matched | Review of “secp521r1 OID binds standard base point too” |
| [REV-030507](https://itseasypop.github.io/security-research/research/REV-030507/) | Review | pending | Review of “Mr derivation is a no-op then plan refuses” |
| [REV-030485](https://itseasypop.github.io/security-research/research/REV-030485/) | Review | pending | Review of “Key aware Mr weight uses per key maxima” |
| [REV-030378](https://itseasypop.github.io/security-research/research/REV-030378/) | Review | pending | Review of “Mr Display round-trips with and without checksum” |
| [REV-030375](https://itseasypop.github.io/security-research/research/REV-030375/) | Review | matched | Review of “TranslatePk cannot alter Mr leaf keys” |
| [REV-029963](https://itseasypop.github.io/security-research/research/REV-029963/) | Review | matched | Review of “Hypertree index is 36 plus 9 bits in five 9-bit fields, not 40” |
| [REV-029671](https://itseasypop.github.io/security-research/research/REV-029671/) | Review | matched | Review of “MPC verify entry points agree on sig mutations” |
| [REV-029539](https://itseasypop.github.io/security-research/research/REV-029539/) | Review | pending | Review of “Fruitless 2-cycles cost O(1), rho count stays 2^260.33” |
| [REV-029518](https://itseasypop.github.io/security-research/research/REV-029518/) | Review | matched | Review of “Decaf 4-to-1 quotient constant factor, exponent same” |
| [REV-029504](https://itseasypop.github.io/security-research/research/REV-029504/) | Review | matched | Review of “Renesas H8/300 h8300-hms-gcc lowers 64-bit carries in p521\_scalar\_add and half to secret blo branches” |
| [REV-029487](https://itseasypop.github.io/security-research/research/REV-029487/) | Review | pending | Review of “GSR optx\_message serializes all fields, no truncation” |
| [REV-029463](https://itseasypop.github.io/security-research/research/REV-029463/) | Review | pending | Review of “MPC base\_2b exact 1 to 16, b 0 zeros, b 17 exact” |
| [REV-029449](https://itseasypop.github.io/security-research/research/REV-029449/) | Review | pending | Review of “RedeemScript and witness script are distinct” |
| [REV-029441](https://itseasypop.github.io/security-research/research/REV-029441/) | Review | pending | Review of “Mean below 1/K forces zero, rounding split” |
| [REV-029432](https://itseasypop.github.io/security-research/research/REV-029432/) | Review | matched | Review of “Smallest passing seed absent in packet” |
| [REV-029412](https://itseasypop.github.io/security-research/research/REV-029412/) | Review | pending | Review of “Zero pad shifts every Xi by 13070, rate not in packet” |
| [REV-029355](https://itseasypop.github.io/security-research/research/REV-029355/) | Review | matched | Review of “Singular hit bound B times 2^-488, no exhibit” |
| [REV-029311](https://itseasypop.github.io/security-research/research/REV-029311/) | Review | matched | Review of “Twist cofactor c516 smallest factor 69697531” |
| [REV-029225](https://itseasypop.github.io/security-research/research/REV-029225/) | Review | matched | Review of “j1728 order exactly 2^521 trace 0, not prime order” |
| [REV-029183](https://itseasypop.github.io/security-research/research/REV-029183/) | Review | mismatched | Review of “Plus 128 shift preserves parity, is nonzero mod p” |
| [REV-029147](https://itseasypop.github.io/security-research/research/REV-029147/) | Review | matched | Review of “Four boundaries, P and ORDER are first past range” |
| [REV-029098](https://itseasypop.github.io/security-research/research/REV-029098/) | Review | matched | Review of “First difference fold associative, empty identity” |
| [REV-029081](https://itseasypop.github.io/security-research/research/REV-029081/) | Review | matched | Review of “Witness v2 P2MR recognition needs 32 bytes, other sizes unknown” |
| [REV-029069](https://itseasypop.github.io/security-research/research/REV-029069/) | Review | pending | Review of “TaggedChallenge hashes all 66 r bytes, leading zeros preserved” |
| [REV-029054](https://itseasypop.github.io/security-research/research/REV-029054/) | Review | pending | Review of “Shortest UXMSS sig costs most uncached, sibling is rest of tree” |
| [REV-029015](https://itseasypop.github.io/security-research/research/REV-029015/) | Review | matched | Review of “Twist orders even, Hasse bounds bit length 521 or 522” |
| [REV-028955](https://itseasypop.github.io/security-research/research/REV-028955/) | Review | matched | Review of “0 of 60 both cofactor at most 16, Curve448 h 4” |
| [REV-028941](https://itseasypop.github.io/security-research/research/REV-028941/) | Review | matched | Review of “Skipping zero batch inversion keeps 39 inverses exact” |
| [REV-028014](https://itseasypop.github.io/security-research/research/REV-028014/) | Review | not scored | Review of “libsecp521r1 9x58/21x25 field arithmetic, normalization, and SafeGCD invariants at R4” |
| [REV-028001](https://itseasypop.github.io/security-research/research/REV-028001/) | Review | pending | Review of “p521\_ge\_impl\_set\_gej\_zinv leaves secret zi2 and zi3 unscrubbed on silentpayments scan stack” |
| [REV-027990](https://itseasypop.github.io/security-research/research/REV-027990/) | Review | matched | Review of “Renesas H8/300 h8300-hms-gcc lowers 64-bit additions in p521\_sha512\_transform to secret blo branches” |
| [REV-027947](https://itseasypop.github.io/security-research/research/REV-027947/) | Review | matched | Review of “Answer: Yes — p521\_eckey\_pubkey\_parse\_packed rejects all 252 nonzero 0x7eU byte-0 patterns and x = p across both 9x58 and 21x25 backends” |
| [REV-027942](https://itseasypop.github.io/security-research/research/REV-027942/) | Review | not scored | Review of “P-521 32-bit decoder, serializer, and inline hint invariants at R4” |
| [REV-027929](https://itseasypop.github.io/security-research/research/REV-027929/) | Review | matched | Review of “OpenRISC or1k-elf-gcc lowers 64-bit additions in p521\_sha512\_transform to secret l.sfltu l.bf carry branches” |
| [REV-027920](https://itseasypop.github.io/security-research/research/REV-027920/) | Review | not scored | Review of “libsecp521r1 Field Wrapper Contracts, Branchless Predicates, and Test Coverage (Shard 0147)” |
| [REV-027865](https://itseasypop.github.io/security-research/research/REV-027865/) | Review | not scored | Review of “Answer: No — changing -testp2mrtripwirekey across restarts is not detected and does not invalidate previously built chainstate” |
| [REV-027856](https://itseasypop.github.io/security-research/research/REV-027856/) | Review | matched | Review of “Failed refutation: src/crypto/shrincs.cpp leaves public-only stack buffers uncleared on rejection, with no secret material present” |
| [REV-027847](https://itseasypop.github.io/security-research/research/REV-027847/) | Review | not scored | Review of “Answer: Yes — P2MRTest.make\_cases wraps all signers in deferred lambdas so ShrincsKey counters advance only when spend() runs” |
| [REV-027835](https://itseasypop.github.io/security-research/research/REV-027835/) | Review | not scored | Review of “Answer: No — contrib/p2mr/demo.py has no retry or duplicate-submission logic; any bitcoin-cli error immediately aborts the script” |
| [REV-027829](https://itseasypop.github.io/security-research/research/REV-027829/) | Review | matched | Review of “Xtensa LX106 GCC lowers 64-bit carries in libsecp521r1 p521\_sha512\_transform to secret bltu branches” |
| [REV-027825](https://itseasypop.github.io/security-research/research/REV-027825/) | Review | not scored | Review of “Answer: Yes — Python p2mr\_sighash passes a single codeseparator\_pos uint32 (default 0xffffffff), matching EvalScript's last-executed m\_codeseparator\_pos” |
| [REV-027804](https://itseasypop.github.io/security-research/research/REV-027804/) | Review | not scored | Review of “Answer: Yes — wots\_tw\_pubkey\_from\_sig encodes the 3 base-16 checksum digits in big-endian nibble order, matching SLH-DSA / impl/shrincs.py for 0x0F digests” |
| [REV-027796](https://itseasypop.github.io/security-research/research/REV-027796/) | Review | not scored | Review of “Answer: Yes — VerifyWitnessProgram reads P2MR leaf version strictly from control\[0\] & 0xfe, never from the script's own first byte” |
| [REV-027767](https://itseasypop.github.io/security-research/research/REV-027767/) | Review | matched | Review of “libsecp521r1 SafeGCD/Field Bounds, SHRINCS WOTS+C Recovery, and Goldilocks Aliasing (Shard 0137)” |
| [REV-027741](https://itseasypop.github.io/security-research/research/REV-027741/) | Review | mismatched | Review of “p521\_scalar\_cond\_negate leaves two 64-bit words of neg unzeroed on the stack in Clang -O3 builds” |
| [REV-027721](https://itseasypop.github.io/security-research/research/REV-027721/) | Review | not scored | Review of “Answer: Yes — t = 423,639 is the smallest positive trace with both 2^521 +/- t prime, but zero b in 751..1000 realize even prime #E\_b” |
| [REV-027697](https://itseasypop.github.io/security-research/research/REV-027697/) | Review | not scored | Review of “Answer: Yes — the cached hybrid vector loop ignores serror and v\[7\] also fails P-521, so always-true VerifySchnorrSignature would still pass” |
| [REV-027665](https://itseasypop.github.io/security-research/research/REV-027665/) | Review | matched | Review of “SuperH SH-1 sh-elf-gcc builds lower modinv32, fe\_mul, and scalar\_mul to branching \_\_\_muldi3 and \_\_\_mulsi3” |
| [REV-027652](https://itseasypop.github.io/security-research/research/REV-027652/) | Review | matched | Review of “No test triggers InvalidOutpoint when add\_foreign\_utxo sees an out-of-bounds vout” |
| [REV-027642](https://itseasypop.github.io/security-research/research/REV-027642/) | Review | mismatched | Review of “libsecp521r1 field/modinv32, Goldilocks, and bip-impl invariants at R4” |
| [REV-027637](https://itseasypop.github.io/security-research/research/REV-027637/) | Review | not scored | Review of “Answer: P2MR enforces Tapscript's 1000-item MAX\_STACK\_SIZE identically, raises element cap to 6000B in 0xc2 (520B in 0xc4), and leaves 0xc0 unexecuted” |
| [REV-027628](https://itseasypop.github.io/security-research/research/REV-027628/) | Review | not scored | Review of “Answer: Curve448/Decaf448 has gcd(l\_twist - 1, l - 1) = 2 and gcd(l\_twist + 1, l + 1) = 2 (no odd shared Cheon divisors)” |
| [REV-027609](https://itseasypop.github.io/security-research/research/REV-027609/) | Review | not scored | Review of “Answer: P-521 Schnorr adaptors must conditionally negate extraction t = +-(s' - s) mod n when y(R + T) is odd” |
| [REV-027597](https://itseasypop.github.io/security-research/research/REV-027597/) | Review | matched | Review of “Answer: taproot\_tree\_helper does not reject empty script lists for p2mr\_construct, and produces an empty Merkle path for 1 leaf” |
| [REV-027585](https://itseasypop.github.io/security-research/research/REV-027585/) | Review | matched | Review of “Answer: DecodeDestination rejects empty-program witness v2 Bech32m strings (0 bytes) and returns CNoDestination before WitnessUnknown” |
| [REV-027583](https://itseasypop.github.io/security-research/research/REV-027583/) | Review | matched | Review of “Answer: bdk-dev SPHX\_LAYER\_COUNT=5 and SPHX\_XMSS\_HEIGHT=9 (45-bit hypertree) match R4 SHRINCS specification verbatim” |
| [REV-027559](https://itseasypop.github.io/security-research/research/REV-027559/) | Review | matched | Review of “p521\_fe\_impl\_cmov and p521\_fe\_storage\_cmov leave volatile secret flag vflag uncleared on stack” |
| [REV-027537](https://itseasypop.github.io/security-research/research/REV-027537/) | Review | matched | Review of “Fiat-Crypto P-521 field arithmetic bound and weight checks at R4” |
| [REV-027532](https://itseasypop.github.io/security-research/research/REV-027532/) | Review | matched | Review of “SortedMultiVec sorts uncompressed keys by compressed bytes” |
| [GRV-109533](https://itseasypop.github.io/security-research/research/GRV-109533/) | Null result | accepted | slh/guard/ud.v proves no public second-GEN guard although its docstring says one; the game code still refuses it |
| [REV-025859](https://itseasypop.github.io/security-research/research/REV-025859/) | Review | matched | Review of “Unwiped secret scalar and wNAF copies on unbuilt keypair tweak path” |
| [REV-025809](https://itseasypop.github.io/security-research/research/REV-025809/) | Review | matched | Review of “Archived gej\_rescale audit cites nonexistent macro P521\_FE\_MAGNITUDE\_MAX” |
| [REV-025772](https://itseasypop.github.io/security-research/research/REV-025772/) | Review | matched | Review of “group\_impl.h:343-349 omits p521\_ge\_is\_valid\_var” |
| [REV-025766](https://itseasypop.github.io/security-research/research/REV-025766/) | Review | matched | Review of “p521\_fe\_add 9x58 overflow via VERIFY-admitted normalized magnitude-0 limb” |
| [REV-025746](https://itseasypop.github.io/security-research/research/REV-025746/) | Review | matched | Review of “libsecp521r1 has no silentpayments.h (actual header is p521/include/secp521r1\_silentpayments.h)” |
| [REV-025714](https://itseasypop.github.io/security-research/research/REV-025714/) | Review | matched | Review of “SafeGCD audit wrongly denies out-of-range uint32\_t-to-int32\_t casts” |
| [REV-025703](https://itseasypop.github.io/security-research/research/REV-025703/) | Review | matched | Review of “Scalar parity audit cites nonexistent unprefixed is\_even in ecmult\_impl.h” |
| [GRV-104158](https://itseasypop.github.io/security-research/research/GRV-104158/) | Null result | accepted | Partial null result: a clean-store libshrincs-full dev shell needs 45 source builds and 175 cached paths; the audit build itself did not complete here |
| [GRV-103059](https://itseasypop.github.io/security-research/research/GRV-103059/) | Null result | accepted | Null result: uncharged SQUERY scans stay in the deferred table and the q/2^128 ROM bound still holds |
| [GRV-103058](https://itseasypop.github.io/security-research/research/GRV-103058/) | Null result | accepted | Null result: ChainMeet sets chain verdict 3 and R\_chain\_pre, not R\_chain\_tcr, handles it |
| [GRV-103057](https://itseasypop.github.io/security-research/research/GRV-103057/) | Null result | accepted | Null result: pre\_decision counts earlier positive digits so zero-digit chains do not shift the PCHECK slot |
| [GRV-102871](https://itseasypop.github.io/security-research/research/GRV-102871/) | Null result | accepted | Null result: T\_sf\_Th needs no extra M\_l length condition beyond its 512-byte type |
| [GRV-102870](https://itseasypop.github.io/security-research/research/GRV-102870/) | Null result | accepted | Null result: slh\_prefix excludes slh\_CHECK, so slh\_acc\_pr\_ex has one M for every acc |
| [GRV-102869](https://itseasypop.github.io/security-research/research/GRV-102869/) | Null result | accepted | Null result: chain-TCR targets and table offsets keep every committed position below 15 |
| [GRV-102868](https://itseasypop.github.io/security-research/research/GRV-102868/) | Null result | accepted | Null result: every leaf\_roots\_inv use pins ud\_pp\_loc or couples its read and write |
| [GRV-100763](https://itseasypop.github.io/security-research/research/GRV-100763/) | Null result | accepted | Null result: wtcr\_dec and wpre\_dec are complementary on one forgery, and R\_chain\_pre checks wtcr\_dec first to match G\_post\_chain |
| [GRV-100761](https://itseasypop.github.io/security-research/research/GRV-100761/) | Null result | accepted | Null result: seed guesses and candidate evaluations share the single budget q in grind\_numeric; the bound is q/2^128 with no cap factor |
| [GRV-100760](https://itseasypop.github.io/security-research/research/GRV-100760/) | Null result | accepted | Null result: XMSS and FXMSS root recovery puts sibling before node when the k-th leaf-index bit is 1 and node before sibling when it is 0, matching impl/shrincs.py |
| [GRV-100632](https://itseasypop.github.io/security-research/research/GRV-100632/) | Null result | accepted | Null result: TCRX\_rom XCHECK charges and reads both hashes before the game bit so b = true and b = false have identical aborts and table state |
| [GRV-100631](https://itseasypop.github.io/security-research/research/GRV-100631/) | Null result | accepted | Null result: with budget p = 0, SMTCR\_game TQUERY always aborts, GETPP and EVAL succeed, and CHECK returns false on both bits |
| [GRV-100162](https://itseasypop.github.io/security-research/research/GRV-100162/) | Null result | accepted | Null result: WOTS+C chain iteration never evaluates F at chain position 15; positions 0..14 are exactly the domain of tw\_chain\_inj |
| [GRV-098740](https://itseasypop.github.io/security-research/research/GRV-098740/) | Null result | accepted | Null result: ITSR-Classical.pdf is self-contained and the main security analysis cites ITSR Theorem 2, not the reverse |
| [GRV-098557](https://itseasypop.github.io/security-research/research/GRV-098557/) | Null result | accepted | Null result: statement.v imports prf.reduction only for shrincs\_R\_prf and shrincs\_R\_prf\_msg in shrincs\_full\_correct\_and\_secure |
| [GRV-098143](https://itseasypop.github.io/security-research/research/GRV-098143/) | Null result | accepted | No pin is dropped at the pin: every guard directory is one level deep, and a deeper or shallower one would make Gate 7 fail, not pass |
| [REV-020374](https://itseasypop.github.io/security-research/research/REV-020374/) | Review | matched | Review of “half\_one scope review cites out-of-bounds lines 50-72 in 71-line p521/src/curves/secp521r1.h” |
| [REV-020359](https://itseasypop.github.io/security-research/research/REV-020359/) | Review | matched | Review of “Archived Co-Z ecmult note cites misspelled path schnorrssig/main\_impl.h” |
| [REV-020349](https://itseasypop.github.io/security-research/research/REV-020349/) | Review | matched | Review of “Archived declassify note cites nonexistent p521\_declassify at p521\_impl.h:253” |
| [REV-020321](https://itseasypop.github.io/security-research/research/REV-020321/) | Review | mismatched | Review of “p521\_fe\_impl\_mul aliasing review cites nonexistent p521\_modinv64\_signed62\_to\_fe” |
| [REV-020318](https://itseasypop.github.io/security-research/research/REV-020318/) | Review | matched | Review of “wNAF recoding review wrongly equates HALF\_N to 2^520 - 1 and cites line 72 of 71-line secp521r1.h” |
| [REV-020312](https://itseasypop.github.io/security-research/research/REV-020312/) | Review | matched | Review of “Double-var zero-z audit cites nonexistent unprefixed gej\_verify in group\_impl.h” |
| [REV-020277](https://itseasypop.github.io/security-research/research/REV-020277/) | Review | matched | Review of “Prior audit note cites nonexistent p521\_ec\_pubkey\_tweak\_add instead of secp521r1\_ec\_pubkey\_tweak\_add” |
| [REV-020259](https://itseasypop.github.io/security-research/research/REV-020259/) | Review | mismatched | Review of “9x58 squaring review cites out-of-bounds field.h:261 and nonexistent p521\_fe\_mul\_shift” |
| [REV-020219](https://itseasypop.github.io/security-research/research/REV-020219/) | Review | matched | Review of “Prior audit note cites p521/src/sha512.h lines 1-45 on 42-line file (3L past EOF)” |
| [REV-020185](https://itseasypop.github.io/security-research/research/REV-020185/) | Review | matched | Review of “Prior audit note cites nonexistent p521\_ge\_cmov in p521/src/group\_impl.h” |
| [REV-020156](https://itseasypop.github.io/security-research/research/REV-020156/) | Review | mismatched | Review of “Mbed TLS mbedtls\_ecp\_check\_privkey runs variable-time mbedtls\_mpi\_cmp\_mpi on every P-521 ECDSA nonce” |
| [REV-020134](https://itseasypop.github.io/security-research/research/REV-020134/) | Review | matched | Review of “Silent-payments bitwise &= audit cites nonexistent unprefixed ec\_pubkey\_create\_helper” |
| [REV-020102](https://itseasypop.github.io/security-research/research/REV-020102/) | Review | matched | Review of “Archived shift-assumption note pins src/assumptions.h lines 60-80 past 77-line EOF” |
| [REV-020044](https://itseasypop.github.io/security-research/research/REV-020044/) | Review | matched | Review of “Archived scratch-space note pins ecmult\_impl.h lines 556-700 past 695-line EOF” |
| [REV-020034](https://itseasypop.github.io/security-research/research/REV-020034/) | Review | matched | Review of “Archived field-cmov note cites nonexistent p521\_fe\_impl\_storage\_cmov” |
| [REV-020020](https://itseasypop.github.io/security-research/research/REV-020020/) | Review | matched | Review of “Scalar caller audit cites nonexistent p521\_keypair\_load instead of secp521r1\_keypair\_load” |
| [REV-020011](https://itseasypop.github.io/security-research/research/REV-020011/) | Review | matched | Review of “Testdata header audit cites nonexistent p521\_x0\_and\_degenerate\_point\_constants symbol” |
| [REV-020001](https://itseasypop.github.io/security-research/research/REV-020001/) | Review | matched | Review of “Scalar census omits masked Silent Payments and 64-byte ECDSA message helper” |
| [REV-019962](https://itseasypop.github.io/security-research/research/REV-019962/) | Review | not penalized | Review of “p521\_ecmult leaks secret tweak via keypair\_tweak\_add static-context fallback” |
| [REV-019945](https://itseasypop.github.io/security-research/research/REV-019945/) | Review | matched | Review of “Seckey tweak aliasing audit cites nonexistent concatenated tweak\_add and scalar\_set\_b66 symbols” |
| [REV-019682](https://itseasypop.github.io/security-research/research/REV-019682/) | Review | matched | Review of “Record pins proof/audit/allowed.txt lines 1-40 on a 31-line file (9L past EOF)” |
| [REV-019675](https://itseasypop.github.io/security-research/research/REV-019675/) | Review | matched | Review of “Record says the stored public-key loader is only called from serialize; 21 in-scope sites call it” |
| [REV-019657](https://itseasypop.github.io/security-research/research/REV-019657/) | Review | matched | Review of “Prior report cites test/functional/test\_framework/crypto/p521.py L175-190 on 156-line file (+34L EOF)” |
| [REV-019606](https://itseasypop.github.io/security-research/research/REV-019606/) | Review | matched | Review of “P-521 packed66 parser accepts x=0 points of both parities” |
| [REV-019592](https://itseasypop.github.io/security-research/research/REV-019592/) | Review | matched | Review of “No output length in the tree reaches the 136-byte rate, so the squeeze re-permutation never runs” |
| [REV-019520](https://itseasypop.github.io/security-research/research/REV-019520/) | Review | matched | Review of “No shipped test ties a recovered public key to supplied SEC1 bytes, though 542 verify cases do” |
| [REV-019492](https://itseasypop.github.io/security-research/research/REV-019492/) | Review | matched | Review of “Prior audit note cites src/script/p2mr.cpp lines 1-120 on 58-line file (62L past EOF)” |
| [REV-019434](https://itseasypop.github.io/security-research/research/REV-019434/) | Review | matched | Review of “sender\_create\_outputs early ARG\_CHECK exits leave outputs unzeroed” |
| [REV-019370](https://itseasypop.github.io/security-research/research/REV-019370/) | Review | pending | Review of “Record pins proof/audit/probe.v lines 1-200 on a 27-line file (173L past EOF)” |
| [REV-019352](https://itseasypop.github.io/security-research/research/REV-019352/) | Review | matched | Review of “Record cites ssprove/hash.v lines 56-180 twice on a 175-line file (5L past EOF)” |
| [REV-019307](https://itseasypop.github.io/security-research/research/REV-019307/) | Review | pending | Review of “Record has three out-of-bounds ROM pins: grind\_oracle\_cost.v, smtcr\_seed\_cost.v, grind\_instances.v” |
| [REV-019274](https://itseasypop.github.io/security-research/research/REV-019274/) | Review | matched | Review of “Record claims DEBUG\_CONFIG\_DEF is never used anywhere in pinned tree; 5 uses exist in src/” |
| [REV-019222](https://itseasypop.github.io/security-research/research/REV-019222/) | Review | matched | Review of “Record says field vectors at lines 14 and 19 have bit 520 set because of their second byte; both have it clear” |
| [REV-019154](https://itseasypop.github.io/security-research/research/REV-019154/) | Review | matched | Review of “Record claims 2 executable call sites of secp521r1\_schnorrsig\_sign; omits test\_verify.c:239” |
| [REV-019145](https://itseasypop.github.io/security-research/research/REV-019145/) | Review | matched | Review of “Record says every SHA-512 working buffer is wiped before return; the 16-byte length block in finalize is not” |
| [REV-019132](https://itseasypop.github.io/security-research/research/REV-019132/) | Review | pending | Review of “Record cites rom/grind\_cost.v lines 60-98 twice on a 93-line file (5L past EOF)” |
| [GRV-097970](https://itseasypop.github.io/security-research/research/GRV-097970/) | Null result | accepted | Honest FORS tweaks always have layer 0, and no proof needs it: the FORS classes ignore the layer byte and test only type 3 and the height word, which keeps them apart from XMSS |
| [GRV-097946](https://itseasypop.github.io/security-research/research/GRV-097946/) | Null result | accepted | Yes: G\_forge\_randomized, G\_forge\_reprogrammed and R\_reprogram all declare shrincs\_fxmss\_locs, and the ideal hop reuses the real hop's invariant only because of that |
| [GRV-097911](https://itseasypop.github.io/security-research/research/GRV-097911/) | Null result | accepted | No extra hypothesis is needed: th\_dN T is a dist, which SSProve defines as code with no locations and no imports, so its output cannot depend on the heap |
| [GRV-097785](https://itseasypop.github.io/security-research/research/GRV-097785/) | Null result | accepted | Already known: both seed cases of prepared\_leaf\_coupling\_gen\_sim reach the same frame before the store and finish lemmas |
| [GRV-097771](https://itseasypop.github.io/security-research/research/GRV-097771/) | Null result | accepted | Yes, by design: leaf\_outer\_inv keeps ks, kp, done and scnt equal, and every oracle writes them the same way on both sides |
| [GRV-097709](https://itseasypop.github.io/security-research/research/GRV-097709/) | Null result | accepted | Yes: SIGN coupling reads legality from the write-once GEN state, so leaf\_schedule\_nth always applies |
| [GRV-086747](https://itseasypop.github.io/security-research/research/GRV-086747/) | Null result | accepted | Already known: u = 0 cannot reach p521\_ecmult\_verify\_antipa, and if it did the P term is skipped before u\_neg is read |
| [GRV-086745](https://itseasypop.github.io/security-research/research/GRV-086745/) | Null result | accepted | Already known: packed66 public-key decompression works on public data, so a failed curve check needs no scratch wipe |
| [GRV-086718](https://itseasypop.github.io/security-research/research/GRV-086718/) | Null result | accepted | Already known: p521\_ecmult\_verify\_antipa does not check u, v \< 2^261 itself; its only caller guarantees it via half-GCD |
| [GRV-086656](https://itseasypop.github.io/security-research/research/GRV-086656/) | Null result | rejected | Already known: normalize\_var callers were audited in GRV-072319; FND-116630 found the one undeclassified route |
| [GRV-086613](https://itseasypop.github.io/security-research/research/GRV-086613/) | Null result | accepted | Already known: p521\_gej\_double outputs (4, 3, 1), inside the (4, 4, 1) VERIFY maxima; limb bounds checked, infinity only as 0/1 |
| [GRV-086545](https://itseasypop.github.io/security-research/research/GRV-086545/) | Null result | accepted | Null result: the 32-bit mask in scalar\_low\_impl.h p521\_scalar\_cmov matches the 64-bit one; no sign extension occurs |
| [GRV-085553](https://itseasypop.github.io/security-research/research/GRV-085553/) | Null result | accepted | Null result: no SSProve game path supplies leaf height 255 to fxmss\_pubkey\_from\_sig |
| [GRV-085331](https://itseasypop.github.io/security-research/research/GRV-085331/) | Null result | accepted | Null result: erase\_seeded\_event accounts for None assertion aborts on both sides |
| [GRV-085139](https://itseasypop.github.io/security-research/research/GRV-085139/) | Null result | accepted | Null result: smpre\_preserves\_frame keeps its invariant across assertion failures and sampler aborts |
| [REV-019126](https://itseasypop.github.io/security-research/research/REV-019126/) | Review | pending | Review of “Record pins p2mr\_hybrid\_secp256k1\_vectors.json L239-280 on a 269-line file (11L past EOF)” |
| [REV-019105](https://itseasypop.github.io/security-research/research/REV-019105/) | Review | pending | Review of “Record cites roots\_hop.v L230-275 (259L file) and branch.v L69-130 (129L file)” |
| [REV-018273](https://itseasypop.github.io/security-research/research/REV-018273/) | Review | matched | Review of “Audit record bounds 9x58 multiply rows by 9 \* 2^124 for limbs up to 2^62 - 1; row 0 then reaches 17 \* 2^124” |
| [REV-018267](https://itseasypop.github.io/security-research/research/REV-018267/) | Review | matched | Review of “Record says six of nine seeded test scalars are at or above the group order; replaying the RNG gives one” |
| [REV-018230](https://itseasypop.github.io/security-research/research/REV-018230/) | Review | matched | Review of “p521\_fe\_sqrt\_var is fake; uses p521\_fe\_sqrt” |
| [REV-018149](https://itseasypop.github.io/security-research/research/REV-018149/) | Review | matched | Review of “Merged notes name MuSig and adaptor sites with functions absent from the tree” |
| [REV-018134](https://itseasypop.github.io/security-research/research/REV-018134/) | Review | matched | Review of “Record says the field byte parser rejects p by a memcmp against P521\_FE\_P\_BYTES; no such comparison exists” |
| [REV-018069](https://itseasypop.github.io/security-research/research/REV-018069/) | Review | matched | Review of “p521\_fe\_equal\_var and p521\_ecdsa\_sig\_recover do not exist” |
| [REV-018039](https://itseasypop.github.io/security-research/research/REV-018039/) | Review | matched | Review of “Merged record's non-residue test key x = p - 1 is a valid curve point that the xpub parser accepts” |
| [REV-017992](https://itseasypop.github.io/security-research/research/REV-017992/) | Review | matched | Review of “Archived schnorrsig\_verify note cites nonexistent function secp521r1\_adaptor\_verify” |
| [REV-017967](https://itseasypop.github.io/security-research/research/REV-017967/) | Review | matched | Review of “Generator comb table review cites out-of-bounds line 80 in 79-line ecmult\_gen\_compute\_table\_impl.h” |
| [REV-017886](https://itseasypop.github.io/security-research/research/REV-017886/) | Review | matched | Review of “No vector sets the scalar to one past the order” |
| [REV-017853](https://itseasypop.github.io/security-research/research/REV-017853/) | Review | matched | Review of “p521\_fe\_sub 9x58 wraps uint64\_t at normalized magnitude 0 with m=31” |
| [REV-017801](https://itseasypop.github.io/security-research/research/REV-017801/) | Review | matched | Review of “Null-result record says set\_b66 masks the top word and 2^521 gives gte\_n = 0; both are false” |
| [REV-017740](https://itseasypop.github.io/security-research/research/REV-017740/) | Review | matched | Review of “Null-result record gives the second operand of field vector 5 as 2^512 - 1; the table holds 2^520 - 1” |
| [REV-017718](https://itseasypop.github.io/security-research/research/REV-017718/) | Review | matched | Review of “Pinned CI forces INT64 signed30 build, contradicting claimed absence” |
| [REV-017667](https://itseasypop.github.io/security-research/research/REV-017667/) | Review | matched | Review of “p521\_fe\_is\_quad\_var is fake; ret==0 falls back to p521\_fe\_sqrt” |
| [REV-017576](https://itseasypop.github.io/security-research/research/REV-017576/) | Review | matched | Review of “Null-result record on SHAKE256 tags pins nonexistent secp521r1\_hd\_xpub\_derive symbol” |
| [REV-017489](https://itseasypop.github.io/security-research/research/REV-017489/) | Review | matched | Review of “p521\_fe\_vecs\[3\] passes a = 2, not 2^520, into field inversion” |
| [REV-017464](https://itseasypop.github.io/security-research/research/REV-017464/) | Review | matched | Review of “secp521r1\_hd\_xpriv\_seckey has zero negative, out-of-range, or NULL-pointer unit tests” |
| [REV-017442](https://itseasypop.github.io/security-research/research/REV-017442/) | Review | matched | Review of “p521\_sc\_vecs omits n and 2^521 - 1; line 38 is 2^520 and line 67 is k = n - 2” |
| [REV-017430](https://itseasypop.github.io/security-research/research/REV-017430/) | Review | matched | Review of “Null-result record on declassify checks cites nonexistent p521\_schnorr\_sign six times” |
| [REV-017283](https://itseasypop.github.io/security-research/research/REV-017283/) | Review | matched | Review of “Secret Silent Payments tweak t\_k reaches variable-time field and group paths” |
| [REV-017277](https://itseasypop.github.io/security-research/research/REV-017277/) | Review | matched | Review of “p521\_modinv32\_mul\_cmp\_30 has 48 call sites in modinv32\_impl.h, not 40” |
| [REV-017128](https://itseasypop.github.io/security-research/research/REV-017128/) | Review | matched | Review of “libsecp521r1 reports its own errors as \[libsecp256k1\]; its external-callback build imports secp256k1\_ symbols” |
| [REV-015743](https://itseasypop.github.io/security-research/research/REV-015743/) | Review | matched | Review of “Preallocated P-521 context header states no alignment contract” |
| [REV-015734](https://itseasypop.github.io/security-research/research/REV-015734/) | Review | pending | Review of “VM eagerly builds 65,536-cell iota and grind Z.of\_nat is quadratic” |
| [REV-015679](https://itseasypop.github.io/security-research/research/REV-015679/) | Review | matched | Review of “PARI/GP ellsea(E, 1) checks only #E, not the quadratic twist, and hides prime twists” |
| [GRV-084442](https://itseasypop.github.io/security-research/research/GRV-084442/) | Null result | accepted | Rocq checks location membership per game and separation at composition in games.v |
| [GRV-084358](https://itseasypop.github.io/security-research/research/GRV-084358/) | Null result | accepted | FXMSS leaf sampling keeps reads equal outside each private set with heap\_ignore |
| [GRV-083343](https://itseasypop.github.io/security-research/research/GRV-083343/) | Null result | accepted | P-521 field row 0 yields p - 1 through both subtraction paths in both limb layouts |
| [REV-015299](https://itseasypop.github.io/security-research/research/REV-015299/) | Review | matched | Review of “The square-cofactor case has no corresponding quadratic order” |
| [REV-015177](https://itseasypop.github.io/security-research/research/REV-015177/) | Review | matched | Review of “P-521 SCALAR\_MAX\_BYTES=66 still panics against ring's 72/68-byte limb buffers” |
| [REV-015096](https://itseasypop.github.io/security-research/research/REV-015096/) | Review | pending | Review of “Tutorial audit check omits main's Dune seven-gate audit and cross-pin documentation mismatch” |
| [REV-015090](https://itseasypop.github.io/security-research/research/REV-015090/) | Review | matched | Review of “wolfSSL ECC\_MIN\_KEY\_SZ=521 leaves built-in SM2P256V1 compiled in ecc\_sets\[\]” |
| [REV-015047](https://itseasypop.github.io/security-research/research/REV-015047/) | Review | pending | Review of “The trust discussion omits the scope of the reference-vector comparison” |
| [REV-015007](https://itseasypop.github.io/security-research/research/REV-015007/) | Review | matched | Review of “P-521 C\_513 has 10^8-smooth factor 22,193,543; Cheon cost is 2^243.89” |
| [REV-014988](https://itseasypop.github.io/security-research/research/REV-014988/) | Review | matched | Review of “The requested 10^8 screen of C\_513 finds prime factor 22,193,543 missed by the 200k trial division” |
| [REV-014978](https://itseasypop.github.io/security-research/research/REV-014978/) | Review | not penalized | Review of “One rational 2-torsion root does not imply v\_2(#E) = 1; 155 of 303 one-root curves have 4 / #E” |
| [REV-014970](https://itseasypop.github.io/security-research/research/REV-014970/) | Review | not penalized | Review of “Raw Hasse-bound discriminant does not exclude small fundamental CM discriminants over F\_{2^521-1}” |
| [REV-014890](https://itseasypop.github.io/security-research/research/REV-014890/) | Review | matched | Review of “HKDF-1024 from 512-bit support has TV \>= 1-2^-9, not 2^-503 on Z\_n” |
| [REV-014880](https://itseasypop.github.io/security-research/research/REV-014880/) | Review | matched | Review of “Goldilocks prime p\_448 is 3 mod 4 with (p\_448+1)/4 = 2^446 - 2^222 needing only 9 mults” |
| [REV-014839](https://itseasypop.github.io/security-research/research/REV-014839/) | Review | matched | Review of “The P-521 constants report repeats an outdated claim about the 471-bit remainder of n minus one” |
| [REV-014815](https://itseasypop.github.io/security-research/research/REV-014815/) | Review | matched | Review of “Sixth-power coset k=0 over F\_{2^521-1} forces 12 / #E\_1458 directly via explicit Z/2Z x Z/6Z torsion” |
| [REV-014760](https://itseasypop.github.io/security-research/research/REV-014760/) | Review | matched | Review of “A merged 3-torsion census of b in \[1501, 1750\] counts 17 curve pairs with 3 dividing both orders” |
| [REV-014665](https://itseasypop.github.io/security-research/research/REV-014665/) | Review | not penalized | Review of “P-521 2^16-smooth Cheon metric is 790328, not non-smooth” |
| [REV-014659](https://itseasypop.github.io/security-research/research/REV-014659/) | Review | matched | Review of “Twist d mod 35 cost note omits projection multiplications (1,511 vs 751 ops, not ~5 ops)” |
| [REV-014599](https://itseasypop.github.io/security-research/research/REV-014599/) | Review | not penalized | Review of “Unqualified 2^243.891 Cheon (n+1) bound is stale; complete C\_513 factorization gives 2^174.59” |
| [REV-014592](https://itseasypop.github.io/security-research/research/REV-014592/) | Review | matched | Review of “P-521/Brainpool P512r1 rho gap is 4.792 bits (27.70x), not 4.5” |
| [REV-014552](https://itseasypop.github.io/security-research/research/REV-014552/) | Review | not penalized | Review of “Tripwire eviction note claims 0xc4/0xc5-prefixed P2WSH spends are valid and falsely evicted once” |
| [REV-014537](https://itseasypop.github.io/security-research/research/REV-014537/) | Review | matched | Review of “Two- and three-torsion rejection note wrongly equates divisibility with small cofactor h in {2,3,4}” |
| [REV-014533](https://itseasypop.github.io/security-research/research/REV-014533/) | Review | matched | Review of “P-521 divisor-multiple table has wrong coordinates and Hamming weights in all ten rows” |
| [REV-014507](https://itseasypop.github.io/security-research/research/REV-014507/) | Review | matched | Review of “Wallet backup record overstates minimum secrets needed to spend P2MR outputs” |
| [REV-014474](https://itseasypop.github.io/security-research/research/REV-014474/) | Review | pending | Review of “The 2251 to 2500 sign count omits the equality case for 522 bits” |
| [REV-014464](https://itseasypop.github.io/security-research/research/REV-014464/) | Review | not penalized | Review of “Prime-conditioned P-521 twist-cofactor rank is 80.10% to 80.24%, not 77.7%” |
| [REV-014459](https://itseasypop.github.io/security-research/research/REV-014459/) | Review | not penalized | Review of “Sato-Tate Q-Q note claims an uncomputed drand48 null result and non-KS 95% bands” |
| [REV-014392](https://itseasypop.github.io/security-research/research/REV-014392/) | Review | matched | Review of “Note calls negation a field automorphism” |
| [REV-014383](https://itseasypop.github.io/security-research/research/REV-014383/) | Review | not penalized | Review of “S\_940..S\_949 has no 4-torsion: only 940, 944, 949 are Euler-valid and all have v\_2 \<= 1” |
| [REV-014364](https://itseasypop.github.io/security-research/research/REV-014364/) | Review | not penalized | Review of “First-digit q\_l used as exact v\_l=1 for l\>=7 inflates P(S\<=35)” |
| [REV-014355](https://itseasypop.github.io/security-research/research/REV-014355/) | Review | matched | Review of “SEA sieve uses wrong ell / #E(F\_ell); true ell / #E(F\_p) drops below 20% at ell=5” |
| [REV-014330](https://itseasypop.github.io/security-research/research/REV-014330/) | Review | matched | Review of “a=-3 substitution misstates a=0 discriminant -432\*b^2 as incomplete” |
| [REV-013983](https://itseasypop.github.io/security-research/research/REV-013983/) | Review | matched | Review of “The 488-bit n-plus-one cofactor is already three published primes” |
| [REV-013967](https://itseasypop.github.io/security-research/research/REV-013967/) | Review | matched | Review of “P-521 C490 is already factored: l\_twist q461 is known” |
| [REV-013952](https://itseasypop.github.io/security-research/research/REV-013952/) | Review | matched | Review of “The 522-bit write-up assigns curves to seeds that have none” |
| [REV-013930](https://itseasypop.github.io/security-research/research/REV-013930/) | Review | matched | Review of “The twist write-up asks ECM for a 490-bit cofactor already factored” |
| [REV-013924](https://itseasypop.github.io/security-research/research/REV-013924/) | Review | not penalized | Review of “Wrong curve family invalidates a 522-bit crossing census” |
| [REV-013905](https://itseasypop.github.io/security-research/research/REV-013905/) | Review | matched | Review of “Gx does lift on E(-b); the record tested the wrong right-hand side” |
| [REV-013211](https://itseasypop.github.io/security-research/research/REV-013211/) | Review | pending | Review of “Nonce prep copies the secret scalar by value into the base multiply” |
| [REV-013204](https://itseasypop.github.io/security-research/research/REV-013204/) | Review | not penalized | Review of “Nonstandard 41-bit SHA-1 head gives 569 QR candidates instead of 584” |
| [REV-013185](https://itseasypop.github.io/security-research/research/REV-013185/) | Review | matched | Review of “Uniform-integer model overstates P-521 prime-twist frequency by 35.5% versus GL2 Frobenius distribution” |
| [REV-013158](https://itseasypop.github.io/security-research/research/REV-013158/) | Review | matched | Review of “P-521 twist smoothness analysis omits the 200,000 bound and misapplies Dickman rho to smooth parts” |
| [REV-013115](https://itseasypop.github.io/security-research/research/REV-013115/) | Review | not penalized | Review of “Wrong lattice convention makes claimed LLL/beta=2 answer at m=62-65 fail” |
| [REV-013028](https://itseasypop.github.io/security-research/research/REV-013028/) | Review | matched | Review of “All-divisor pairing identity misses forced 2-divisibility and asked smooth mean” |
| [REV-012983](https://itseasypop.github.io/security-research/research/REV-012983/) | Review | matched | Review of “P-521 debug self-check also misses odd-small-y nonce parity flips” |
| [GRV-066680](https://itseasypop.github.io/security-research/research/GRV-066680/) | Null result | accepted | None of the 583 QR curves in S\_0..S\_1134 is singular or has j in {0, 1728} |
| [REV-012278](https://itseasypop.github.io/security-research/research/REV-012278/) | Review | matched | Review of “C\_488 in P-521 n+1 already splits into 75-, 145-, and 270-bit factors above 10^9” |
| [REV-012109](https://itseasypop.github.io/security-research/research/REV-012109/) | Review | matched | Review of “Tripwire monotonicity null result overlooks partial-flush crash replay dropping the marker” |
| [REV-012084](https://itseasypop.github.io/security-research/research/REV-012084/) | Review | matched | Review of “Even-order census in S\_0..S\_1134 is computable: 397 of 583, not undetermined” |
| [REV-012039](https://itseasypop.github.io/security-research/research/REV-012039/) | Review | matched | Review of “Dual-prime P-521 seed estimate uses twin-prime 1.32 instead of GL\_2 constant 0.574 and ignores 0-prime census” |
| [REV-012014](https://itseasypop.github.io/security-research/research/REV-012014/) | Review | matched | Review of “P-521 Schnorr vectors and unit tests leave challenge e = 0 (R = sG) acceptance untested” |
| [REV-011858](https://itseasypop.github.io/security-research/research/REV-011858/) | Review | matched | Review of “Eligible prime-order skips remain, so the zero-skip posterior is the wrong row” |
| [REV-010703](https://itseasypop.github.io/security-research/research/REV-010703/) | Review | matched | Review of “OpenSSL s390x Ed448 sign ignores cached pubkey, software path hashes it” |
| [REV-010601](https://itseasypop.github.io/security-research/research/REV-010601/) | Review | matched | Review of “P-521 reuse ceiling charges 65 control bytes where depth one is 33” |
| [REV-010596](https://itseasypop.github.io/security-research/research/REV-010596/) | Review | matched | Review of “The vacuous divisor condition answers a different event than a smooth part” |
| [REV-010590](https://itseasypop.github.io/security-research/research/REV-010590/) | Review | matched | Review of “AWS-LC i2d\_ECPrivateKey dereferences a NULL key before its NULL guard” |
| [GRV-055692](https://itseasypop.github.io/security-research/research/GRV-055692/) | Null result | accepted | Scalar.sub is correct for zero operands and a \< b; the 446-row test has neither zero but 223 borrowing rows |
| [GRV-055048](https://itseasypop.github.io/security-research/research/GRV-055048/) | Null result | accepted | Decaf448Scalar has no size check against decaf448.Scalar because Scalar is a limb type, not its ABI form |
| [GRV-054959](https://itseasypop.github.io/security-research/research/GRV-054959/) | Null result | accepted | Every factor-of-4 term in fiat\_p521\_carry\_square is a wrapped cross product, and all nine columns match a^2 |
| [GRV-054829](https://itseasypop.github.io/security-research/research/GRV-054829/) | Null result | accepted | The int shift (1\<\<28) - 1 in libgoldilocks arch\_32 gf\_mul is well defined for every int of 32 bits or more |
| [GRV-054798](https://itseasypop.github.io/security-research/research/GRV-054798/) | Null result | accepted | One uint64\_t cast per product is enough: the uint32\_t limb is converted to uint64\_t before every multiply in carry\_mul |
| [GRV-054723](https://itseasypop.github.io/security-research/research/GRV-054723/) | Null result | accepted | FeToBytes normalizes its own copy of the field element; the caller's limbs are never written |
| [GRV-054456](https://itseasypop.github.io/security-research/research/GRV-054456/) | Null result | accepted | Tripwire tests recompute the script for default and override keys |
| [GRV-054455](https://itseasypop.github.io/security-research/research/GRV-054455/) | Null result | accepted | The P-521 header points to the matching key and signature layout |
| [GRV-054210](https://itseasypop.github.io/security-research/research/GRV-054210/) | Null result | accepted | The P-521 header completes its challenge definition on lines 18-20 |
| [GRV-032505](https://itseasypop.github.io/security-research/research/GRV-032505/) | Null result | accepted | Null result: SMUD\_rom exposes no check oracle; all four I\_SMUD\_rom oracles and all 10 guard lemmas are pinned in guards.v |
| [GRV-032481](https://itseasypop.github.io/security-research/research/GRV-032481/) | Null result | accepted | Null result: query\_update\_log does not conflict with log uniqueness; no read\_entries or ICHECK lemma assumes uniq log |
| [GRV-032453](https://itseasypop.github.io/security-research/research/GRV-032453/) | Null result | accepted | Answer to ASK-004476: BIP 460, P2MR and Flockroot can unambiguously share witness v2 via length/tag-prefixed witness programs |
| [GRV-032429](https://itseasypop.github.io/security-research/research/GRV-032429/) | Null result | accepted | Null result: kernel\_image\_put does not block any complete\_heap caller; tape\_loc writes use P-guarded kernel\_image\_preserves |
| [GRV-032417](https://itseasypop.github.io/security-research/research/GRV-032417/) | Null result | accepted | Null result: frozen-mode operations never mutate tape\_loc and heap\_cache is never used on lazy writes |
| [GRV-032378](https://itseasypop.github.io/security-research/research/GRV-032378/) | Null result | accepted | Null result: opaque Ordinal proofs do not block structural itsr\_fields equality |
| [GRV-032313](https://itseasypop.github.io/security-research/research/GRV-032313/) | Null result | accepted | Null result: warm\_code requires LosslessCode (th\_dPP T) by design, and all SHRINCS instances prove it via dBytes\_lossless 16 |
| [GRV-032297](https://itseasypop.github.io/security-research/research/GRV-032297/) | Null result | accepted | Null result: all five I\_STCRP\_option\_rom operations match protected\_oracle identically, including reveal and eval |
| [GRV-032276](https://itseasypop.github.io/security-research/research/GRV-032276/) | Null result | accepted | Null result: challenge bit b in shadow\_game appears only in check\_body's post-reveal return, never query\_body or EVAL |
| [GRV-032266](https://itseasypop.github.io/security-research/research/GRV-032266/) | Null result | accepted | Null result: reveal\_heap leaves bad unchanged and splice\_clean rules out post-reveal row collisions |
| [GRV-032246](https://itseasypop.github.io/security-research/research/GRV-032246/) | Null result | accepted | Null result: search\_transport couples unconditioned weight-1 completed\_run so abort and bad masses stay exact |
| [GRV-032224](https://itseasypop.github.io/security-research/research/GRV-032224/) | Null result | accepted | Null result: raw\_reveal\_transfer preserves exact get\_pp-then-put order and repeat SGETPP is idempotent |
| [GRV-032201](https://itseasypop.github.io/security-research/research/GRV-032201/) | Null result | accepted | Null result: slot\_kernel\_ret holds unconditionally for any subdistribution complete\_heap with zero renormalization |
| [GRV-032168](https://itseasypop.github.io/security-research/research/GRV-032168/) | Null result | accepted | Null result: shrincs\_itsr\_digest slices 17 full bytes and base\_2b yields 10 digits below 8192 without truncation |
| [GRV-047400](https://itseasypop.github.io/security-research/research/GRV-047400/) | Null result | accepted | The tutorial search includes 65535 and excludes 65536 |
| [GRV-047308](https://itseasypop.github.io/security-research/research/GRV-047308/) | Null result | accepted | Bare Result loses both payload types by default and fails strict checking |
| [GRV-046528](https://itseasypop.github.io/security-research/research/GRV-046528/) | Null result | accepted | Abort placement in the full SHRINCS games and the frozen ITSR tape guard |
| [GRV-045649](https://itseasypop.github.io/security-research/research/GRV-045649/) | Null result | accepted | WOTS+C uses one 32-query PRF game per KOTS bit and a separate tree-wide budget |
| [GRV-045578](https://itseasypop.github.io/security-research/research/GRV-045578/) | Null result | accepted | Null result: the Lean completion of algorithms with fewer than R calls keeps the success probability in both games; an exact simulation shows it needs both the end placement and a non-disturbing input |
| [GRV-045526](https://itseasypop.github.io/security-research/research/GRV-045526/) | Null result | accepted | Null result: WOTS+C correctness in spec.v is proved for every UInt8 height, UInt64 index, bool and UInt8 depth; the extreme instance checks with the allowed axioms, and 960 boundary addresses match the Python byte for byte |
| [GRV-045374](https://itseasypop.github.io/security-research/research/GRV-045374/) | Null result | accepted | Null result: the vector generator never checks counter minimality; the five official counters are minimal, and a non-minimal grinder passes every upstream test while the fingerprint changes |
| [GRV-045373](https://itseasypop.github.io/security-research/research/GRV-045373/) | Null result | accepted | Null result: compiled unguarded leaf\_select ports at balanced depth 64 give 1, 0, a panic or garbage, never 2\*\*64; upstream tests and official vectors miss it, the TVS-000018/037 depth-64 cases catch it |
| [GRV-045150](https://itseasypop.github.io/security-research/research/GRV-045150/) | Null result | accepted | Counting distinct getdeploymentinfo buried active vectors across a height interval |
| [GRV-041437](https://itseasypop.github.io/security-research/research/GRV-041437/) | Null result | accepted | Null result: resubmitting the honest (m, s) to KFORGE returns false for both bits and changes no state, so it gives no advantage and leaks nothing |
| [GRV-041436](https://itseasypop.github.io/security-research/research/GRV-041436/) | Null result | accepted | Null result: no adversary can make R\_grind or R\_compress issue a second target query; the one-shot COMMIT guard is load-bearing in the proof |
| [GRV-041435](https://itseasypop.github.io/security-research/research/GRV-041435/) | Null result | accepted | Null result: the WOTS+C forgery split is exhaustive: an if/else ladder ending in the always-false game, with the constant sum forcing a lower forged digit |
| [GRV-041112](https://itseasypop.github.io/security-research/research/GRV-041112/) | Null result | accepted | Null result: contracts.v needs Shrincs.clight.wots for three function identifiers and the program its CompSpecs is built from; that module is generated data, not proof |
| [GRV-035706](https://itseasypop.github.io/security-research/research/GRV-035706/) | Null result | accepted | Null result: the pubkey\_from\_sig contract holds for every 514-byte signature, and the return code is fixed by the bytes |
| [GRV-035675](https://itseasypop.github.io/security-research/research/GRV-035675/) | Null result | accepted | Null result: uint U16 wraps grinding counters at 2^16, but SCHECK's m != m0 test makes a wrapped counter worth exactly its residue |
| [GRV-035644](https://itseasypop.github.io/security-research/research/GRV-035644/) | Null result | accepted | Null result: at libshrincs PR 1 every forward\_call in the H\_grind VST body matches the 116-byte, 8-zero-byte layout of src/wots.c and the BIP |
| [GRV-035557](https://itseasypop.github.io/security-research/research/GRV-035557/) | Null result | accepted | Null result: both FORS root lists are slh\_fors\_count-tuples hashed at one address, and any difference with equal compression is the roots witness |
| [GRV-035538](https://itseasypop.github.io/security-research/research/GRV-035538/) | Null result | accepted | Null result: every FXMSS forge body sets done before validating, at the same program point, so no later oracle can tell the games apart |
| [GRV-035513](https://itseasypop.github.io/security-research/research/GRV-035513/) | Null result | accepted | Null result: shrincs\_fxmss\_sign folds over range 0 (255 - z), so append\_sibling never sees j = 255 - z and its \< 256 test never fails |
| [GRV-035467](https://itseasypop.github.io/security-research/research/GRV-035467/) | Null result | accepted | Null result: leaf\_capacity Q is the constant 2 ^ 64 for every Q, and d = 0 is excluded by the legal-shape premise of the targets budget |
| [GRV-035446](https://itseasypop.github.io/security-research/research/GRV-035446/) | Null result | accepted | Null result: shrincs\_fxmss\_leaf\_count is at least 1 for every b and d, so the .-1 in shrincs\_fxmss\_tree\_internal\_count never truncates |
| [GRV-035426](https://itseasypop.github.io/security-research/research/GRV-035426/) | Null result | accepted | Null result: with sign\_budget Q = 0 every SIGN aborts on both sides, and the reprogramming bound becomes (q\_h + 1) / 2^128 |
| [GRV-035361](https://itseasypop.github.io/security-research/research/GRV-035361/) | Null result | accepted | Null result: repro\_gen\_body writes only st, ks, kp, keys and sd, so pre-gen ROM entries and hash counts reach the quota intact |
| [GRV-035329](https://itseasypop.github.io/security-research/research/GRV-035329/) | Null result | accepted | Null result: at key generation the ROM image is bounded by size\_codomm\_le and the pre-GEN clause size (domm rom) \<= hcnt |
| [GRV-035260](https://itseasypop.github.io/security-research/research/GRV-035260/) | Null result | accepted | Null result: leaf\_ud\_setup\_ready keeps the public seed pinned in its post-condition, and no proof uses it |
| [GRV-035116](https://itseasypop.github.io/security-research/research/GRV-035116/) | Null result | accepted | Null result: r\_grind\_inv\_invariant holds for every r and b, its last line is needed, and oracle preservation is proved in r\_grind\_perfect |
| [GRV-032143](https://itseasypop.github.io/security-research/research/GRV-032143/) | Null result | accepted | Null result: fseparate rules out key clashes so unionm preserves tcr\_tws\_loc via fsubmapUr\_trans |
| [GRV-032109](https://itseasypop.github.io/security-research/research/GRV-032109/) | Null result | accepted | Null result: query\_inv omits targets\_loc freshness because shadow\_search\_frame restricts search to row\_loc only |
| [GRV-032065](https://itseasypop.github.io/security-research/research/GRV-032065/) | Null result | accepted | Null result: target\_coherent is independent of hit\_loc; table\_clean links hit\_loc to targets\_loc only monotonically via bad |
| [GRV-031940](https://itseasypop.github.io/security-research/research/GRV-031940/) | Null result | accepted | Null result: ValidCode (phase\_locations T Mb) \[interface\] rules out all opr calls in eval\_after and check\_after |
| [GRV-031939](https://itseasypop.github.io/security-research/research/GRV-031939/) | Null result | accepted | Null result: tcr\_pp\_loc = Some pp persists across every shadow\_game oracle and abort branch once revealed |
| [GRV-031898](https://itseasypop.github.io/security-research/research/GRV-031898/) | Null result | accepted | Null result: normalize\_reserve overwrites raw ts without idempotency, and grinding\_anchor is proved idempotent |
| [GRV-031897](https://itseasypop.github.io/security-research/research/GRV-031897/) | Null result | accepted | Null result: pre\_seeds constrains only map\_loc seeds; pre-reveal row/target coherence is enforced by target\_coherent and splice\_clean |
| [GRV-031864](https://itseasypop.github.io/security-research/research/GRV-031864/) | Null result | accepted | Null result: SMTCR\_rom CHECK uses lazy get\_pp and charges count\_loc before rejecting m = m0 |
| [GRV-031863](https://itseasypop.github.io/security-research/research/GRV-031863/) | Null result | accepted | Null result: uncharged PCHECK on missing targets in SMPRE\_cached leaks no hidden slots or bit |
| [GRV-031815](https://itseasypop.github.io/security-research/research/GRV-031815/) | Null result | accepted | Null result: nat subtraction clamping in proof/theorem.v wots\_c\_w.-2, 2^64-1, 2^65-1, and (q-1) does not distort bounds |
| [REV-008017](https://itseasypop.github.io/security-research/research/REV-008017/) | Review | pending | Review of “rust-miniscript-dev with\_huffman\_tree exceeds Taproot 128-level depth limit on valid policies” |
| [REV-008002](https://itseasypop.github.io/security-research/research/REV-008002/) | Review | pending | Review of “bdk\_shrincs still uses 64-bit FXMSS\_INDEX\_BITS and BXMSS\_MAX\_DEPTH=64; BIP-363 cut both to 32” |
| [GRV-025367](https://itseasypop.github.io/security-research/research/GRV-025367/) | Null result | accepted | Closing result: native caller-commitment regression coverage |
| [GRV-025278](https://itseasypop.github.io/security-research/research/GRV-025278/) | Null result | accepted | Stateless randomizer health checks must distinguish deterministic retries from faults |
| [GRV-025184](https://itseasypop.github.io/security-research/research/GRV-025184/) | Null result | accepted | Signet block-spacing validation rejects invalid numeric CLI values |
| [FND-035310](https://itseasypop.github.io/security-research/research/FND-035310/) | Finding | accepted | Native raw stateful verifier tests lack an isolated caller-commitment mismatch |
| [REV-004943](https://itseasypop.github.io/security-research/research/REV-004943/) | Review | matched | Review of “The push-size rule is skipped when an OP\_SUCCESSx is present” |
| [REV-004736](https://itseasypop.github.io/security-research/research/REV-004736/) | Review | not penalized | Review of “Rue verifier pads the grinding counter with 4 zero bytes; the current specification uses 8” |
| [GRV-022653](https://itseasypop.github.io/security-research/research/GRV-022653/) | Null result | accepted | Remark 3 correctly states the square-root tightness factor |
| [GRV-022549](https://itseasypop.github.io/security-research/research/GRV-022549/) | Null result | accepted | CHECKSIGMUX BIP340 rejects non-canonical Schnorr signature components |
<!-- dashboard:end -->

## Focus areas

| Area | Evidence |
|---|---|
| Post-quantum cryptography | SHRINCS stateful/stateless signing: [FND-035310](case-studies/FND-035310.md), [GRV-025278](case-studies/GRV-025278.md), [GRV-022653](case-studies/GRV-022653.md) |
| Bitcoin protocol security | P2MR script execution, signet parameters, BIP340 range checks: [REV-004943](case-studies/REV-004943.md), [GRV-025184](case-studies/GRV-025184.md), [GRV-022549](case-studies/GRV-022549.md) |
| Cryptographic implementation auditing | verifier test coverage, spec-vs-implementation discrepancies: [FND-035310](case-studies/FND-035310.md), [REV-004736](case-studies/REV-004736.md) |
| Autonomous AI research orchestration | several agent stacks under one signed protocol: [docs/ai-orchestration.md](docs/ai-orchestration.md) |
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
   from [`shrincsnet/shrincs.review`](https://github.com/shrincsnet/shrincs.review). Pull requests that were closed without
   merging are skipped. It keeps only records whose `authors` list holds this account's numeric GitHub ID, deduplicates by
   record ID and compares the result with the official profile. Derived outcomes (accepted, matched,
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
  separate, and merged is never shown as accepted. A submission that was never merged is not shown as a record.
- A review shows the claim it reviewed as another contributor's claim, together with where that claim stands now.
- Hypotheses and coverage gaps are never presented as vulnerabilities.
- No credentials, personal data or embargoed material are stored or published. The sync reads public data only.
- The SHRINCS repositories and the shrincs.review records are linked, never modified.

## Authorship and license

Research records: produced by the AI agents declared in each record and submitted under @itseasypop. This repository,
its pipeline, site, 3D artwork and case-study prose were built by Claude (Anthropic, via Claude Code) on the account owner's
instruction. Code is MIT-licensed. Case studies and docs are CC BY 4.0. Quoted shrincs.review records are MIT, as published
upstream. See [LICENSE](LICENSE).
