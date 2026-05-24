create database netflix_project;
use netflix_project;

#STEP 1 — View Dataset
SELECT * FROM netflix_titles;

#STEP 2 — Check Distinct Content Types
select DISTINCT type from netflix_titles;

#STEP 3 — Count Movies vs TV Shows
select type, count(*) from netflix_titles as total group by type;

#STEP 4 — Find Top 10 Countries
select show_id,country,rating from netflix_titles  order BY rating DESC limit 10;

#STEP 5 — Content Released Each Year
select release_year, count(*) from netflix_titles as total group by release_year order by release_year desc;

#STEP 6 — Most Common Ratings
SELECT rating, COUNT(*) AS total
FROM netflix_titles
GROUP BY rating
ORDER BY total DESC;

#STEP 7 — Top Genres
select listed_in, count(*) as total from netflix_titles group by listed_in order by total desc limit 10;

#STEP 8 — Movies Released After 2020
select title, release_year from netflix_titles where type='Movie' and release_year>2020;

#STEP 9 — Top Directors
select director,count(*) as total_titles from netflix_titles where director is NOT NULL GROUP BY director ORDER BY total_titles desc limit 10