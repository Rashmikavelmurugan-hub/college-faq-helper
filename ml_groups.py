
from sklearn.cluster import KMeans
import numpy as np

# Study hours of 8 students
hours = np.array([
    [1],
    [2],
    [2],
    [3],
    [9],
    [10],
    [11],
    [12]
])

# Create K-Means model
model = KMeans(
    n_clusters=2,
    random_state=42,
    n_init=10
)

# Train and group students
model.fit(hours)

# Get cluster labels
groups = model.labels_

# Display results
print("Student Study Hours and Groups:")

for i in range(len(hours)):
    print(
        "Student", i + 1,
        "| Study hours:", hours[i][0],
        "| Group:", groups[i] + 1
    )

# Display cluster centres
print("\nCluster Centres:")
print(model.cluster_centers_)
