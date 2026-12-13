<div align="center">

![Solar Power Prediction using Machine Learning](assets/banner.svg)

[![Live on Vercel](https://img.shields.io/badge/Live_on-Vercel-103d38?style=for-the-badge&logo=vercel)](https://solar-power-prediction-amjad.vercel.app)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](build.py)
[![Jupyter](https://img.shields.io/badge/Jupyter-E86329?style=for-the-badge&logo=jupyter&logoColor=white)](AC-Power.ipynb)
[![JavaScript](https://img.shields.io/badge/JavaScript-FFBF49?style=for-the-badge&logo=javascript&logoColor=103d38)](public/index.html)

**How closely can sunlight measurements explain a solar inverter’s AC output?**

[Live dashboard](https://solar-power-prediction-amjad.vercel.app) · [Research notebook](AC-Power.ipynb) · [Project report](Project%20Report.pdf) · [Kaggle dataset](https://www.kaggle.com/datasets/anikannal/solar-power-generation-data)

</div>

## Dashboard

Choose a plant and a day from June 8–17, 2020. Move across the chart or focus it and use the arrow keys to compare recorded and estimated AC power at 15-minute intervals.

[![Plant 1 on June 8, with recorded and estimated power curves and daily metrics](assets/dashboard.png)](https://solar-power-prediction-amjad.vercel.app)

On June 8, Plant 1’s average output per reporting inverter peaked at **1,185.6 kW**. The estimated peak was **1,157.9 kW**. Across all 96 intervals, including nighttime, the mean absolute error was **13.5 kW**.

## How the estimates work

| Component | Method |
| --- | --- |
| [Dashboard](build.py) | For each plant, the script matches weather and generation readings by timestamp. It averages power from the 15 most similar irradiation readings between May 15 and June 7 to estimate output for each later interval. |
| [Notebook](AC-Power.ipynb) | Compares six regression models using weather, generation and time features. Random Forest achieved the highest validation R². |

The dashboard uses weather measured at the time of each reading. It shows historical estimates. Forecasting future output would require future weather inputs.

## Run locally

From the repository root, serve the included dashboard with Python 3.

```bash
python3 -m http.server 8000 --directory public
```

Open [localhost:8000](http://localhost:8000). To regenerate `public/data.json` from the four CSV files, run `python3 build.py`. Both commands use only the Python standard library.
