# 🚜 Agricultural Machinery Management Dashboard

This Streamlit app calculates tractor performance, draft and power requirements, machine performance, costs of use, reliability, working days, and timeliness based on ASABE Agricultural Machinery Management Data.

## Features
- Collapsible sections for each category
- Example defaults for quick testing
- Excel download for results

## How to Deploy on Streamlit Cloud
1. Create a GitHub repository and upload:
   - tractor_app.py
   - requirements.txt
   - README.md
2. Go to https://streamlit.io/cloud and sign in with GitHub.
3. Click **New App**, select your repo, and set `tractor_app.py` as the app file.
4. Click **Deploy**.

## Troubleshooting
- Ensure all libraries are listed in `requirements.txt`.
- If charts or downloads fail, confirm `plotly` and `xlsxwriter` are installed.