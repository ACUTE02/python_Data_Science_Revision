# 🐍 Python Data Science Revision Notes
### NumPy & Pandas — From Zero to Fluent

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-1.24%2B-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Status](https://img.shields.io/badge/Status-Active%20Learning-brightgreen?style=for-the-badge)

---

## 📖 Overview

This repository contains my personal revision notes and practice code for **NumPy** and **Pandas**, the two most important Python libraries for Data Science and Machine Learning.

Each topic includes runnable examples with comments, making it easy to revise concepts quickly before interviews, exams, or projects.

---

## 📂 Repository Structure

```text
python-data-science-revision/
│
├── numpyrevision.py      # NumPy concepts and examples
├── pandasrevision.py     # Pandas concepts and examples
└── README.md             # Documentation
```

---

# 🔢 NumPy Revision

NumPy is the foundation of numerical computing in Python.

### Topics Covered

✅ Array Creation

```python
np.zeros()
np.ones()
np.arange()
np.eye()
np.random.randint()
```

✅ Mathematical Operations

```python
np.min()
np.max()
np.argmin()
np.argmax()
np.sqrt()
np.sin()
np.cos()
np.cumsum()
```

✅ Reshape & Resize

```python
arr.reshape()
arr.resize()
```

✅ Broadcasting

```python
arr + scalar
matrix + vector
```

✅ Indexing & Slicing

```python
arr[row, col]
arr[start:stop:step]
```

✅ Iteration

```python
np.nditer()
np.ndenumerate()
```

✅ View vs Copy

```python
arr.view()
arr.copy()
```

✅ Joining & Splitting Arrays

```python
np.concatenate()
np.hstack()
np.vstack()
np.dstack()
np.array_split()
```

✅ Search, Sort & Unique Values

```python
np.where()
np.searchsorted()
np.sort()
np.unique()
```

✅ Shuffle & Permutation

```python
np.random.shuffle()
np.random.permutation()
```

✅ Flatten vs Ravel

```python
arr.flatten()
arr.ravel()
```

✅ Insert, Append & Delete

```python
np.insert()
np.append()
np.delete()
```

---

### Important Concept

```python
import numpy as np

arr = np.array([[10, 20], [30, 40]])

ravel_view = arr.ravel()
ravel_view[0] = 999

print(arr)
```

Output:

```python
[[999  20]
 [ 30  40]]
```

`ravel()` creates a view, so changes affect the original array.

---

# 🐼 Pandas Revision

Pandas is the most popular library for data analysis and manipulation.

### Topics Covered

✅ DataFrame Creation

```python
pd.DataFrame()
```

✅ Add & Drop Columns

```python
df["new_col"]
df.drop()
```

✅ Data Selection

```python
df.loc[]
df.iloc[]
```

✅ Conditional Filtering

```python
df[df["Age"] > 18]
```

✅ Missing Value Handling

```python
df.isna()
df.dropna()
df.fillna()
```

✅ Merge Operations

```python
pd.merge()
```

✅ Concatenation

```python
pd.concat()
```

✅ GroupBy & Aggregation

```python
df.groupby()
df.agg()
```

✅ Pivot Tables

```python
pd.pivot_table()
pd.crosstab()
```

✅ Apply & Lambda Functions

```python
df.apply()
lambda x:
```

✅ Descriptive Analysis

```python
df.describe()
df.shape
df.columns
```

---

### Important Concept

```python
# loc -> label based
df.loc[11:22, "City":"Salary"]

# iloc -> position based
df.iloc[0:2, 1:3]
```

---

# 📊 NumPy vs Pandas

| Feature | NumPy | Pandas |
|----------|--------|---------|
| Best For | Numerical Computing | Data Analysis |
| Object | ndarray | DataFrame / Series |
| Data Type | Homogeneous | Heterogeneous |
| Indexing | Position Based | Label & Position Based |
| Missing Values | np.nan | Built-in Handling |
| Performance | Faster for Math | Better for Data Wrangling |

---

# 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/your-username/python-data-science-revision.git
```

Move into the project directory:

```bash
cd python-data-science-revision
```

Install dependencies:

```bash
pip install numpy pandas
```

Run the files:

```bash
python numpyrevision.py
python pandasrevision.py
```

---

# 📚 Learning Progress

- [x] NumPy Basics
- [x] Array Operations
- [x] Broadcasting
- [x] Indexing & Slicing
- [x] Pandas Basics
- [x] Data Cleaning
- [x] Merge & Join
- [x] GroupBy
- [x] Pivot Tables
- [ ] Matplotlib
- [ ] Seaborn
- [ ] Scikit-Learn

---

# 👨‍💻 Author

**Ayushmaan Gupta**

Computer Science Student | AI & Machine Learning Enthusiast

### Skills

- Python
- NumPy
- Pandas
- Machine Learning
- Data Analysis
- Streamlit
- FastAPI

---

## ⭐ Support

If you find this repository useful, consider giving it a star.

```text
⭐ Star the repository
🍴 Fork the project
📢 Share with others
```

---

<div align="center">

Made with ❤️ by Ayushmaan Gupta

</div>
