# AI Quality Inspection System

A beginner-friendly Python project that analyses product inspection predictions and simulates an automated sorting workflow for a manufacturing line.

## Project Overview

In a manufacturing environment, products are inspected and assigned a prediction label. This project reads those labels from an Excel file, counts each category, calculates the defect percentage, checks whether all products have been classified, and prints the action for each product.

The current version uses pre-existing prediction labels from Excel. **AI image classification and live camera integration are planned future enhancements; they are not implemented yet.**

## Inspection Categories and Actions

| Prediction | Action |
|---|---|
| Good | Accept product |
| Defective | Reject product |
| Damaged | Send for manual inspection |
| Unknown | Send for manual inspection because the prediction is uncertain |

Damaged and Unknown are tracked separately because they represent different inspection outcomes.

## Current Features

- Read inspection data from an Excel file using Pandas.
- Count Good, Defective, Damaged, and Unknown products.
- Filter defective products.
- Calculate the defect percentage.
- Verify that all products have been classified.
- Simulate product sorting actions.
- Calculate the number of products requiring manual inspection.
- Display a quality alert when the defect percentage exceeds 20%.

## Tools and Technologies

- Python
- Pandas
- Excel (.xlsx)
- Visual Studio Code
- Git and GitHub

## Input Data

The practice dataset is `production_inspection_data.xlsx`. It contains product IDs and their inspection prediction labels.

Example:

| Product ID | Prediction |
|---|---|
| P001 | Good |
| P002 | Defective |
| P003 | Good |
| P004 | Damaged |
| P006 | Unknown |

## How to Run

1. Download or clone this repository.
2. Make sure Python is installed.
3. Install the required packages:

   ```bash
   pip install pandas openpyxl
   ```

4. Keep the Excel dataset in the same folder as the Python script.
5. Open the project folder in Visual Studio Code and run the Python script.

## Quality Alert

The current rule displays a quality alert when the defect percentage is greater than 20%. This is a practice threshold for this project, not an industry-standard limit.

## Planned Improvements

- Connect an AI image classification model to predict product conditions from images.
- Add camera/image input.
- Generate an inspection summary report automatically.
- Explore a dashboard for production quality metrics.

## Project Status

**In progress** — Excel-based inspection analysis and sorting logic are implemented. AI-based image classification is a planned next stage.
