-- Creates the database, the app user, the banks table and sample data.
-- $(...) values come from environment variables (sqlcmd). Safe to run more than once.

-- 1. Database: case-sensitive, accent-sensitive, UTF-8 (needs SQL Server 2019+)
IF DB_ID('$(DB_NAME)') IS NULL
    CREATE DATABASE [$(DB_NAME)] COLLATE Latin1_General_100_CS_AS_SC_UTF8;
GO

-- 2. Server login for the app
IF SUSER_ID('$(DB_APP_USER)') IS NULL
    CREATE LOGIN [$(DB_APP_USER)] WITH PASSWORD = '$(DB_APP_PASSWORD)';
GO

-- 3. Switch to our database
USE [$(DB_NAME)];
GO

-- 4. Database user for that login: can read and write rows, but not change tables
IF USER_ID('$(DB_APP_USER)') IS NULL
BEGIN
    CREATE USER [$(DB_APP_USER)] FOR LOGIN [$(DB_APP_USER)];
    ALTER ROLE db_datareader ADD MEMBER [$(DB_APP_USER)];
    ALTER ROLE db_datawriter ADD MEMBER [$(DB_APP_USER)];
END
GO

-- 5. Banks table, id generated automatically
IF OBJECT_ID('dbo.banks', 'U') IS NULL
    CREATE TABLE dbo.banks (
        id       INT IDENTITY(1,1) PRIMARY KEY,
        name     VARCHAR(100) NOT NULL,
        location VARCHAR(100) NOT NULL
    );
GO

-- 6. Sample banks, only if the table is empty
IF NOT EXISTS (SELECT 1 FROM dbo.banks)
    INSERT INTO dbo.banks (name, location) VALUES
        ('National Bank of Greece', 'Athens'),
        ('Barclays',                'London'),
        ('Deutsche Bank',           'Frankfurt'),
        ('BNP Paribas',             'Paris');
GO
