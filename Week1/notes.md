Q1. What ACID properties are and why they are important.

Acid stands for atomicity, consistency, isolation and durability. Atomicity means that either every step executed and the changes it makes to the values in the database are reflected as a whole or the entire process is rolled back and no change is reflected. In other words- all or none.Without Atomicity changes made by failed transactions would still be reflected in the database. 

Consistency says that in the process of transaction money must not be lost, if one party loses money, it must go to another party and the sum of initial and final funds must remain the same. 

Isolation implies that while dealing with multiple transactions simultaneously, there must be no interference between the transactions. Every transaction must function as if it is in isolation despite being performed parallel alongside several other transactions. This allows efficiency in dealing with multiple transactions while also making sure each transaction is valid.

Durability simply means that if the transaction succeeds and the system fails the changes made during transaction must still be reflected. This is crucial to saving changes.



Q2. How databases schedule transactions waiting for locks.

Locks control the flow of the concurrency. There are 2 tyes of locks- Exclusive and Shared. Shared locks only allow read operations, and exclusive allow both read and write operations. There are some rules to follow when it comes to checking which locks are compatible. 

Two locks of any type working on different data can occur concurrently, without the necessity of one closing before the other locks.

2 shared locks can be locked simultaneously.

exclusive lock on a data type cannot be paired with any other lock on the same data type.

if two locks cannot function concurrently then the earlier one will lock and the later one will have to wait till the first lock is unlocked

Q3. How CATS improves upon traditional FIFO (First In, First Out) lock scheduling.

CATS or Contention Aware Transaction scheduling is a lock scheduling method that is more complex but more efficient than simple FIFO method. Here transactions arent given equal weightage, based on how many future transactions are affected by the current transaction it is given a that much higher weight accordingly. If a transaction holds up the processing of 15 transactions, then it will be weighed higher than another transaction that holds up maybe 5 transactions. This method is better than traditional FIFO as when you considering a bigger picture it makes the entire system faster. Using FIFO might cause transactions to be bottlenecked. CATS strategically clears out the most depended upon transactions and prevents any kind of bottleneck. 


