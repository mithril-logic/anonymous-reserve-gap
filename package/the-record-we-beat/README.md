# The record we beat (snapshot record, not the page)

- Status source: https://arxiv.org/abs/2411.03583 (Feng and Jin). Fetched by the NOVELTY skeptic at 2026-11-30T14:20:26Z, HTTP 200, page sha256 676f48d96ba7d09d9a504c8c13fcf529b5f257b623be695149f0123fbeeec43f (the same as the scout's fetch at 2026-11-30T13:30:11Z). Submission history: v1 only (Wed, 6 Nov 2024). Per the bank, its regular interval AR/OPT in [0.3817, 0.4630] takes the 0.4630 end from JLTX.
- Record: https://arxiv.org/abs/1804.00480 (JLTX). Abstract page fetched at 2026-11-30T13:30:11Z, HTTP 200, sha256 bdc30c6ffb4d9a58427d0513a840ba58843e2ade40bac783e5ff81eac719ba17; latest version v2 (2020-01-22). The PDF v2 was fetched at 2026-11-30T13:30Z, sha256 d710d35af23348af93d84491dd159d7b726d524d2c4ac9f5dd677acbf0d38509.
- Extracted cell, Theorem 3: "a four-buyer triangular instance ... giving a ratio of 2.1596", with Tri(inf), Tri(1.8512, 0.2918), Tri(0.9700, 0.6138) and Tri(0.7231, 1.0000). The printed parameters certify at 2.1595916 (how-we-built-it/logs/calib_cert.out).
- Bank bar: 2.1600.
- Neighbouring item: the open, unmerged V3R1T4S PR #811 (5 buyers). Its stated value is 2.16310706; recomputed with the infinite-reserve limit, the value is 2.16309683. It also gives an uncertified 6-buyer float of about 2.163604. See README "Compared to".
