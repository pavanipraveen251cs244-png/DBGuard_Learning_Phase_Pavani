import threading
import time

class data_item:
    def __init__(self,table_lock):
        self.mode='U'
        self.owners_list=[]
        self.wait_queue_list=[]
        self.cond=threading.Condition(table_lock)
    
class Lock_Manager:

    def __init__(self):
        self.lock_states={}
        self.table_lock=threading.RLock()

    def can_grant(self,mode,item):
        if item.mode=='U' or (item.mode=='S' and mode=='S'):
            return True
        if mode=='X' and item.mode=='U':
            return True
        return False

    def acquire_lock(self,txn_id,item,mode):
        with self.table_lock:
            if(item not in self.lock_states):
                dataItem=data_item(self.table_lock)
                self.lock_states[item]=dataItem
            
            lock_entry=self.lock_states[item]

            if txn_id in lock_entry.owners_list:
                if lock_entry.mode==mode or lock_entry.mode=='X':
                    return True
         
            while not self.can_grant(mode,lock_entry):
                if(txn_id not in lock_entry.wait_queue_list):
                    lock_entry.wait_queue_list.append(txn_id)  

                notified=lock_entry.cond.wait(timeout=1.5)

                if not notified:
                        if txn_id in lock_entry.wait_queue_list:
                            lock_entry.wait_queue_list.remove(txn_id)
                        self.release_all_locks(txn_id)
                        print("Deadlock detected")
                        return False

            if txn_id in lock_entry.wait_queue_list:
                lock_entry.wait_queue_list.remove(txn_id)
            lock_entry.mode=mode
            lock_entry.owners_list.append(txn_id)
            return True

    def release_all_locks(self,txn_id):
        with self.table_lock:
            for item in self.lock_states.values():
                if txn_id in item.owners_list:
                    item.owners_list.remove(txn_id)
                    if len(item.owners_list)==0:
                            item.mode='U'
                            if len(item.wait_queue_list) > 0:
                                 item.cond.notify()


lm=Lock_Manager()

def txn1():
    if lm.acquire_lock(1,'a','S'):
        print("Transaction 1 acquired S on a")
        time.sleep(1)
        lm.release_all_locks(1)

def txn2():
    if lm.acquire_lock(2,'a','X'):
        print("Transaction 2 acquired S on a")
        time.sleep(1)
        lm.release_all_locks(2)

def txn3():
    if lm.acquire_lock(3,'a','S'):
        print("Tranaction 3 acquired S on a")
        time.sleep(1)
        lm.release_all_locks(3)

def txn4():
    if lm.acquire_lock(4,'a','S'):
        print("Transaction 4 acquired on a")
        time.sleep(2)
        lm.release_all_locks(4)

t1=threading.Thread(target=txn1)
t2=threading.Thread(target=txn2)
t3=threading.Thread(target=txn3)
t4=threading.Thread(target=txn4)

t1.start()
t2.start()
t3.start()
t4.start()
t1.join()
t2.join()
t3.join()
t4.join()
