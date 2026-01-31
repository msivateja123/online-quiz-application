import sqlite3

conn = sqlite3.connect('database.db')
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT,
    option1 TEXT,
    option2 TEXT,
    option3 TEXT,
    option4 TEXT,
    correct_answer TEXT
)
""")

cur.execute("""
INSERT INTO questions (question, option1, option2, option3, option4, correct_answer)
VALUES
('What is Python?', 'Snake', 'Programming Language', 'Game', 'Car', 'Programming Language'),
('Which keyword is used to define a function in Python?', 'func', 'define', 'def', 'function', 'def'),
('Which data type is immutable in Python?', 'List', 'Set', 'Dictionary', 'Tuple', 'Tuple'),
('Which symbol is used for comments in Python?', '//', '#', '/* */', '<!-- -->', '#'),
('Which loop is used to iterate over a sequence?', 'while', 'for', 'do-while', 'repeat', 'for'),
('Which keyword is used to handle exceptions?', 'try', 'catch', 'error', 'handle', 'try'),
('What does SQL stand for?', 'Simple Query Language', 'Structured Query Language', 'Sequential Query Language', 'Standard Query Language', 'Structured Query Language'),
('Which command is used to retrieve data from a database?', 'INSERT', 'UPDATE', 'DELETE', 'SELECT', 'SELECT'),
('Which function is used to get input from user in Python?', 'scan()', 'read()', 'input()', 'get()', 'input()'),
('Which operator is used for equality check?', '=', '!=', '==', '===', '==')
""")


conn.commit()
conn.close()

print("Database and table created successfully!")
