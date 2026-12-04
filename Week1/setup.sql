DROP TABLE IF EXISTS inventory;

CREATE TABLE inventory (
  item_id INT PRIMARY KEY,
  stock INT
);

INSERT INTO inventory (item_id, stock) VALUES (1, 50), (2, 65), (3, 20);

SELECT * FROM inventory;