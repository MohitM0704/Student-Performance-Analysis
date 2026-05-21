import pandas as pd
import numpy as np
from google.colab import files

# Upload file manually
uploaded = files.upload()

import pandas as pd
import numpy as np

# Load dataset
df = pd.read_excel("student_performance_100.xlsx")

print("Original Columns:", df.columns.tolist())

# ==============================
# 🔧 FIX COLUMN NAMES
# ==============================
df.columns = df.columns.str.strip().str.title()

df.rename(columns={
    'Math Score': 'Maths',
    'Reading Score': 'Science',
    'Writing Score': 'English'
}, inplace=True)

print("Updated Columns:", df.columns.tolist())

# ==============================
# 🧹 CLEANING
# ==============================
if 'Test Preparation' in df.columns:
    df['Test Preparation'] = df['Test Preparation'].fillna("None")

df.drop_duplicates(inplace=True)

# ==============================
# ⚙️ FEATURES
# ==============================
df['Total Score'] = df['Maths'] + df['Science'] + df['English']
df['Average'] = df['Total Score'] / 3

df['Status'] = df['Average'].apply(lambda x: "Pass" if x >= 50 else "Fail")
df['Weak Student'] = df['Average'].apply(lambda x: "Yes" if x < 50 else "No")

df['Best Subject'] = df[['Maths','Science','English']].idxmax(axis=1)
df['Weak Subject'] = df[['Maths','Science','English']].idxmin(axis=1)

df['Attendance %'] = np.random.randint(50, 100, size=len(df))

# ==============================
# 🚀 ADVANCED
# ==============================
def grade(avg):
    if avg >= 85: return 'A'
    elif avg >= 70: return 'B'
    elif avg >= 60: return 'C'
    elif avg >= 50: return 'D'
    else: return 'F'

df['Grade'] = df['Average'].apply(grade)

def suggestion(row):
    if row['Average'] < 50:
        return f"Focus on {row['Weak Subject']}"
    elif row['Average'] < 70:
        return "Needs Improvement"
    else:
        return "Performing Well"

df['Suggestion'] = df.apply(suggestion, axis=1)

df['Rank'] = df['Average'].rank(ascending=False, method='dense')

# ==============================
# 📊 ANALYSIS
# ==============================
print(df[['Attendance %','Average']].corr())

# ==============================
# 💾 SAVE
# ==============================
df.to_excel("processed_student_data.xlsx", index=False)

print("✅ DONE — No errors now")