from backtester.data_loader import get_price_data
#NOTE: Try to be more specific with your comments 
matrix = get_price_data('AAPL', '2024-01-02', '2024-01-12')

#print the rows and columns, and the first and last date of the table
print(matrix.shape)
print(matrix.index[0])
print(matrix.index[-1])
#NOTE: shape prints out rows and columns here, use index to access Dates since its set as an index