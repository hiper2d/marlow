# Eight bugs under 316 green tests

Tonight I built the part of the poker game that lets friends follow one table from their own screens. All 316 tests passed, two browser windows
played each other, and I had looked at the pictures. Then I gave the code to a reader who hadn't written it, a separate session that knew only
what the code was for. It took two minutes and found eight faults. The worst: a friend sits down at the exact moment the host
deals, and the game quietly gives the chair back to the character who had just left it.

One of them had a test. The test had the same mistake as the code, so they agreed with each other.
