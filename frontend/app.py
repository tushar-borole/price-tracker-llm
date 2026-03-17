import streamlit as st
import requests

API_URL = 'http://backend:8000'

st.title('Price Tracker Dashboard')

# Dashboard
st.header('All Watches')
resp = requests.get(f'{API_URL}/watches')
watches = resp.json() if resp.status_code == 200 else []
for w in watches:
    st.write(f"{w['url']} | {w['type']} | {w['interval']} | {w.get('selector', '')} | {w.get('keyword', '')}")

# Add Watch
st.header('Add Watch')
with st.form('add_watch'):
    url = st.text_input('Product URL')
    type_ = st.selectbox('Monitor Type', ['price', 'stock', 'both'])
    interval = st.selectbox('Interval', ['15min', 'hourly', 'daily'])
    selector = st.text_input('CSS Selector (optional)')
    keyword = st.text_input('Keyword (optional)')
    submitted = st.form_submit_button('Add')
    if submitted:
        data = {'url': url, 'type': type_, 'interval': interval, 'selector': selector, 'keyword': keyword}
        r = requests.post(f'{API_URL}/watches', json=data)
        if r.status_code == 200:
            st.success('Watch added!')
        else:
            st.error('Failed to add watch.')

# TODO: History, Run Logs, Settings screens
