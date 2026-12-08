# Testing

## Results

MySQL Connector logged in to MySQL 8.0.46 with the local settings. All seven tables had 15 rows. No columns allowed NULL.

The database checks found no broken links, invalid loan dates or duplicate open loans. The sample loans included four active loans, three overdue loans and eight returned loans. The main pages also opened with real data.

All eight Python tests passed. Five check IDs, dates, the author form, CSRF and deletion requests. Three check the sample tables, author changes and checkout and return. The MySQL tests also check that a second checkout of the same copy is blocked. The seed ran twice on the test database. Each table still had 15 rows.

Extra checks on the test database passed. MySQL rejected a bad foreign key, a duplicate barcode and an invalid loan date. It also blocked deleting a member with a loan. When two checkout requests ran at the same time, only one loan was saved.

The MySQL tests used a separate database named `library_management_verification_test`. The tests removed the temporary rows they created.
