import requests
import streamlit as st
import pandas as pd
import numpy as np

st.title('Agent Availability')

def available():
    req = requests.get('https://api.convoso.com/v1/agent-monitor/search?auth_token=d93qzvnz0q2sxu0d85fy3st9tlohquyt&campaign_id=173,178&queue_id=&user_id=')
    return req.json()['data']['available_agents']
