-- Keep a log of any SQL queries you execute as you solve the mystery.

-- Information available:
-- Date: 28/07/2021
-- Place: Humphrey Street

-- I start by looking for the description of crime scene reports
-- that matches the date and the location of the crime.

SELECT description FROM crime_scene_reports
WHERE day = 28 AND month = 7 AND year = 2021 AND street = 'Humphrey Street';

-- I get these description:
-- Theft of the CS50 duck took place at 10:15am at the Humphrey Street bakery.
-- Interviews were conducted today with three witnesses
-- who were present at the time – each of their interview transcripts mentions the bakery.

-- Based on this, I am going to search the interviews that mention the bakery
-- and the names of the witnesses that were present at the time of the crime.
SELECT name, transcript FROM interviews
WHERE day = 28 AND month = 7 AND year = 2021
AND transcript LIKE '%bakery%';

-- I get these realted transcripts:
/*
| Ruth    | Sometime within ten minutes of the theft,
I saw the thief get into a car in the bakery parking lot and drive away.
If you have security footage from the bakery parking lot,
you might want to look for cars that left the parking lot in that time frame.
                                                       |
| Eugene  | I don't know the thief's name, but it was someone I recognized.
Earlier this morning, before I arrived at Emma's bakery,
I was walking by the ATM on Leggett Street and saw the thief there withdrawing some money.
                                                                                               |
| Raymond | As the thief was leaving the bakery,
they called someone who talked to them for less than a minute. In the call,
I heard the thief say that they were planning
to take the earliest flight out of Fiftyville tomorrow.
The thief then asked the person on the other end of the phone
to purchase the flight ticket. |

| Emma    | I'm the bakery owner, and someone came in,
suspiciously whispering into a phone for about half an hour.
hey never bought anything.                                                                                                                                                                                |
*/

-- From the description I know that theft was at 10:15am and
-- bases on Ruth's transcript, it last 10 minutes.
-- So, I am going to check the bakery_security_logs
-- to see the cars that exited the parking lot at that time .
SELECT name, hour, minute FROM people
JOIN bakery_security_logs ON bakery_security_logs.license_plate = people.license_plate
WHERE day = 28 AND month = 7 AND year = 2021 AND activity = 'exit'
AND hour = 10 AND minute >= 15 AND minute <= 25;
/*
+---------+------+--------+
|  name   | hour | minute |
+---------+------+--------+
| Vanessa | 10   | 16     |
| Bruce   | 10   | 18     |
| Barry   | 10   | 18     |
| Luca    | 10   | 19     |
| Sofia   | 10   | 20     |
| Iman    | 10   | 21     |
| Diana   | 10   | 23     |
| Kelsey  | 10   | 23     |
+---------+------+--------+ */

-- So, in the lists above we have the suspects until now.

-- Based on Eugene's transcript I am going to search the atm transactions:
SELECT name, transaction_type FROM people
JOIN bank_accounts ON person_id = people.id
JOIN atm_transactions ON atm_transactions.account_number = bank_accounts.account_number
WHERE day = 28 AND month = 7 AND year = 2021
AND atm_location = 'Leggett Street';

/*
+---------+------------------+
|  name   | transaction_type |
+---------+------------------+
| Bruce   | withdraw         |
| Kaelyn  | deposit          |
| Diana   | withdraw         |
| Brooke  | withdraw         |
| Kenny   | withdraw         |
| Iman    | withdraw         |
| Luca    | withdraw         |
| Taylor  | withdraw         |
| Benista | withdraw         |
+---------+------------------+ */

-- Comparing this list with the previous, we can filter and identify the suspects
-- that are in both:
-- Bruce, Luca, Iman and Diana.

-- Now based on Raymond's transcript, lets check the first flight of
-- the following day 29/07/2021 and get the names of the passengers:
SELECT name FROM people
JOIN passengers ON passengers.passport_number = people.passport_number
WHERE flight_id = (SELECT id FROM flights
WHERE day = 29 AND month = 7 AND year = 2021
ORDER BY hour, minute
LIMIT 1);

/*
+--------+
|  name  |
+--------+
| Doris  |
| Sofia  |
| Bruce  |
| Edward |
| Kelsey |
| Taylor |
| Kenny  |
| Luca   |
+--------+
*/

-- Comparing this new list with the previous results,
-- the suspects are now reduced to Bruce and Luca.
-- So, based on Raymond's comments, I am going to search the phone calls
-- to get its duration and the caller
-- at the time of the crime.
SELECT name, duration FROM people
JOIN phone_calls ON  phone_calls.caller = people.phone_number
WHERE day = 28 AND month = 7 AND year = 2021 AND duration < 60;

/*
+---------+----------+
|  name   | duration |
+---------+----------+
| Sofia   | 51       |
| Kelsey  | 36       |
| Bruce   | 45       |
| Kelsey  | 50       |
| Taylor  | 43       |
| Diana   | 49       |
| Carina  | 38       |
| Kenny   | 55       |
| Benista | 54       |
+---------+----------+
*/

-- After comparing with the previous results, I conclude the thief is Bruce.
-- because he is the only one of the suspects that made the call.
-- Now we look for the place he travel in the earliest flight of 29/07/2021
-- based on Ray's transcript:

SELECT name, city, hour, minute FROM airports
JOIN flights ON destination_airport_id = airports.id
JOIN passengers ON passengers.passport_number = people.passport_number
JOIN people ON people.passport_number = passengers.passport_number
WHERE day = 29 AND month = 7 AND year = 2021 AND name = 'Bruce'
ORDER BY hour, minute
LIMIT 1;

/*
+-------+---------------+------+--------+
| name  |     city      | hour | minute |
+-------+---------------+------+--------+
| Bruce | New York City | 8    | 20     |
+-------+---------------+------+--------+
*/

-- So, the thief goes to New York City.
-- Now I determine the accomplice of the thief
-- I am going to use the phone call specifically the receiver
-- based on Raymond's transcript:

SELECT name, duration FROM people
JOIN phone_calls ON  phone_calls.receiver = people.phone_number
WHERE day = 28 AND month = 7 AND year = 2021 AND duration < 60
AND phone_calls.caller = (SELECT phone_number FROM people WHERE name = 'Bruce');

/*
+-------+----------+
| name  | duration |
+-------+----------+
| Robin | 45       |
+-------+----------+
*/

-- So the accomplice is Robin.

