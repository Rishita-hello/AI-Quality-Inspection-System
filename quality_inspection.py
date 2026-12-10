import pandas as pd

df = pd.read_excel("production_inspection_data.xlsx")
print(df)
print(df["Prediction"])
print(df["Prediction"].value_counts())
defective_products = df[df["Prediction"] == "Defective"]



total_defective = len(defective_products)

print("Total defective products:", total_defective)

good_products=df[df['Prediction']=="Good"]
total_good=len(good_products)
print("Total good products:", total_good)

damaged_products=df[df["Prediction"]=="Damaged"]
total_damaged=len(damaged_products)
print("Total damaged products:", total_damaged)

#calculate the percentaage of defective products
defect_percentage=total_defective/len(df)*100
print("Percentage of defective products:", defect_percentage)


unknown_products = df[df["Prediction"] == "Unknown"]
total_unknown = len(unknown_products)

print("Products requiring manual inspection:", total_unknown)



print("Total products:", len(df)) #total number of rows in the dataframe
print("Accepted products:", total_good)
print("Defective products:", total_defective)
print("Damaged products:", total_damaged)
print("Defect percentage:", defect_percentage, "%")
print("Unknown products:", total_unknown)

total_classified = total_good + total_defective + total_damaged + total_unknown

print("Total classified products:", total_classified)
print("Total products:", len(df))


if total_classified == len(df):
    print("All products are classified")
else:
    print("Some products are missing from classification")



total_good=0
total_defective=0
total_damaged=0
total_unknown=0

for prediction in df["Prediction"]:
    
    if prediction=="Good":
        print("Accept Product")
        total_good+=1
    elif prediction=="Defective":
        print("Reject Product")
        total_defective+=1
    elif prediction=="Damaged":
        print("Manual inspection")
        total_damaged+=1
    else:
        print("Manual Inspection Required")
        total_unknown+=1
total_manual_inspection = total_damaged + total_unknown

print("Total manual inspections:", total_manual_inspection)

#defect percentage above 20%- quality alert
if defect_percentage >20:
    print("Quality Alert: Defect percentage exceeds 20%")
else:
    print("Quality is within acceptable limits")



# "1. Camera captures a product image.
# 2. AI model analyses the image.
# 3. Model predicts Good, Defective, Damaged or Unknown.
# 4. Python receives the prediction.
# 5. Our sorting logic decides what happens next.
