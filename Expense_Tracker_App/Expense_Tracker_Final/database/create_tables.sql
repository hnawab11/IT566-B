USE `expense_tracking`;

DROP TABLE IF EXISTS `expenses`;
DROP TABLE IF EXISTS `categories`;

CREATE TABLE IF NOT EXISTS `expenses` (
    `transaction_id` int(11) PRIMARY KEY AUTO_INCREMENT,
    `transaction_date` date NOT NULL,
    `transaction_time` time NOT NULL,
    `transaction_amount` decimal(10,2) NOT NULL,
    `category_id` int(11) NOT NULL
    
);


CREATE TABLE IF NOT EXISTS `categories` (
    `category_id` int(11) PRIMARY KEY AUTO_INCREMENT,
    `category_name` varchar(25) NOT NULL
);


ALTER TABLE `expenses`
ADD CONSTRAINT `fk_expenses_category`
FOREIGN KEY (`category_id`) REFERENCES `categories`(`category_id`)
ON DELETE CASCADE
ON UPDATE CASCADE;
