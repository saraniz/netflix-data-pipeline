
-- 1. Count total movies and TV shows

SELECT
    type,
    COUNT(*) AS total
FROM netflix_titles
GROUP BY type
ORDER BY total DESC;


-- 2. Find the top 10 most popular genres

SELECT
    TRIM(genre) AS genre,
    COUNT(*) AS total
FROM netflix_titles,
UNNEST(STRING_TO_ARRAY(listed_in, ',')) AS genre
GROUP BY TRIM(genre)
ORDER BY total DESC
LIMIT 10;


-- 3. Find the top 10 years with the most content releases

SELECT
    release_year,
    COUNT(*) AS total
FROM netflix_titles
GROUP BY release_year
ORDER BY total DESC
LIMIT 10;


-- 4. Find the top 10 countries producing Netflix content

SELECT
    TRIM(country_name) AS country,
    COUNT(*) AS total
FROM netflix_titles,
UNNEST(STRING_TO_ARRAY(country, ',')) AS country_name
WHERE country IS NOT NULL
GROUP BY TRIM(country_name)
ORDER BY total DESC
LIMIT 10;


-- 5. Find the distribution of content ratings

SELECT
    rating,
    COUNT(*) AS total
FROM netflix_titles
GROUP BY rating
ORDER BY total DESC;


-- 6. Find the top 10 directors with the most titles

SELECT
    TRIM(director_name) AS director,
    COUNT(*) AS total
FROM netflix_titles,
UNNEST(STRING_TO_ARRAY(director, ',')) AS director_name
WHERE director IS NOT NULL
GROUP BY TRIM(director_name)
ORDER BY total DESC
LIMIT 10;


-- 7. Calculate the average release year by content type

SELECT
    type,
    ROUND(AVG(release_year), 2) AS average_release_year
FROM netflix_titles
GROUP BY type;


-- 8. Find the 10 most recently added Netflix titles

SELECT
    title,
    type,
    date_added
FROM netflix_titles
WHERE date_added IS NOT NULL
ORDER BY date_added DESC
LIMIT 10;


-- 9. Find the total number of records in the table

SELECT
    COUNT(*) AS total_records
FROM netflix_titles;


-- 10. Find the number of missing values in important columns

SELECT
    COUNT(*) FILTER (WHERE director IS NULL) AS missing_directors,
    COUNT(*) FILTER (WHERE country IS NULL) AS missing_countries,
    COUNT(*) FILTER (WHERE rating IS NULL) AS missing_ratings,
    COUNT(*) FILTER (WHERE date_added IS NULL) AS missing_dates
FROM netflix_titles;


-- 11. Compare movies and TV shows by release year

SELECT
    release_year,
    COUNT(*) FILTER (WHERE type = 'Movie') AS total_movies,
    COUNT(*) FILTER (WHERE type = 'TV Show') AS total_tv_shows
FROM netflix_titles
GROUP BY release_year
ORDER BY release_year DESC;


-- 12. Find movies longer than 120 minutes

SELECT
    title,
    duration
FROM netflix_titles
WHERE type = 'Movie'
  AND duration ~ '^[0-9]+ min$'
  AND CAST(SPLIT_PART(duration, ' ', 1) AS INTEGER) > 120
ORDER BY CAST(SPLIT_PART(duration, ' ', 1) AS INTEGER) DESC
LIMIT 10;
