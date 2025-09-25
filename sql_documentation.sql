create database sql_documentation;
use sql_documentation;
describe sql_doc_tb;


select invoiceQuantity from sql_doc_tb;
#1st moment (invoicequantity)
select avg(invoiceQuantity) as mean from sql_doc_tb;
#median
SELECT invoiceQuantity AS median
from (
    select invoiceQuantity, ROW_NUMBER() OVER (ORDER BY invoiceQuantity) AS row_num,
           COUNT(*) OVER () AS total_count
    FROM sql_doc_tb
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;
#mode
select invoiceQuantity as mode
from(
select invoiceQuantity, count(*) as frq from sql_doc_tb  group by invoiceQuantity order by frq desc limit 1) as sub_q;

#2nd moment
select variance(invoiceQuantity) as variance from sql_doc_tb;
#select stddev(invoiceQuantity) as standard_deviation from sql_doc_tb;

#3rd moment
-- Step 1: Set values
set @mean = (select avg(invoiceQuantity) from sql_doc_tb where invoiceQuantity is not null);
set @stddev = (select stddev(invoiceQuantity) from sql_doc_tb where invoiceQuantity is not null);
set @n = (select count(invoiceQuantity) from sql_doc_tb where invoiceQuantity is not null);
-- Step 2: Run skewness calculation
select
    round(
        (1 / (@n - 1)) * sum(pow((invoiceQuantity - @mean) / @stddev, 3)),4) as skewness
from sql_doc_tb
where invoiceQuantity is  not null;

#4th moment
select
      round(
      sum(pow(invoiceQuantity - @mean,4))/((@n-1)*pow(@stddev,4)),4)
      as kurtosis
      from sql_doc_tb where invoiceQuantity is not null;
      
      
 ##  itemgrams   
select itemgrams from sql_doc_tb;
 # 1 moment (itemGrams)
 #mean
select avg(itemgrams) as mean from sql_doc_tb;
select itemGrams from sql_doc_tb where itemgrams is not null;
#median
SELECT itemgrams AS median
from (
    select itemgrams, ROW_NUMBER() OVER (ORDER BY itemgrams) AS row_num,
           COUNT(*) OVER () AS total_count
    FROM sql_doc_tb
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;
#mode
select itemgrams as mode
from(
select itemgrams, count(*) as frq from sql_doc_tb  group by itemgrams order by frq desc limit 1) as sub_q;

#2nd moment 
#variance
select variance(itemgrams) as varince from sql_doc_tb;
#standard deviation 
select stddev(itemgrams) as stdd from sql_doc_tb;

#3rd moment
-- Step 1: Set values
set @mean = (select avg(itemgrams) from sql_doc_tb where itemgrams is not null);
set @stddev = (select stddev(itemgrams) from sql_doc_tb where itemgrams is not null);
set @n = (select count(itemgrams) from sql_doc_tb where itemgrams is not null);
-- Step 2: Run skewness calculation
select
    round(
        (1 / (@n - 1)) * sum(pow((itemgrams - @mean) / @stddev, 3)),4) as skewness
from sql_doc_tb
where itemgrams is  not null;

#4th moment
select
      round(
      sum(pow(invoiceQuantity - @mean,4))/((@n-1)*pow(@stddev,4)),4)
      as kurtosis
      from sql_doc_tb where invoiceQuantity is not null;
      
      
      
## Quantity
 select Quantity from sql_doc_tb;
 # 1 moment (Quantity)
 #mean
select avg(Quantity) as mean from sql_doc_tb;
select Quantity from sql_doc_tb where Quantity is not null;
#median
SELECT Quantity AS median
from (
    select Quantity, ROW_NUMBER() OVER (ORDER BY Quantity) AS row_num,
           COUNT(*) OVER () AS total_count
    FROM sql_doc_tb
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;
#mode
select Quantity as mode
from(
select Quantity, count(*) as frq from sql_doc_tb  group by Quantity order by frq desc limit 1) as sub_q;

#2nd moment 
#variance
select variance(Quantity) as varince from sql_doc_tb;
#standard deviation 
select stddev(Quantity) as stdd from sql_doc_tb;

#3rd moment
-- Step 1: Set values
set @mean = (select avg(Quantity) from sql_doc_tb where Quantity is not null);
set @stddev = (select stddev(Quantity) from sql_doc_tb where Quantity is not null);
set @n = (select count(Quantity) from sql_doc_tb where Quantity is not null);
-- Step 2: Run skewness calculation
select
    round(
        (1 / (@n - 1)) * sum(pow((Quantity - @mean) / @stddev, 3)),4) as skewness
from sql_doc_tb
where Quantity is  not null;

#4th moment
select
      round(
      sum(pow(Quantity - @mean,4))/((@n-1)*pow(@stddev,4)),4)
      as kurtosis
      from sql_doc_tb where Quantity is not null;
      
      
##Rate
 select Rate from sql_doc_tb;
 # 1 moment (Rate)
 #mean
select avg(Rate) as mean from sql_doc_tb;
select Rate from sql_doc_tb where Rate is not null;
#median
SELECT Rate AS median
from (
    select Rate, ROW_NUMBER() OVER (ORDER BY Rate) AS row_num,
           COUNT(*) OVER () AS total_count
    FROM sql_doc_tb
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;
#mode
select Rate as mode
from(
select Rate, count(*) as frq from sql_doc_tb  group by Rate order by frq desc limit 1) as sub_q;

#2nd moment 
#variance
select variance(Rate) as varince from sql_doc_tb;
#standard deviation 
select stddev(Rate) as stdd from sql_doc_tb;

#3rd moment
-- Step 1: Set values
set @mean = (select avg(Rate) from sql_doc_tb where Rate is not null);
set @stddev = (select stddev(Rate) from sql_doc_tb where Rate is not null);
set @n = (select count(Rate) from sql_doc_tb where Rate is not null);
-- Step 2: Run skewness calculation
select
    round(
        (1 / (@n - 1)) * sum(pow((Rate - @mean) / @stddev, 3)),4) as skewness
from sql_doc_tb
where Rate is  not null;

#4th moment
select
      round(
      sum(pow(Rate - @mean,4))/((@n-1)*pow(@stddev,4)),4)
      as kurtosis
      from sql_doc_tb where Rate is not null;

