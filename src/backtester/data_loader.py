# NOTE: Path represents a file or folder path
from pathlib import Path
# NOTE: yfinance downloads market data ("as yf" is just a shorter name)
import yfinance as yf
# NOTE: pandas works with tables (DataFrames)
import pandas as pd
#function get_price_data
# NOTE: type hints (ticker: str, -> pd.DataFrame) show expected types, Python doesn't enforce them
def get_price_data(ticker: str, date_start: str, date_end: str) -> pd.DataFrame:

        #takes: date starting and date ending of stock info and stock ticker

        #returns dataframe table of the stock prices within that time range

        #step 1: build the filename
        # NOTE: f-string replaces each {name} with that variable's value
        filename = f'{ticker}_{date_start}_{date_end}.csv'
        #step 2: check whether file exists in cache
        # NOTE: "/" joins path parts (quotes = literal text, no quotes = variable)
        project_root = Path(__file__).resolve().parent.parent.parent
        file_path = project_root / 'data' / 'cache' / filename
        #step 3: If file exists, read the file:
        # NOTE: .exists() gives True or False
        if not file_path.exists():
                # NOTE: .parent is the containing folder, parents=True makes missing folders above it, exist_ok=True allows it to exist already
                file_path.parent.mkdir(parents=True, exist_ok=True)
                #step 5: make the file and save the folder
                # NOTE: end date is NOT included, prices are adjusted by default, multi_level_index=False gives one header row
                table = yf.download(ticker, date_start, date_end, multi_level_index=False)
                # NOTE: .empty is True when the table has no rows (a failed download)
                if table.empty:
                        # NOTE: raise stops the function with an error, so nothing bad gets saved
                        raise ValueError(f'No Table found with {ticker}, {date_start}, {date_end}')
                # NOTE: to_csv writes the table to a file
                table.to_csv(file_path)
                # NOTE: read_csv loads a file into a table, index_col sets the row labels, parse_dates turns date text into real dates
                table = pd.read_csv(file_path, index_col = 'Date', parse_dates=True)

        else:
                table = pd.read_csv(file_path, index_col = 'Date', parse_dates=True)
        #step 6: return the table
        # NOTE: return hands the value back to the caller
        return table
