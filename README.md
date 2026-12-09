# Chest X-ray pneumonia demo (teaching app)

A Streamlit web app for the model trained in `AI_Healthcare_Lab.ipynb`.
**Teaching demo only. Not for clinical use. Never upload real patient images.**

## Files in this repository

```
xray-app/
├── app.py               the web app
├── requirements.txt     packages Streamlit Cloud installs
├── pneumonia_cnn.keras  your trained model (from notebook step 6)
└── samples/             a few test X-rays (unzip samples.zip from step 6)
```

## Publish it free on Streamlit Community Cloud

1. Create a public GitHub repository and upload the files above (Add file → Upload files → Commit changes).
2. Go to https://share.streamlit.io and sign in with GitHub.
3. Click **Create app** and choose to deploy from a GitHub repository.
4. Pick this repository, branch `main`, main file `app.py`.
5. Open **Advanced settings**, choose **Python 3.11**, then click **Deploy**.

The first build takes a few minutes. Every later push to the repository redeploys the app.

## If it does not start

- *Error installing requirements*: check the spelling in `requirements.txt`. Do not list Python itself there.
- *File not found*: the model file must be named exactly `pneumonia_cnn.keras` and sit next to `app.py`.
- *Wrong Python version*: it cannot be changed after deploying. Delete the app and deploy it again.

## Run it on your own computer (optional)

```
pip install -r requirements.txt
streamlit run app.py
```

Data: PneumoniaMNIST from MedMNIST v2, Yang et al., Scientific Data 10, 41 (2023), CC BY 4.0.
