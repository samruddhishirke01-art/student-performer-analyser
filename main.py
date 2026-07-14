import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("students.csv")
print("ORIGINAL DATA")
print(df)

# Average 
df["Average"]=(df["MATH"]+df["SCIENCE"]+df["ENGLISH"])/3

def grade(avg):
    if avg>=90:
        return "A+"
    elif avg>=80:
        return "A"
    elif avg>=70:
        return "B"
    elif avg>=60:
        return "C"
    else:
        return "FAIL"

df["Grade"]=df["Average"].apply(grade)
print("STUDENTS REPORT")
print(df)

# Topper
topper=df.loc(df["Average"].idxmax())
print("TOPPER")
print(topper)

# Average Marks
print("Maths:",df["MATH"].mean())
print("Science:",df["SCIENCE"].mean())
print("English:",df["ENGLISH"].mean())

# HIghest Marks
print("Maths:",df["MATH"].max())
print("Science:",df["SCIENCE"].max())
print("English:",df["ENGLISH"].max())

# Lowest Marks
print("Maths:",df["MATH"].min())
print("Science:",df["SCIENCE"].min())
print("English:",df["ENGLISH"].min())

# Passes Students
passed=df[df["Average"]!="FAIL"]
print("PASSED STUDENTS")
print(passed[["NAME","Average","Grade"]])

df.to_csv("reports.csv",index=False)
print("Record Saved Successfully")

# Visualization

plt.figure(figsize=(8,5))
plt.bar(df["NAME"],df["Average"])
plt.title("Average Marks")
plt.xlabel("Students")
plt.ylabel("Average")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(6,6))
subject_avg=[
    df["MATH"].mean(),
    df["SCIENCE"].mean(),
    df["ENGLISH"].mean()
]
subject=["Math","SCIENCE","ENGLISH"]

plt.pie(subject_avg,labels=subject,autopct="%1.1f%%")
plt.title("SUBJECT CONTRIBUTION")
plt.show()

plt.figure(figsize=(7,5))
plt.hist(df["Average"],bins=5)
plt.title("DISTRIBUTION OF AVERAGE MARKS")
plt.xlabel("Average")
plt.ylabel("Students")
plt.show()