-- SQL Operations Examples for Lumina Store

-- ==========================================
-- 1. INSERT OPERATIONS (Adding Data)
-- ==========================================

-- Add a new User
INSERT INTO user (username, email, password, is_admin) 
VALUES ('johndoe', 'john@example.com', 'hashed_password_here', 0);

-- Add a new Review
INSERT INTO review (user_id, product_id, rating, comment) 
VALUES (1, 1, 5, 'The iPhone 15 Pro is amazing! The titanium finish feels premium.');

-- Add a Shipping Address
INSERT INTO address (user_id, street, city, state, zip_code, country, is_default)
VALUES (1, '123 Tech Lane', 'San Francisco', 'CA', '94105', 'USA', 1);


-- ==========================================
-- 2. UPDATE OPERATIONS (Modifying Data)
-- ==========================================

-- Update Product Stock after a sale
UPDATE product 
SET stock = stock - 1 
WHERE id = 1;

-- Change a user's email
UPDATE user 
SET email = 'john.new@example.com' 
WHERE username = 'johndoe';

-- Update a review rating
UPDATE review 
SET rating = 4, comment = 'Good, but battery could be better.' 
WHERE id = 1;


-- ==========================================
-- 3. SELECT OPERATIONS (Reading Data)
-- ==========================================

-- Get all products in the 'Electronics' category
SELECT * FROM product WHERE category = 'Electronics';

-- Get all reviews for a specific product with user names
SELECT u.username, r.rating, r.comment, r.created_at
FROM review r
JOIN user u ON r.user_id = u.id
WHERE r.product_id = 1;

-- Complex Join: Get full order history for a user
SELECT o.id as order_num, o.created_at, p.name as item, oi.quantity, oi.price
FROM "order" o
JOIN order_item oi ON o.id = oi.order_id
JOIN product p ON oi.product_id = p.id
WHERE o.user_id = 1;


-- ==========================================
-- 4. DELETE OPERATIONS (Removing Data)
-- ==========================================

-- Remove a specific item from a user's cart
DELETE FROM cart_item 
WHERE user_id = 1 AND product_id = 2;

-- Cancel a pending order (Note: Usually you update status instead of deleting)
DELETE FROM "order" 
WHERE id = 5 AND status = 'pending';
