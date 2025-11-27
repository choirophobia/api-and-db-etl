-- Create source table
CREATE TABLE employee_salary (
  user_id INT PRIMARY KEY,
  salary INT,
  bonus INT,
  updated_at TIMESTAMP
);

-- Insert 100 sample records
INSERT INTO employee_salary (user_id, salary, bonus, updated_at)
SELECT 
  generate_series(1, 100),
  floor(random() * 3000000) + 5000000,
  floor(random() * 300000),
  NOW();
