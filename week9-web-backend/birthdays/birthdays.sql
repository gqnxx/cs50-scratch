-- SQLite database schema for birthdays
CREATE TABLE birthdays (
    id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL, 
    name TEXT NOT NULL, 
    month INTEGER NOT NULL, 
    day INTEGER NOT NULL
);

-- Sample data
INSERT INTO birthdays (name, month, day) VALUES ('Harry', 7, 31);
INSERT INTO birthdays (name, month, day) VALUES ('Hermione', 9, 19);