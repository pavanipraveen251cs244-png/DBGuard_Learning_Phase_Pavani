TRANSACTION TABLE FOR DEADLOCK

TXN 1                           |                       TXN2

Slock('a')  
                                                      Slock('b')

XLock('b')    <--waits for 
                txn2 to finish                                          
                                                      XLock('a')    <--waits for
                                                                        txn1 to finish
commit   <--never happens
                                                      commit   <--never happens