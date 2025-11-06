import pytest
import pandas as pd

# test if there are duplicate records/rows in target system
def test_checkDuplicates():
    target_df = pd.read_csv("target.csv", sep=",")
    count = target_df.duplicated().sum()
    assert count == 0 ,"Duplication found, please check the target"

# test if target is not blank
def test_dataCompleteness():
    target_df = pd.read_csv("target.csv", sep=",")
    assert target_df.empty == False,"Target file is empty, please check ETL process"

# test if dept number is a mandatory column
def test_deptNumberForNullValueCheck():
    target_df = pd.read_csv("target.csv", sep=",")
    isDeptNoNull = target_df['deptno'].isnull().any()
    assert  isDeptNoNull == True, "deptno is having NULL value - please check"

# test if employee number is always a primary key
def test_empnoForUniqueValueCheck():
    target_df = pd.read_csv("target.csv", sep=",")
    totalcount = target_df['eno'].count()
    deptNoUniqueValueCount = len(target_df['eno'].unique())
    assert totalcount == deptNoUniqueValueCount, "eno should be a unique value"

