import polars as pl


def mk_dataframe() -> pl.DataFrame:
    return pl.DataFrame({"name": ["john", "ollius", "erda"], "age": [2031, 10232, 14232]})
