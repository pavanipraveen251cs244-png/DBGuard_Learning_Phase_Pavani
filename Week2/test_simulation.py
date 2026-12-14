import threading
import time

class data_item:
    def __init__(self,table_lock):
        self.mode='U'
        self.owners_list=[]
        self.wait_queue_list=[]
        self.cond=threading.Condition(table_lock)
class Lock_manager:
    def __init__(self):
        self.table_lock=threading.RLock()
        self.lock_states={}

    def can_grant(self,item,mode):
         if mode=='S'and  (self.lock_states[item].mode=='U' or self.lock_states[item].mode=='S'):
             return True
         if mode=='X' and (self.lock_states[item].mode=='U'):
             return True
         return False

    def acquire_lock(self,txn_id,item,mode):

        with self.table_lock:
            if item not in self.lock_states:
                self.lock_states[item]=data_item(self.table_lock)

            lock_entry=self.lock_states[item]

            if txn_id in self.lock_states[item].owners_list:
                if lock_entry.mode==mode or lock_entry.mode=='X':
                    return True

            while not self.can_grant(item,mode):
                if(txn_id not in lock_entry.wait_queue_list):
                        lock_entry.wait_queue_list.append(txn_id) 
                notified=lock_entry.cond.wait(timeout=2)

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
                        if len(item.wait_queue_list)>0:
                            item.cond.notify_all()                 



lm=Lock_manager()
#step 1
def txn1():
    if lm.acquire_lock(1,'a','S'):
        print("transaction 1 on a with S")
        time.sleep(1)

        if lm.acquire_lock(1,'b','X'):
            print("transaction 1 on b with X")
            time.sleep(1)
            lm.release_all_locks(1)

def txn2():
    if lm.acquire_lock(2,'b','S'):
        print('transaction 2 on a with S')
        time.sleep(1)
        if lm.acquire_lock(2,'a','X'):
            print('transaction 2 on b with X')
            time.sleep(1)
            lm.release_all_locks(2)


t1=threading.Thread(target=txn1)
t2=threading.Thread(target=txn2)

t1.start()
t2.start()

t1.join()
t2.join()
