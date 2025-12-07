import pandas as pd

# Load your existing dataset
df = pd.read_csv("dataset.csv")

# Step 1: Convert raw score to new 5-class system
def score_to_5class(score):
    if score >= 22:
        return 2  # Exceptional
    elif score >= 13:
        return 1  # Proficient
    else:
        return 0  # Critical

df['Output_Class'] = df['Score'].apply(score_to_5class)

# Step 2: Use elevated vocabulary labels
label_map_5 = {
    0: "Needs Improvement",
    1: "Satisfactory",
    2: "Extra Ordinary"
}

df['Output_Label'] = df['Output_Class'].map(label_map_5)

# Step 3: Save updated version
df.to_csv("dataset_5class_vocabulary.csv", index=False)

print("✅ Dataset with refined 5-class labels saved as 'dataset_5class_vocabulary.csv'.")
