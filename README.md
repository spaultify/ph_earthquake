# Philippines Earthquake Visualization
## 🚧 Work in Progress 🚧

An Streamlit app that visualizes earthquake data in the Philippines using Streamlit and PyDeck. Data is sourced from [USGS](https://earthquake.usgs.gov/fdsnws/event/1/)

## Features

- Interactive map visualization of earthquake events
- Detailed tooltips showing earthquake information:
  - Time of occurrence
  - Magnitude and type
  - Depth
  - Location
  - Last updated timestamp
- Data filtering and exploration capabilities

## Prerequisites

- Python 3.13
- uv

## Installation

1. Clone the repository then navigate to the folder
```bash
cd ph_earthquake
```

2. Install the required packages:
```bash
uv sync
```

## Usage

Run the Streamlit application:
```bash
streamlit run src/app.py
```

The application will open in your default web browser.

## Data Source

The earthquake data is sourced from [USGS](https://earthquake.usgs.gov/fdsnws/event/1/) and includes information about seismic events in the Philippines region.

## Project Structure

```
ph_earthquake/
├── src/
│   ├── app.py          # Streamlit application
│   └── main.py         # Data fetching and processing
├── pyproject.toml     # Project dependencies
└── README.md           # Project documentation
```

## Contributing

Feel free to open issues and pull requests for any improvements.

## User Acknowledgment and Disclaimer

This application is for academic and research purposes only. While the author strive to provide accurate and up-to-date earthquake data:

- All earthquake data is sourced from USGS and the author acknowledges their service
- The visualization may not reflect real-time conditions
- Users should not rely solely on this tool for emergency decisions
- Always refer to official government channels for emergency information
- The author is not responsible for any decisions made based on this visualization

For official earthquake information in the Philippines, please refer to [PHIVOLCS](https://www.phivolcs.dost.gov.ph/).
