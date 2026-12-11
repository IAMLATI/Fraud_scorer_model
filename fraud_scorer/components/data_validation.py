import pandera as pa 
from pandera import Column, Check

RAW_SCHEMA = pa.DataFrameSchema( { "step": Column(int, Check.in_range(1, 744)), "type": Column(str, Check.isin(["CASH_IN", "CASH_OUT", "DEBIT", "PAYMENT", "TRANSFER"])), "amount": Column(float, Check.ge(0)), "name_orig": Column(str, nullable=False, required=False), "name_dest": Column(str, nullable=False, required=False), "is_fraud": Column(int, Check.isin([0, 1]), required=False), }, strict=False, ) 

def validate_raw(df): 
    return RAW_SCHEMA.validate(df, lazy=True) # lazy = report every failure at once