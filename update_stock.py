python
import pandas as pd 

items = pd.read_csv('items.csv')
logs = pd.read_csv('stock_log.csv')

logs['Signed_Qty'] = logs.apply(lambda x: x['Quantity'] if x['Type'] == 'IN' else -x['Quantity'],axis=1)
totals = logs.groupby('Item_ID')['Signed_Qty'].sum().reset_index()

summary = pd.merge(items, totals, on='Item_ID',how='left').fillna({'Signed_Qty':0})
summary['Current_Stock'] = summary['Signed_Qty'].astype(int)
summary['Status'] = summary.apply(lambda x: 'LOW STOCK' if x['Current_Stock'] <= x['Reorder_Level'] else 'OK', axis=1)
summary[['Item_ID', 'Part_Name', 'Current_Stock', 'Status']].to_csv('current_stock.csv', index=False)
