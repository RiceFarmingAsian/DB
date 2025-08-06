-- NOTE:    All filepaths used for INSERT FROM must be adjusted to absolute filepaths.
--          As of now, we will use the filename as a stand-in. This will be adjusted 
--          when the server has been established.    


-- Load data into the PRODUCT table
BULK INSERT PRODUCT                     -- Command to read data into the PRODUCT table
FROM 'product - Sheet1.csv'             -- Absolute Filepath for csv file
WITH (                                 
    FIRSTROW = 2,                       -- Uncomment for all tables if file headers were used
    FIELDTERMINATOR = ',',              -- Change to '\tab' for all tables if tab was used
    ROWTERMINATOR = '\n',               -- Change for all tables if row terminator is different
);

-- Load data into the STOCK table
BULK INSERT STOCK
FROM 'stock - Sheet1.csv'                                 
WITH (
    FIRSTROW = 2,                      
    FIELDTERMINATOR = ',',             
    ROWTERMINATOR = '\n',              
);

-- Load data into the SALE table
BULK INSERT SALE
FROM 'sale - Sheet1.csv'                               
WITH (
    FIRSTROW = 2,                      
    FIELDTERMINATOR = ',',             
    ROWTERMINATOR = '\n',             
);

-- Load data into the PURCHASE table
BULK INSERT PURCHASE
FROM 'purchase - Sheet1.csv'                                 
WITH (
    FIRSTROW = 2,                      
    FIELDTERMINATOR = ',',             
    ROWTERMINATOR = '\n',              
);

-- Load data into the USERS table
BULK INSERT USERS
FROM 'user - Sheet1.csv'                             
WITH (
    FIRSTROW = 2,                      
    FIELDTERMINATOR = ',',             
    ROWTERMINATOR = '\n',              
);

-- Load data into the LOGS table
BULK INSERT LOGS
FROM 'logs - Sheet1.csv'                                
WITH (
    FIRSTROW = 2,                      
    FIELDTERMINATOR = ',',             
    ROWTERMINATOR = '\n',              
);

-- Load data into the RECORDS table
BULK INSERT RECORDS
FROM 'records - Sheet1.csv'                                 
WITH (
    FIRSTROW = 2,                      
    FIELDTERMINATOR = ',',             
    ROWTERMINATOR = '\n',              
);