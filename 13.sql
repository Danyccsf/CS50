SELECT DISTINCT(name) FROM stars
JOIN people ON stars.person_id = people.id
WHERE movie_id IN
(SELECT movie_id FROM people
JOIN stars ON people.id = stars.person_id
WHERE people.name = "Kevin Bacon" AND people.birth = 1958)
AND name != "Kevin Bacon";