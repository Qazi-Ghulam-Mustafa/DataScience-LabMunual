# Example 16 Complete EDA using ggplot2

# Install ggplot2 if not already installed
# install.packages("ggplot2")

library(ggplot2)


# Histogram of Sepal Length by Species
ggplot(iris, aes(x = Sepal.Length, fill = Species)) +geom_histogram(bins = 20, alpha = 0.7) +labs(
title = "Distribution of Sepal Length",
x = "Sepal Length",
y = "Frequency"
)+theme_minimal()


# Boxplot of all measurements by species
ggplot(iris, aes(x = Species, y = Petal.Length, fill = Species)) +geom_boxplot() +labs(
title = "Petal Length by Species",
x = "Species",
y = "Petal Length"
)+theme_minimal()


# Scatter plot: Petal Length vs Petal Width
ggplot(
iris,
aes(x = Petal.Length, y = Petal.Width, color = Species)
)+geom_point(size = 3) +labs(
title = "Petal Length vs Petal Width",
x = "Petal Length",
y = "Petal Width"
)+theme_minimal()

# Performed By Qazi Ghulam Mustafa (BSDS-2025-009) 



# =================   Python Task 8 ======================
# Machine Learning

import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, ConfusionMatrixDisplay

data = load_breast_cancer()
X, y = data.data, data.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=5000, random_state=42)
)

model.fit(X_train, y_train)
y_pred = model.predict(X_test)

print("Accuracy:", round(accuracy_score(y_test, y_pred), 3))
print(classification_report(y_test, y_pred, target_names=data.target_names))

ConfusionMatrixDisplay.from_predictions(
    y_test, y_pred, display_labels=data.target_names, cmap="Blues"
)

plt.title("Logistic Regression Confusion Matrix")
plt.tight_layout()
plt.show()

# Performed By Qazi Ghulam Mustafa (BSDS-2025-009)

#  =====================  Task 9 (Python) ====================
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# Synthetic customer-like data: two numeric attributes
X, _ = make_blobs(
    n_samples=300, centers=3, cluster_std=1.15, random_state=42
)

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = KMeans(n_clusters=3, n_init=10, random_state=42)
labels = model.fit_predict(X_scaled)
centers = model.cluster_centers_

print("Cluster counts:", np.bincount(labels))
print("Inertia:", round(model.inertia_, 2))

plt.scatter(
    X_scaled[:, 0], X_scaled[:, 1],
    c=labels, cmap="viridis", alpha=0.7
)
plt.scatter(
    centers[:, 0], centers[:, 1],
    c="red", marker="X", s=180, label="Centers"
)
plt.xlabel("Feature 1 (scaled)")
plt.ylabel("Feature 2 (scaled)")
plt.title("K-Means Clustering (k=3)")
plt.legend()
plt.tight_layout()
plt.show()

# Elbow-style diagnostic
inertias = []
ks = range(1, 8)

for k in ks:
    km = KMeans(n_clusters=k, n_init=10, random_state=42)
    km.fit(X_scaled)
    inertias.append(km.inertia_)

plt.plot(list(ks), inertias, marker="o")
plt.xlabel("Number of clusters (k)")
plt.ylabel("Inertia")
plt.title("K-Means Elbow Diagnostic")
plt.tight_layout()
plt.show()

# Performed By Qazi Ghulam Mustafa (BSDS-2025-009)

# =====================  Task 10 (python) ==================

import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

iris = load_iris()
X, y = iris.data, iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

results = {}

for k in [1, 3, 5, 7, 9]:
    model = make_pipeline(
        StandardScaler(),
        KNeighborsClassifier(n_neighbors=k)
    )
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    results[k] = accuracy_score(y_test, pred)

for k, score in results.items():
    print(f"k={k}: accuracy={score:.3f}")

plt.plot(list(results.keys()), list(results.values()), marker="o")
plt.xlabel("Number of neighbors (k)")
plt.ylabel("Test accuracy")
plt.title("KNN: Effect of k")
plt.xticks(list(results.keys()))
plt.tight_layout()
plt.show()

# Performed By Qazi Ghulam Mustafa (BSDS-2025-009)

# ==================  Task 11 (Python)===============
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, classification_report

iris = load_iris()
X, y = iris.data, iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

model = DecisionTreeClassifier(
    max_depth=3, criterion="gini", random_state=42
)

model.fit(X_train, y_train)
pred = model.predict(X_test)

print("Accuracy:", round(accuracy_score(y_test, pred), 3))
print(classification_report(
    y_test, pred, target_names=iris.target_names
))

plt.figure(figsize=(12, 7))
plot_tree(
    model,
    feature_names=iris.feature_names,
    class_names=iris.target_names,
    filled=True,
    rounded=True
)

plt.title("Decision Tree for Iris Classification")
plt.tight_layout()
plt.show()

for name, importance in zip(
    iris.feature_names, model.feature_importances_
):
    print(f"{name}: {importance:.3f}")

# Performed By Qazi Ghulam Mustafa (BSDS-2025-009)

# ===================  Task 12 ============================

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

df = pd.DataFrame({
    "area": [800, 1000, 1200, 1500, 1800, 2200, 2500, 3000],
    "price": [120, 150, 180, 220, 270, 330, 380, 450]
})

X = df[["area"]]
y = df["price"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

pred = model.predict(X_test)

print("R2:", r2_score(y_test, pred))
print("MSE:", mean_squared_error(y_test, pred))

# Keep the feature name "area"
new_house = pd.DataFrame({"area": [2000]})

print(
    "Predicted price for 2000 sq ft:",
    model.predict(new_house)[0]
)

# Performed By Qazi Ghulam Mustafa (BSDS-2025-009)


# ==============  Task 13 =======================
import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.DataFrame({
    "hours": [1, 2, 3, 4, 5, 6, 7, 8],
    "marks": [35, 42, 50, 57, 65, 72, 80, 88]
})

model = LinearRegression()
model.fit(df[["hours"]], df["marks"])

# Same feature name used during training
new_student = pd.DataFrame({"hours": [6.5]})

print(
    "Predicted marks for 6.5 hours:",
    model.predict(new_student)[0]
)

# Performed By Qazi Ghulam Mustafa (BSDS-2025-009)

# ============== Task 14 =========================

import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.DataFrame({
    "ad": [5, 10, 15, 20, 25, 30, 35, 40],
    "sales": [40, 55, 65, 82, 95, 110, 125, 145]
})

model = LinearRegression()
model.fit(df[["ad"]], df["sales"])

new_campaign = pd.DataFrame({"ad": [28]})

print(
    "Predicted sales for ad budget 28:",
    model.predict(new_campaign)[0]
)
# Performed By Qazi Ghulam Mustafa (BSDS-2025-009)

# ================  Task 15 ============

import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.DataFrame({
    "temp": [18, 20, 22, 24, 26, 28, 30, 32],
    "kwh": [310, 300, 290, 280, 275, 285, 300, 325]
})

model = LinearRegression()
model.fit(df[["temp"]], df["kwh"])

new_day = pd.DataFrame({"temp": [27]})

print(
    "Predicted kWh at 27C:",
    model.predict(new_day)[0]
)

# Performed By Qazi Ghulam Mustafa (BSDS-2025-009)

# =====================  Task 16  =====================
import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.DataFrame({
    "km": [1, 2, 3, 4, 5, 7, 9, 12],
    "minutes": [12, 15, 20, 24, 29, 37, 48, 62]
})

model = LinearRegression()
model.fit(df[["km"]], df["minutes"])

new_delivery = pd.DataFrame({"km": [6]})

print(
    "Predicted time for 6 km:",
    model.predict(new_delivery)[0]
)
# Performed By Qazi Ghulam Mustafa (BSDS-2025-009)

# =================== Task 17 ================
import pandas as pd
from sklearn.linear_model import LogisticRegression

df = pd.DataFrame({
    "usage": [2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
    "complaints": [5, 4, 4, 3, 3, 2, 2, 1, 1, 0],
    "churn": [1, 1, 1, 1, 0, 0, 0, 0, 0, 0]
})

model = LogisticRegression()
model.fit(df[["usage", "complaints"]], df["churn"])

new_customer = pd.DataFrame({
    "usage": [4],
    "complaints": [4]
})

print("Churn prediction:", model.predict(new_customer)[0])
# Performed By Qazi Ghulam Mustafa (BSDS-2025-009)

# =============== Task 18 ==================
import pandas as pd
from sklearn.linear_model import LogisticRegression

df = pd.DataFrame({
    "income": [25, 30, 35, 40, 50, 60, 70, 80],
    "score": [500, 520, 540, 580, 620, 680, 720, 760],
    "approved": [0, 0, 0, 0, 1, 1, 1, 1]
})

model = LogisticRegression()
model.fit(df[["income", "score"]], df["approved"])

new_application = pd.DataFrame({
    "income": [65],
    "score": [700]
})

print("Approval:", model.predict(new_application)[0])

# Performed By Qazi Ghulam Mustafa (BSDS-2025-009)

# ==================== Task 19 ==================
import pandas as pd
from sklearn.linear_model import LogisticRegression

df = pd.DataFrame({
    "age": [25, 30, 35, 40, 45, 50, 55, 60],
    "bp": [110, 115, 120, 125, 135, 145, 150, 160],
    "risk": [0, 0, 0, 0, 1, 1, 1, 1]
})

model = LogisticRegression()
model.fit(df[["age", "bp"]], df["risk"])

new_patient = pd.DataFrame({
    "age": [48],
    "bp": [140]
})

print("Risk class:", model.predict(new_patient)[0])

# Performed By Qazi Ghulam Mustafa (BSDS-2025-009)

# ======================  Task 20 =====================
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

texts = [
    "win free cash",
    "claim prize now",
    "meeting at 10",
    "send assignment",
    "free lottery prize",
    "lecture starts today"
]

y = [1, 1, 0, 0, 1, 0]

v = TfidfVectorizer()
X = v.fit_transform(texts)

model = LogisticRegression()
model.fit(X, y)

print(model.predict(v.transform(["free prize now"]))[0])

# Performed By Qazi Ghulam Mustafa (BSDS-2025-009)

# ===================== Task 21 =======================
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

texts = [
    "win free cash",
    "claim prize now",
    "meeting at 10",
    "send assignment",
    "free lottery prize",
    "lecture starts today"
]

y = [1, 1, 0, 0, 1, 0]

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)

model = LogisticRegression()
model.fit(X, y)

new_text = vectorizer.transform(["free prize now"])

print("Spam prediction:", model.predict(new_text)[0])

# Performed By Qazi Ghulam Mustafa (BSDS-2025-009)

#=============== Task 22 ===============================
# Import packages
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import confusion_matrix
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set()

# Import data
training = pd.read_csv(
    "https://raw.githubusercontent.com/selva86/datasets/master/iris_train.csv"
)

test = pd.read_csv(
    "https://raw.githubusercontent.com/selva86/datasets/master/iris_test.csv"
)

# Create X, Y, Training and Test
xtrain = training.drop("Species", axis=1)
ytrain = training.loc[:, "Species"]

xtest = test.drop("Species", axis=1)
ytest = test.loc[:, "Species"]

# Initialize the Gaussian Classifier
model = GaussianNB()

# Train the model
model.fit(xtrain, ytrain)

# Predict Output
pred = model.predict(xtest)

# Plot Confusion Matrix
mat = confusion_matrix(ytest, pred)
names = np.unique(ytest)

sns.heatmap(
    mat,
    square=True,
    annot=True,
    fmt="d",
    cbar=False,
    xticklabels=names,
    yticklabels=names
)

plt.xlabel("Predicted")
plt.ylabel("Truth")
plt.title("Gaussian Naive Bayes Confusion Matrix")
plt.tight_layout()
plt.show()

#Performed By Qazi Ghulam Mustafa (BSDS-2025-009)

# =============== Task 23 ================
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

iris = load_iris()
X, y = iris.data, iris.target

X_scaled = StandardScaler().fit_transform(X)

pca = PCA(n_components=2, random_state=42)
X_pca = pca.fit_transform(X_scaled)

print("Explained variance ratio:", pca.explained_variance_ratio_)
print("Cumulative variance retained:", pca.explained_variance_ratio_.sum().round(3))

plt.figure(figsize=(8, 6))

for class_id, class_name in enumerate(iris.target_names):
    mask = y == class_id
    plt.scatter(
        X_pca[mask, 0], X_pca[mask, 1],
        label=class_name, alpha=0.8
    )

plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.title("Iris Dataset After PCA")
plt.legend()
plt.tight_layout()
plt.show()

# Component loadings help inspect how original features contribute
print("PCA components / loadings:")
print(pca.components_)

# Performed By Qazi Ghulam Mustafa (BSDS-2025-009)