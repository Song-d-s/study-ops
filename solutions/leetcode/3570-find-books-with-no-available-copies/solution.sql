SELECT b.book_id, b.title, b.author, b.genre, b.publication_year, r.current_borrowers
FROM library_books b JOIN (
    SELECT book_id, COUNT(*) AS current_borrowers
    FROM borrowing_records
    WHERE return_date IS NULL
    GROUP BY book_id
) r ON b.book_id = r.book_id AND b.total_copies = r.current_borrowers
ORDER BY r.current_borrowers DESC, b.title;
