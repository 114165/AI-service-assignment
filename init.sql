CREATE TABLE IF NOT EXISTS employees (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) UNIQUE NOT NULL,
    salary INTEGER NOT NULL,
    department VARCHAR(100) NOT NULL
);

INSERT INTO employees (name, salary, department)
VALUES
('Ali',120000,'IT'),
('Sara',90000,'HR'),
('Ahmed',100000,'Finance')
ON CONFLICT (name) DO NOTHING;