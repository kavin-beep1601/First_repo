import os
import pandas as pd

files = {f.strip().lower(): f for f in os.listdir('.')}

items = pd.read_csv(files['items.csv'])
logs = pd.read_csv(files['stock_log.csv'])

if logs.empty:
    summary = items.copy()
    summary['Current_Stock'] = 0
else:
    logs['Signed_Qty'] = logs.apply(
        lambda x: x['Quantity'] if str(x['Type']).strip().upper() == 'IN' else -x['Quantity'], axis=1
    )
    totals = logs.groupby('Item_ID')['Signed_Qty'].sum().reset_index()
    summary = pd.merge(items, totals, on='Item_ID', how='left').fillna({'Signed_Qty': 0})
    summary['Current_Stock'] = summary['Signed_Qty'].astype(int)

summary['Status'] = summary.apply(
    lambda x: 'LOW STOCK' if x['Current_Stock'] <= x['Reorder_Level'] else 'OK', axis=1
)

summary[['Item_ID', 'Part_Name', 'Current_Stock', 'Status']].to_csv('current_stock.csv', index=False)

