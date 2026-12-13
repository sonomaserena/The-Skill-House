# Native foundation reference implementation

A pure Python transition-checking reference for programmable hosts. It is outside the portable skill package, contains no actual tool adapters, and does not execute operations, authenticate external receipts, or provide persistence. A real host must enforce authorization and establish receipt authenticity; this module cannot prove the truth of a caller's supplied claims. All current tests use explicitly synthetic fixtures. No upstream code copied or executed. No installed plugin changes.
