#!/usr/bin/env python
# coding: utf-8

import requests
import pandas as pd
import datetime, time
import bamboolib as bam

day = datetime.date.today()
today = time.strftime("%Y-%m-%d")

url = 'https://insurance-exchange.mediaalpha.com/report.csv?date_from=2022-02-01&date_to=' + today + ';eEeGnkZYG-A5aTJoKQdCnszTcYio4b7-LcFFhZZ4A4M9F3nQxBNqE7i1D90NN5pRj_UkCNi9uAX-gaF6GM-akGxs-Aojk8WgIt2rFAg6WAvADeLmUJCbVdunJMHfldXfa46shxli_DdpplXJ0br9Js0ypNnmd3OXr0P-2N0esC0Qn8N3vxg'

df = pd.read_csv(url)

# Step: Drop columns
df = df.drop(columns=['Data Uses', 'Data Cost'])

# Step: Manipulate strings of 'Cost' via Find '$' and Replace with ''
df["Cost"] = df["Cost"].str.replace('$', '', regex=False)

# Step: Change data type of Date to Datetime
df['Date'] = pd.to_datetime(df['Date'], infer_datetime_format=True)

# Step: Manipulate strings of 'Cost' via Find ',' and Replace with ''
df["Cost"] = df["Cost"].str.replace(',', '', regex=False)

# Step: Change data type of Cost to Float
df['Cost'] = pd.to_numeric(df['Cost'], downcast='float', errors='coerce')

# Step: Change data type of ['Product', 'Type'] to String/Text
for column_name in ['Product', 'Type']:
    df[column_name] = df[column_name].astype('string')
