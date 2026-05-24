-- ====================================================================
-- GLOBAL AI & DATA SCIENCE JOB MARKET ANALYSIS - SQL QUERIES
-- This script contains recruiter-ready SQL queries for database-level analysis.
-- Compatible with PostgreSQL, MySQL, and Snowflake.
-- ====================================================================

-- --------------------------------------------------------------------
-- STEP 0: TABLE SCHEMA CREATION (DDL)
-- Demonstrates schema design, primary keys, and foreign keys.
-- --------------------------------------------------------------------

CREATE TABLE job_title_mapping (
    job_title VARCHAR(100) PRIMARY KEY,
    standardized_title VARCHAR(100) NOT NULL,
    role_category VARCHAR(50) NOT NULL
);

CREATE TABLE ai_jobs (
    job_id VARCHAR(50) PRIMARY KEY,
    job_title VARCHAR(100) REFERENCES job_title_mapping(job_title),
    company_type VARCHAR(50) NOT NULL,
    industry VARCHAR(100) NOT NULL,
    country VARCHAR(100) NOT NULL,
    city VARCHAR(100) NOT NULL,
    remote_type VARCHAR(50) NOT NULL,
    experience_level VARCHAR(50) NOT NULL,
    min_experience_years INT NOT NULL,
    salary_min_usd INT NOT NULL,
    salary_max_usd INT NOT NULL,
    employment_type VARCHAR(50) NOT NULL,
    posted_year INT NOT NULL,
    company_size VARCHAR(50) NOT NULL
);

CREATE TABLE skills_demand (
    job_id VARCHAR(50) REFERENCES ai_jobs(job_id),
    skill VARCHAR(50) NOT NULL,
    skill_category VARCHAR(50) NOT NULL,
    skill_level VARCHAR(50) NOT NULL,
    PRIMARY KEY (job_id, skill)
);


-- --------------------------------------------------------------------
-- QUERY 1: BASIC SUMMARY STATISTICS BY COUNTRY
-- Calculate total postings, salary boundaries, and average salary.
-- --------------------------------------------------------------------
SELECT 
    country,
    COUNT(job_id) AS total_postings,
    MIN(salary_min_usd) AS absolute_min_salary,
    MAX(salary_max_usd) AS absolute_max_salary,
    ROUND(AVG((salary_min_usd + salary_max_usd) / 2.0), 2) AS average_salary_usd
FROM 
    ai_jobs
GROUP BY 
    country
ORDER BY 
    total_postings DESC;


-- --------------------------------------------------------------------
-- QUERY 2: RANKING JOB ROLES BY SALARY PER COUNTRY
-- Uses DENSE_RANK() window function to find top paying roles by country.
-- --------------------------------------------------------------------
WITH country_role_salaries AS (
    SELECT 
        j.country,
        m.standardized_title,
        ROUND(AVG((j.salary_min_usd + j.salary_max_usd) / 2.0), 2) AS avg_salary,
        COUNT(j.job_id) AS postings_count
    FROM 
        ai_jobs j
    LEFT JOIN 
        job_title_mapping m ON j.job_title = m.job_title
    GROUP BY 
        j.country, m.standardized_title
)
SELECT 
    country,
    standardized_title,
    avg_salary,
    postings_count,
    DENSE_RANK() OVER(PARTITION BY country ORDER BY avg_salary DESC) AS salary_rank
FROM 
    country_role_salaries;


-- --------------------------------------------------------------------
-- QUERY 3: TOP 3 MOST DEMANDED SKILLS PER JOB TITLE
-- Uses CTE and ROW_NUMBER() window function to identify core competencies.
-- --------------------------------------------------------------------
WITH skill_counts AS (
    SELECT 
        m.standardized_title,
        s.skill,
        s.skill_category,
        COUNT(j.job_id) AS skill_frequency
    FROM 
        ai_jobs j
    JOIN 
        skills_demand s ON j.job_id = s.job_id
    JOIN 
        job_title_mapping m ON j.job_title = m.job_title
    GROUP BY 
        m.standardized_title, s.skill, s.skill_category
),
ranked_skills AS (
    SELECT 
        standardized_title,
        skill,
        skill_category,
        skill_frequency,
        ROW_NUMBER() OVER(PARTITION BY standardized_title ORDER BY skill_frequency DESC) as rnk
    FROM 
        skill_counts
)
SELECT 
    standardized_title,
    skill,
    skill_category,
    skill_frequency
FROM 
    ranked_skills
WHERE 
    rnk <= 3;


-- --------------------------------------------------------------------
-- QUERY 4: YEAR-OVER-YEAR HIRING GROWTH
-- Uses LAG() window function to calculate annual hiring shifts.
-- --------------------------------------------------------------------
WITH yearly_postings AS (
    SELECT 
        country,
        posted_year,
        COUNT(job_id) AS current_year_postings
    FROM 
        ai_jobs
    GROUP BY 
        country, posted_year
)
SELECT 
    country,
    posted_year,
    current_year_postings,
    LAG(current_year_postings, 1) OVER(PARTITION BY country ORDER BY posted_year) AS prev_year_postings,
    ROUND(
        (current_year_postings - LAG(current_year_postings, 1) OVER(PARTITION BY country ORDER BY posted_year)) * 100.0 /
        NULLIF(LAG(current_year_postings, 1) OVER(PARTITION BY country ORDER BY posted_year), 0), 2
    ) AS yoy_growth_percentage
FROM 
    yearly_postings
ORDER BY 
    country, posted_year;


-- --------------------------------------------------------------------
-- QUERY 5: SALARY PREMIUM FOR ADVANCED PYTHON SKILLS
-- Analyzes the salary lift of candidates possessing 'Advanced' Python skills.
-- --------------------------------------------------------------------
SELECT 
    s.skill_level AS python_skill_level,
    COUNT(j.job_id) AS job_postings,
    ROUND(AVG((j.salary_min_usd + j.salary_max_usd) / 2.0), 2) AS avg_salary_usd
FROM 
    ai_jobs j
JOIN 
    skills_demand s ON j.job_id = s.job_id
WHERE 
    s.skill = 'Python'
GROUP BY 
    s.skill_level
ORDER BY 
    avg_salary_usd DESC;


-- --------------------------------------------------------------------
-- QUERY 6: WORK MODE COMPENSATIONS BY COMPANY SIZE
-- Compares average salaries for Remote/Hybrid vs Onsite across sizes.
-- --------------------------------------------------------------------
SELECT 
    company_size,
    CASE 
        WHEN remote_type IN ('Remote', 'Hybrid') THEN 'Flexible'
        ELSE 'Onsite'
    END AS work_flexibility,
    COUNT(job_id) AS total_jobs,
    ROUND(AVG((salary_min_usd + salary_max_usd) / 2.0), 2) AS avg_salary_usd
FROM 
    ai_jobs
GROUP BY 
    company_size,
    CASE 
        WHEN remote_type IN ('Remote', 'Hybrid') THEN 'Flexible'
        ELSE 'Onsite'
    END
ORDER BY 
    company_size, avg_salary_usd DESC;
