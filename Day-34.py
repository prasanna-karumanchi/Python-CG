# Matplotlib
'''To visualize the data in the form of graphical / pictorial / chart representation.'''
'''Matplotlib is a Python library used for data visualization. It helps us represent data in graphical formats such as line charts, bar charts, pie charts, histograms, and scatter plots.'''

# Importing matplotlib:
'''import matplotlib.pyplot as plt'''

# Graphs / charts:
# 1) Line plot
# 2) Bar graph
# 3) Pie chart
# 4) Histogram
# 5) Box plot - minimum, maximum, mean, median, outliers
# 6) Scatter plot
# 7) Sub plots

# Line Plot
'''A line plot is used to show changes or trends in data over time by connecting data points with straight lines.'''
'''import matplotlib.pyplot as plt
months = ["Jan", "Feb", "Mar", "Apr"]
sales = [25, 32, 28, 47]
plt.plot(months, sales, marker = "o", color = "red")
plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.grid()
plt.show()'''

# Bar Graph
'''A bar graph is used to compare different categories of data using rectangular bars.'''
'''import matplotlib.pyplot as plt
subjects = ["python", "DSA", "Aptitude", "Softskills"]
marks = [89, 85, 70, 60]
plt.bar(subjects, marks)
plt.title("Student Marks Report")
plt.xlabel("Subjects")
plt.ylabel("Marks")
# plt.grid()
plt.show()'''
# Horizantal bar graph
'''plt.barh(subjects, marks)
plt.title("Student Marks")
plt.xlabel("Marks")
plt.ylabel("Subjects")
plt.show()'''

# Pie Chart
'''A pie chart is a circular chart used to represent data in percentages or proportions.'''
'''import matplotlib.pyplot as plt
subjects = ["python", "DSA", "Aptitude", "Softskills"]
marks = [89, 85, 70, 60]
plt.pie(marks, labels = subjects, startangle = 90, autopct = "%1.1f%%") # for round numbers use "%1.0f%%"
plt.title("Student Marks Report")
plt.show()'''

# Histogram
'''A histogram is used to show the frequency distribution of numerical data by grouping values into intervals (bins).'''
'''import matplotlib.pyplot as plt
marks = [40, 50, 60, 70, 70, 80, 85, 90, 90, 95]
plt.hist(marks, bins=5, edgecolor="black")
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()'''

# Scatter plot
'''A scatter plot is used to show the relationship between two numerical variables using dots.'''
'''import matplotlib.pyplot as plt
hours = [1, 2, 3, 4, 5, 6, 7, 8]
marks = [45, 50, 55, 60, 65, 70, 78, 85]
plt.scatter(hours, marks)
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()'''

# Box plot
'''A box plot is used to display the distribution of data using minimum, maximum, median, quartiles and outliers.'''
'''import matplotlib.pyplot as plt
marks = [45, 50, 52, 55, 60, 62, 65, 68, 70, 72, 75, 80, 95]
plt.title("Box Plot of Marks")
plt.boxplot(marks)
plt.ylabel("Marks")
plt.show()'''

# Box plot example to compare 2 classes marks
'''import matplotlib.pyplot as plt
class_A = [45, 50, 52, 55, 60, 62, 65, 68, 70]
class_B = [40, 55, 60, 65, 70, 75, 80, 85, 95]
plt.boxplot([class_A, class_B], tick_labels=["Class A", "Class B"])
plt.title("Comparison of Class Marks")
plt.ylabel("Marks")
plt.show()'''

# Heatmap
'''A heatmap is used to represent data using different colours to show high and low values.'''
'''import matplotlib.pyplot as plt
import numpy as np
data = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]])
plt.imshow(data, cmap="hot")
plt.colorbar()
plt.title("heatmap")
plt.show()'''

# Subplots
'''Subplots are used to display multiple graphs in a single figure for easy comparision.'''
'''import matplotlib.pyplot as plt
x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 30, 25]
fig, axes = plt.subplots(2, 3, figsize=(18, 12))


# Line plot
axes[0, 0].plot(x, y)
axes[0, 0].set_title("Line Plot")

# Bar graph
axes[0, 1].bar(x, y)
axes[0, 1].set_title("Bar Graph")

# Scatter plot
axes[1, 0].scatter(x, y)
axes[1, 0].set_title("Scatter Plot")

# Histogram
axes[1, 1].hist(y, bins=5)
axes[1, 1].set_title("Histogram")

#pie chart
axes[0, 2].pie(
    x,
    labels=y,
    autopct="%1.1f%%",
    startangle=90
)
axes[0, 2].set_title("Programming Language Usage")

#bar graph - horizantal
axes[1, 2].bar(x, y)
axes[1, 2].set_title("Bar Graph")

plt.tight_layout()
plt.show()'''

# Complete example
'''import matplotlib.pyplot as plt
months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [100, 120, 150, 130, 180]

fig, axes = plt.subplots(2, 2, figsize=(10, 8))

# Line plot
axes[0, 0].plot(months, sales, marker="o")
axes[0, 0].set_title("Monthly Sales")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Sales")

# Bar graph
axes[0, 1].bar(months, sales)
axes[0, 1].set_title("Sales Comparison")

# Scatter plot
axes[1, 0].scatter(sales, [1, 2, 3, 4, 5])
axes[1, 0].set_title("Sales Scatter Plot")

# Histogram
axes[1, 1].hist(sales, bins=4, edgecolor="black")
axes[1, 1].set_title("Sales Distribution")

plt.tight_layout()
plt.show()'''

# Customization 
'''import matplotlib.pyplot as plt
months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [100, 120, 150, 130, 180]

fig, axes = plt.subplots(2, 2, figsize=(10, 8))

# Line plot
axes[0, 0].plot(
    months,
    sales,
    color="blue",
    linestyle="--",
    marker="o",
    linewidth=2,
    label="Sales"
)

axes[0, 0].set_title("Monthly Sales")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Sales")

# Legend
axes[0, 0].legend()

# Grid
axes[0, 0].grid(True)

# Bar graph
axes[0, 1].bar(
    months,
    sales,
    color="green"
)
axes[0, 1].set_title("Sales Comparison")
axes[0, 1].set_xlabel("Month")
axes[0, 1].set_ylabel("Sales")

# Scatter plot
axes[1, 0].scatter(
    sales,
    [1, 2, 3, 4, 5],
    color="red",
    marker="*"
)
axes[1, 0].set_title("Sales Scatter Plot")
axes[1, 0].set_xlabel("Sales")
axes[1, 0].set_ylabel("Value")

# Histogram
axes[1, 1].hist(
    sales,
    bins=4,
    color="orange",
    edgecolor="black"
)
axes[1, 1].set_title("Sales Distribution")
axes[1, 1].set_xlabel("Sales")
axes[1, 1].set_ylabel("Frequency")

plt.tight_layout()
plt.show()'''