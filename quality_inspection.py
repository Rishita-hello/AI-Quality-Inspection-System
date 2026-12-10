# Step 1 — Import libraries
# Import Pandas for data analysis and report generation
import pandas as pd

# Import datetime to generate the report date
from datetime import datetime

# Import formatting tools for Excel
from openpyxl.styles import Font, PatternFill, Alignment

# Step 2 — Read the Excel inspection data
# Read the Excel file
df = pd.read_excel("production_inspection_data.xlsx")

# Define all accepted inspection categories
valid_categories = {"Good", "Defective", "Damaged", "Unknown"}

# Store invalid predictions
invalid_predictions = []

# Check every prediction in the Excel file
for prediction in df["Prediction"]:

    if prediction not in valid_categories:
        invalid_predictions.append(prediction)

# Display validation results
if invalid_predictions:
    print("Invalid predictions found:", invalid_predictions)
    raise ValueError("Please fix the Excel data before generating the report.")
else:
    print("All predictions are valid. Generating report...")

# Display the original inspection data
print("INSPECTION DATA")
print(df)

# Step 3 — Initialise counters
# Initialise all counters to zero
total_good = 0
total_defective = 0
total_damaged = 0
total_unknown = 0

# Count and classify products
# Loop through every prediction in the Excel file
for prediction in df["Prediction"]:

    if prediction == "Good":
        total_good += 1
        print("Accept Product")

    elif prediction == "Defective":
        total_defective += 1
        print("Reject Product")

    elif prediction == "Damaged":
        total_damaged += 1
        print("Manual Inspection")

    elif prediction == "Unknown":
        total_unknown += 1
        print("Manual Inspection Required")
    else:
        print("Unrecognised prediction:", prediction)

# Calculate inspection results
# Calculate total products
total_products = len(df)

# Calculate total products requiring manual inspection
total_manual_inspection = total_damaged + total_unknown

# Calculate defect percentage
if total_products > 0:
    defect_percentage = (total_defective / total_products) * 100
else:
    defect_percentage = 0

# Calculate total classified products
total_classified = (
    total_good
    + total_defective
    + total_damaged
    + total_unknown
)

# Validate total classified products
if total_classified == total_products:
    print("Classification validation successful")
else:
    raise ValueError("Some products are missing from classification.")

# Create product-wise inspection actions

def assign_action(prediction):

    if prediction == "Good":
        return "Accept Product"

    elif prediction == "Defective":
        return "Reject Product"

    elif prediction == "Damaged":
        return "Manual Inspection"

    elif prediction == "Unknown":
        return "Manual Inspection"

df["Action"] = df["Prediction"].apply(assign_action)

print("\nPRODUCT-WISE INSPECTION RESULTS")
print(df) 



# Generate a quality alert
# Check whether the defect percentage exceeds 20%
if defect_percentage > 20:
    production_status = "Quality Alert"
    print("Quality Alert: Defect percentage exceeds 20%")

else:
    production_status = "Acceptable"
    print("Quality is within acceptable limits")

# Generate the report date
# Get the current date
report_date = datetime.now().strftime("%d-%m-%Y")

# Create the report dictionary
# Create the quality inspection report
report = {

    "Metric": [
        "Total Products",
        "Good Products",
        "Defective Products",
        "Damaged Products",
        "Unknown Products",
        "Manual Inspection",
        "Defect Percentage",
        "Production Status"
    ],

    "Value": [
        total_products,
        total_good,
        total_defective,
        total_damaged,
        total_unknown,
        total_manual_inspection,
        round(defect_percentage, 2),
        production_status
    ],

    "Report Date": [
        report_date,
        report_date,
        report_date,
        report_date,
        report_date,
        report_date,
        report_date,
        report_date
    ]
}

# Convert dictionary into a DataFrame
# Convert the dictionary into a Pandas DataFrame
report_df = pd.DataFrame(report)

# Display the final report
print("\nQUALITY INSPECTION REPORT")
print(report_df)

# Export both reports
# Generate Excel report
with pd.ExcelWriter("quality_inspection_report.xlsx") as writer:

    report_df.to_excel(
        writer,
        sheet_name="Summary Report",
        index=False
    )

    df.to_excel(
        writer,
        sheet_name="Product Details",
        index=False
    )
# Open the generated Excel workbook
from openpyxl import load_workbook

workbook = load_workbook("quality_inspection_report.xlsx")

# Select the first worksheet
worksheet = workbook.active

# Format the column headings
for cell in worksheet[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill(
        start_color="1F4E78",
        end_color="1F4E78",
        fill_type="solid"
    )
    cell.alignment = Alignment(horizontal="center")


# Automatically adjust column widths
for column in worksheet.columns:

    max_length = 0

    for cell in column:
        if len(str(cell.value)) > max_length:
            max_length = len(str(cell.value))

    worksheet.column_dimensions[column[0].column_letter].width = max_length + 5
# Save all formatting changes
workbook.save("quality_inspection_report.xlsx")

print("Excel report formatted successfully!")

# Save the formatted Excel workbook
workbook.save("quality_inspection_report.xlsx")

# Highlight the Production Status when a quality alert occurs
for row in worksheet.iter_rows(min_row=2):

    if row[0].value == "Production Status":

        if row[1].value == "Quality Alert":

            row[1].font = Font(
                bold=True,
                color="FFFFFF"
            )

            row[1].fill = PatternFill(
                start_color="FF0000",
                end_color="FF0000",
                fill_type="solid"
            )





# Generate CSV report
report_df.to_csv(
    "quality_inspection_report.csv",
    index=False
)

# Display success message
print("\nBoth reports generated successfully!")





