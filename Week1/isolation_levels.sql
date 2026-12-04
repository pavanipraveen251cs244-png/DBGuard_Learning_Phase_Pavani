--NON REPEATED READ

--SESSION 1
BEGIN ;
SELECT * FROM INVENTORY

--SESSION 2
BEGIN ;

postgres=*# UPDATE INVENTORY
SET STOCK=STOCK-1
WHERE ID=2;

COMMIT;

--SESSION 1
SELECT * FROM INVENTORY;


OUTPUTS:
READ COMMITTED

BEFORE
 id | stock
----+-------
  3 |    20
  1 |    45
  2 |    63
(3 rows)

AFTER
 id | stock
----+-------
  3 |    20
  1 |    45
  2 |    53
(3 rows)





REPEATABLE READ
BEFORE:
 id | stock
----+-------
  3 |    20
  1 |    45
  2 |    53
(3 rows)

AFTER:
 id | stock
----+-------
  3 |    20
  1 |    45
  2 |    53
(3 rows)



---PHANTOM READ
--SESSION 1
BEGIN ;
SELECT * FROM INVENTORY

--SESSION 2
BEGIN ;

INSERT INTO INVENTORY VALUES(4,30);

COMMIT;

--SESSION 1
SELECT * FROM INVENTORY;

OUTPUTS:

READ COMMITTED

BEFORE S2 COMMIT
 id | stock
----+-------
  3 |    20
  1 |    45
  2 |    43
(3 rows)

AFTER S2 COMMIT
 id | stock
----+-------
  3 |    20
  1 |    45
  2 |    43
  4 |    30
(4 rows)


REPEATABLE READ
BEFORE S2 COMMIT
 id | stock
----+-------
  3 |    20
  1 |    45
  2 |    43
  4 |    30
(4 rows)

AFTER S2 COMMIT
 id | stock
----+-------
  3 |    20
  1 |    45
  2 |    43
  4 |    30
(4 rows)
