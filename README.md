# AQUASENTINEL Streamlit Project

## Included files
- `app.py` — main Streamlit dashboard (Member 1: Python developer)
- `sensor_simulation.py` — simulated readings for W001, W002 and W003
- `requirements.txt` — required Python packages

## Run on Windows using VS Code
1. Extract this ZIP file.
2. Open VS Code and choose **File → Open Folder**. Select the extracted `AQUASENTINEL_Streamlit_Project` folder.
3. Choose **Terminal → New Terminal**.
4. Install the packages:

   `python -m pip install -r requirements.txt`

5. Start the app:

   `python -m streamlit run app.py`

6. Open the Local URL shown in the terminal, usually `http://localhost:8501`.

## Deploy using Streamlit Community Cloud
1. Upload `app.py`, `sensor_simulation.py`, and `requirements.txt` to the root of your GitHub repository.
2. Commit the files to the `main` branch.
3. In Streamlit Community Cloud, create an app and select your repository, branch `main`, and main file path `app.py`.
4. Click **Deploy**.

## Important
The dashboard uses randomly simulated data. It is not connected to physical sensors and does not certify that water is safe to drink.
