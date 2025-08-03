-- 1. Отримати всі завдання певного користувача
SELECT * FROM tasks WHERE user_id = 1;

-- 2. Вибрати завдання за статусом 'new'
SELECT * FROM tasks WHERE status_id = (SELECT id FROM status WHERE name = 'new');

-- 3. Оновити статус конкретного завдання (id = 5) на 'in progress'
UPDATE tasks SET status_id = (SELECT id FROM status WHERE name = 'in progress') WHERE id = 5;

-- 4. Користувачі без завдань
SELECT * FROM users WHERE id NOT IN (SELECT DISTINCT user_id FROM tasks);

-- 5. Додати нове завдання для користувача id=1
INSERT INTO tasks (title, description, status_id, user_id)
VALUES ('Нова задача', 'Опис задачі', (SELECT id FROM status WHERE name = 'new'), 1);

-- 6. Отримати всі незавершені завдання
SELECT * FROM tasks WHERE status_id != (SELECT id FROM status WHERE name = 'completed');

-- 7. Видалити завдання з id=10
DELETE FROM tasks WHERE id = 10;

-- 8. Знайти користувачів з email, що містить '@example.com'
SELECT * FROM users WHERE email LIKE '%@example.com';

-- 9. Оновити ім'я користувача з id=3
UPDATE users SET fullname = 'Новое Имя' WHERE id = 3;

-- 10. Кількість завдань по статусах
SELECT s.name AS status_name, COUNT(t.id) AS tasks_count
FROM status s LEFT JOIN tasks t ON t.status_id = s.id
GROUP BY s.name;

-- 11. Завдання для користувачів з доменом '@example.com'
SELECT t.*
FROM tasks t JOIN users u ON t.user_id = u.id
WHERE u.email LIKE '%@example.com';

-- 12. Завдання без опису
SELECT * FROM tasks WHERE description IS NULL OR description = '';

-- 13. Користувачі та їхні завдання зі статусом 'in progress'
SELECT u.fullname, t.title, s.name AS status
FROM users u JOIN tasks t ON u.id = t.user_id
JOIN status s ON t.status_id = s.id
WHERE s.name = 'in progress';

-- 14. Користувачі та кількість їхніх завдань
SELECT u.fullname, COUNT(t.id) AS tasks_count
FROM users u LEFT JOIN tasks t ON u.id = t.user_id
GROUP BY u.fullname;
