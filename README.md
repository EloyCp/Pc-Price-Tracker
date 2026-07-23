# PC Price Tracker

A web scraping project that tracks the price of PC components from an online store (in this case, **PcComponentes**) and stores their price history over time.

The goal is to build a database with the historical price of each component so we can see how prices change over time. This makes it possible to spot price trends and identify the best moment to buy — for example, when a component hits its lowest price or its biggest discount.

## Features

- Scrapes the current price of a list of PC components from PcComponentes.
- Stores each price together with the date, building a historical record.
- Handles products with and without discounts without crashing.
- Displays the data in an interactive dashboard with a price-history chart per component.

## Tech Stack

- **Language:** Python
- **Web scraping:** requests + BeautifulSoup
- **Database:** SQLite (via `sqlite3`)
- **Data handling:** pandas
- **Dashboard / visualization:** Streamlit

## Project Structure

The project is split into separate files, each with its own responsibility:

- **`scraper.py`** — Contains the scraping logic. Extracts the name and price of each component from its product page.
- **`base_datos.py`** — Handles the database: creates the table and saves each record (name, price and date).
- **`main.py`** — The main script. Runs the scraping loop over the list of products and stores the results in the database.
- **`dashboard.py`** — The Streamlit dashboard. Reads the data from the database and shows it as a table and an interactive price-history chart.

## How to Run

1. Clone the repository and enter the folder:
   ```bash
   git clone <your-repo-url>
   cd pc-price-tracker
   ```

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate      # On Windows: venv\Scripts\activate
   ```

3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the tracker to collect prices (saves them to the database):
   ```bash
   python main.py
   ```

5. Launch the dashboard to visualize the data:
   ```bash
   streamlit run dashboard.py
   ```

## Roadmap / Future Work

- **Automation:** schedule `main.py` to run automatically every day so the price history grows on its own (e.g. with cron).
- **Data analysis & Machine Learning:** use the accumulated history to analyze price patterns and predict the next price movement / best moment to buy.
- **Product categories:** classify components by type (CPU, GPU, PSU...) to filter by category.
- **More stores:** extend the scraper to other retailers.

## Notes

This is a personal learning project built to practice a full data pipeline: web scraping → database → data handling → interactive visualization.
