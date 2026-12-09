Q1. The difference between Basic 2PL and Strict 2PL

basic 2pl allows dirty reads, Strict 2pl prevents it. Basic 2pl allows locking of a concurrent transaction to lock without it being necessory for the first transaction to commit. Thus the first transaction might abort causing dirty read and inconsistency.

Strict 2pl only allows locking of concurrent transactions on a value if the first transaction on the value commits. This compromises on the concurrency but prevents dirty read.

Q2. Why releasing locks early causes cascading rollbacks.

If a transaction unlocks before commit and then several transactions use the uncommitted value for their own transactions (dirty read) if the parent transaction fails, then to maintain consistency all subordinate transactions must also abort. Therefore, releasing locks early, or before commit is a bad idea and can cause cascading rollbacks. It is advisable to release locks after commit.