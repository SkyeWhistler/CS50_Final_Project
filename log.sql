-- Keep a log of any SQL queries you execute as you solve the mystery.

1. SELECT * FROM crime_scene_reports WHERE street = "Humphrey Stre
et" AND year = 2024 AND month = 7 AND day = 28;
-- reports state that the crime occured at 10:15am, three witnesses can corroborate

2. SELECT * FROM interviews WHERE year = 2024 AND month = 7 AND day = 28;
-- From looking at the interviews conducted on the day of the crime - the theif got into a car 10 minutes after the crime in the bakery parking lot , check between (10:15 - 10:40ish)
-- someone recognised the theirf from earlier in the day at the ATM on legget street - check who withdrew money at atm
-- theif called someone as they left bakery for less then 1 minute. - information included a plan to take earliest flight tomorrow booked by person on the other end of the phone - check phone calls <60s

3. SELECT *
FROM people
WHERE license_plate IN (
    SELECT license_plate
    FROM bakery_security_logs
    WHERE activity = "exit" AND year = 2024 AND month = 7 AND day = 28 AND hour = 10 AND minute BETWEEN 15 AND 40
)
AND phone_number IN (
    SELECT caller
    FROM phone_calls
    WHERE year = 2024 AND month = 7 AND day = 28 AND duration < 60
)
AND people.id IN (
    SELECT person_id
    FROM bank_accounts
    WHERE bank_accounts.account_number IN (
        SELECT account_number
        FROM atm_transactions
        WHERE year = 2024 AND month = 7 AND day = 28 AND atm_location = "Leggett Street" AND transaction_type = "withdraw"
    )
);

-- suspect list: Taylor, Diana, Bruce

+--------+--------+----------------+-----------------+---------------+
|   id   |  name  |  phone_number  | passport_number | license_plate |
+--------+--------+----------------+-----------------+---------------+
| 449774 | Taylor | (286) 555-6063 | 1988161715      | 1106N58       |
| 514354 | Diana  | (770) 555-1861 | 3592750733      | 322W7JE       |
| 686048 | Bruce  | (367) 555-5533 | 5773159633      | 94KL13X       |
+--------+--------+----------------+-----------------+---------------+
--- check phone records for accomplice call <60s - who recieved call

SELECT *
FROM people
WHERE phone_number IN ( SELECT receiver FROM phone_calls
 WHERE year = 2024 AND month = 7 AND day = 28 AND duration < 60 AND caller IN ("(286) 555-6063", "(770) 555-1861", "(367) 555-5533")
);

-- List of suspected accomplices: James, Philip, Robin
+--------+--------+----------------+-----------------+---------------+
|   id   |  name  |  phone_number  | passport_number | license_plate |
+--------+--------+----------------+-----------------+---------------+
| 250277 | James  | (676) 555-6554 | 2438825627      | Q13SVG6       |
| 847116 | Philip | (725) 555-3243 | 3391710505      | GW362R6       |
| 864400 | Robin  | (375) 555-8161 | NULL            | 4V16VO0       |
+--------+--------+----------------+-----------------+---------------+

-- who called who?, robin has no passport number?
SELECT * FROM phone_calls
WHERE year = 2024 AND month = 7 AND day = 28 AND duration < 60
AND caller IN ("(286) 555-6063", "(770) 555-1861", "(367) 555-5533")
AND receiver IN ("(676) 555-6554", "(725) 555-3243", "(375) 555-8161");
+-----+----------------+----------------+------+-------+-----+----------+
+-----+----------------+----------------+------+-------+-----+----------+
| id  |     caller     |    receiver    | year | month | day | duration |
+-----+----------------+----------------+------+-------+-----+----------+
| 233 | (367) 555-5533 | (375) 555-8161 | 2024 | 7     | 28  | 45       |
| 254 | (286) 555-6063 | (676) 555-6554 | 2024 | 7     | 28  | 43       |
| 255 | (770) 555-1861 | (725) 555-3243 | 2024 | 7     | 28  | 49       |
+-----+----------------+----------------+------+-------+-----+----------+
-- bruce called robin
-- Taylor called james
-- diana called phillip

-- what flights leave early tomorrow? check flights leaving fiftyville airport

SELECT * FROM flights JOIN airports ON airports.id = flights.origin_airport_id
WHERE flights.year = 2024 AND flights.month = 7 AND flights.day = 29
AND flights.hour BETWEEN 00 AND 12 AND airports.city = "Fiftyville"
ORDER BY flights.hour, flights.minute;
+----+-------------------+------------------------+------+-------+-----+------+--------+----+--------------+-----------------------------+------------+
| id | origin_airport_id | destination_airport_id | year | month | day | hour | minute | id | abbreviation |          full_name          |    city    |
+----+-------------------+------------------------+------+-------+-----+------+--------+----+--------------+-----------------------------+------------+
| 36 | 8                 | 4                      | 2024 | 7     | 29  | 8    | 20     | 8  | CSF          | Fiftyville Regional Airport | Fiftyville |
| 43 | 8                 | 1                      | 2024 | 7     | 29  | 9    | 30     | 8  | CSF          | Fiftyville Regional Airport | Fiftyville |
| 23 | 8                 | 11                     | 2024 | 7     | 29  | 12   | 15     | 8  | CSF          | Fiftyville Regional Airport | Fiftyville |
+----+-------------------+------------------------+------+-------+-----+------+--------+----+--------------+-----------------------------+------------+
-- 3 flights ; 8:20am, 9:30am, 12:15pm
-- find id of desitination airport 4, 1, 11
SELECT full_name, city FROM airports WHERE id IN (1, 4, 11);
+-------------------------------------+---------------+
|              full_name              |     city      |
+-------------------------------------+---------------+
| O''Hare International Airport        | Chicago       |
| LaGuardia Airport                   | New York City |
| San Francisco International Airport | San Francisco |
+-------------------------------------+---------------+
4: new york
1: chicago
11: san fran

-- which suspect flew on these flights ?
SELECT name, passport_number FROM people WHERE people.name IN ("Bruce", "Taylor", "Diana", "James", "Philip", "Robin")
AND passport_number IN (SELECT passport_number FROM passengers
JOIN flights ON flights.id = passengers.flight_id
JOIN airports ON airports.id = flights.origin_airport_id
WHERE flights.year = 2024 AND flights.month = 7 AND flights.day = 29 AND flights.hour BETWEEN 00 AND 12 AND flights.origin_airport_id IN
(SELECT airports.id FROM airports WHERE airports.city = "Fiftyville") AND flights.destination_airport_id IN
(SELECT airports.id FROM airports WHERE airports.city IN ("New York City", "Chicago", "San Francisco")));

+--------+-----------------+
|  name  | passport_number |
+--------+-----------------+
| Taylor | 1988161715      |
| Bruce  | 5773159633      |
+--------+-----------------+
-- diana is no longer a suspect / phillip no longer a suspect

--what flight did taylor and bruce take ?
SELECT full_name, city, passport_number, flights.destination_airport_id, flights.hour, flights.minute
FROM airports J
OIN flights ON flights.origin_airport_id = airports.id
JOIN passengers ON passengers.flight_id = flights.id
WHERE flights.year = 2024 AND flights.month = 7 AND flights.day = 29 AND hour BETWEEN 00 AND 12
AND passengers.passport_number IN (SELECT passport_number FROM people WHERE people.name IN ("Bruce", "Taylor", "James", "Robin"));

+-----------------------------+------------+-----------------+------------------------+------+--------+
|          full_name          |    city    | passport_number | destination_airport_id | hour | minute |
+-----------------------------+------------+-----------------+------------------------+------+--------+
| Fiftyville Regional Airport | Fiftyville | 5773159633      | 4                      | 8    | 20     |
| Fiftyville Regional Airport | Fiftyville | 1988161715      | 4                      | 8    | 20     |
+-----------------------------+------------+-----------------+------------------------+------+--------+
-- bruce (577) took flight to new york 8:20am
-- taylor (198) took flight to new york 8:20am

-- was my initial timing for leaving the bakery parking lot too big? (10:15-10:40) // shorten by exactly 10 min and repeat all above

SELECT name
FROM people
WHERE passport_number IN (
    SELECT passport_number
    FROM passengers
    WHERE flight_id IN (
        SELECT id
        FROM flights
        WHERE origin_airport_id = (
            SELECT id
            FROM airports
            WHERE city = 'Fiftyville')
            AND destination_airport_id = (
                SELECT id
                FROM airports
                WHERE city = 'New York City'))
                AND phone_number IN (
                    SELECT caller
                    FROM phone_calls
                    WHERE year = 2024 AND month = 7 AND day = 28 AND duration < 60)
                    AND name IN (
                        SELECT name
                        FROM people WHERE id IN (
                            SELECT person_id
                            FROM bank_accounts
                            WHERE account_number IN (
                                SELECT account_number
                                FROM atm_transactions
                                WHERE year = 2024 AND month = 7 AND day = 28 AND atm_location = 'Leggett Street'
                                AND transaction_type = 'withdraw')
                                AND license_plate
                                IN (
                                    SELECT license_plate
                                    FROM bakery_security_logs
                                    WHERE year = 2024 AND month = 7 AND day = 28 AND hour = 10
                                    AND minute >= 15
                                    AND minute <= 25))));

+-------+
| name  |
+-------+
| Bruce |
+-------+
-- theif = bruce
-- accomplice = robin




