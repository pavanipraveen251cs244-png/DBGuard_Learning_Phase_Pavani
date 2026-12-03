import sqlite3
con=sqlite3.connect("test.db",isolation_level=None)
cur=con.cursor()


def transfer_funds(con,sender,reciever,amount):
    cur=con.cursor()
    try:
        cur.execute("BEGIN")
        A=cur.execute("SELECT balance FROM accounts WHERE ID=?",(sender,)).fetchone()[0]
        B=cur.execute("SELECT balance FROM accounts WHERE ID=?",(reciever,)).fetchone()[0]
        A=A-amount
        B=B+amount
        cur.execute("UPDATE accounts SET balance=? WHERE ID=?",(A,sender))
        cur.execute("UPDATE accounts SET balance=? WHERE ID=?",(B,reciever))
        #raise Exception("crash")
        cur.execute("COMMIT")
    except Exception as err:
        cur.execute("ROLLBACK")
        print("transaction failed ",err)


def without_transaction(con,sender,reciever,amount):
    cur=con.cursor()
    try:
            A=cur.execute("SELECT balance FROM accounts WHERE ID=?",(sender,)).fetchone()[0]
            B=cur.execute("SELECT balance FROM accounts WHERE ID=?",(reciever,)).fetchone()[0]
            A=A-amount
            B=B+amount
            cur.execute("UPDATE accounts SET balance=? WHERE ID=?",(A,sender))
            cur.execute("UPDATE accounts SET balance=? WHERE ID=?",(B,reciever))
            raise Exception("crash")
    except Exception as err:
            print("transaction failed ",err)


cur.execute("DROP TABLE IF EXISTS accounts")
cur.execute("""
    CREATE TABLE accounts
    (
        ID INTEGER PRIMARY KEY,
        Balance INTEGER NOT NULL CHECK(balance>=0)
    )
""")

cur.executescript("""
    INSERT INTO accounts(ID,balance) VALUES(1,25000);
    INSERT INTO accounts(ID,balance) VALUES(2,40000);
""")

con.commit()
res=cur.execute("""
    SELECT * FROM accounts
""")
print(res.fetchall())
transfer_funds(con,1,2,5000)
# without_transaction(con,1,2,5000)
#rollback cannot be executed as no transaction is active
res=cur.execute("""
    SELECT * FROM accounts
""")
print(res.fetchall())