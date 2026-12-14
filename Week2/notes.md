Q1. The difference between Basic 2PL and Strict 2PL

basic 2pl allows dirty reads, Strict 2pl prevents it. Basic 2pl allows locking of a concurrent transaction to lock without it being necessory for the first transaction to commit. Thus the first transaction might abort causing dirty read and inconsistency.

Strict 2pl only allows locking of concurrent transactions on a value if the first transaction on the value commits. This compromises on the concurrency but prevents dirty read.

Q2. Why releasing locks early causes cascading rollbacks.

If a transaction unlocks before commit and then several transactions use the uncommitted value for their own transactions (dirty read) if the parent transaction fails, then to maintain consistency all subordinate transactions must also abort. Therefore, releasing locks early, or before commit is a bad idea and can cause cascading rollbacks. It is advisable to release locks after commit.

Q3. How threading.Condition allows a thread to wait and be woken up by another thread.

threading condition creates a condition object, in a function, the function waits according to this condition. Whenever there is a change in the condition, upon running condition.notify_all() it wakes the threads waiting on the condition and resumes them. you can choose the number of threads to wake upon using condition.notify(n). A while loop is used in most functions to check the condition instead of an if statement. This is because the notify statement simply says that the condition's value has been flipped, not whether the condition is true or false. Hence a while condition catches this.


DEADLOCK TIMEOUT

$ python test_simulation.py
transaction 1 on a with S
transaction 2 on a with S
Deadlock detected
transaction 1 on b with X


OBSERVATION ON WRITER STARVATION
    It causes a timeout on the writer transaction, that leads to a deadlock.

    Transaction 1 acquired S on a
    Tranaction 3 acquired S on a
    Transaction 4 acquired on a
    Deadlock detected

    here transaction 2 was the writer
