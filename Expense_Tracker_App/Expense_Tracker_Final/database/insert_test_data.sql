USE `expense_tracking`;

-- 1. Insert parent data into categories first
INSERT INTO `categories` (`category_name`) VALUES
('Groceries'),
('Dining Out'),
('Transportation'),
('Utilities'),
('Entertainment');

INSERT INTO `expenses` (`transaction_date`, `transaction_time`, `transaction_amount`, `category_id`) VALUES
('2026-12-01', '09:15:00', 84.50, 1),  -- Groceries
('2026-12-02', '12:30:00', 18.75, 2),  -- Dining Out
('2026-12-03', '17:45:00', 42.00, 3),  -- Transportation
('2026-12-05', '10:00:00', 125.00, 4), -- Utilities
('2026-12-07', '20:10:00', 32.99, 5),  -- Entertainment
('2026-12-08', '18:20:00', 56.10, 1);  -- Groceries


SELECT 
    e.transaction_id,
    e.transaction_date,
    e.transaction_time,
    e.transaction_amount,
    c.category_name
FROM `expenses` e
JOIN `categories` c ON e.category_id = c.category_id;