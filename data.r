# Exploratory Data Analysis (EDA) - Iris Dataset

# 1. Load the Iris dataset
data(iris)

# View first few rows
head(iris)

# View last few rows
tail(iris)

Performed By Qazi Ghulam Mustafa (BSDS-2025-009) 

# Example 2
# Structure of the dataset
    str(iris)
# Dimensions: rows and columns
    dim(iris)
# Column names
    names(iris)
# Data types of columns
    sapply(iris, class)
# Performed By Qazi Ghulam Mustafa (BSDS-2025-009) 

# Example 3 Summary Statistics

# Basic statistical summary
summary(iris)
# Mean of numerical variables
sapply(iris[, 1:4], mean)
# Median of numerical variables
sapply(iris[, 1:4], median)
# Standard deviation
sapply(iris[, 1:4], sd)
# Variance

sapply(iris[, 1:4], var)
# Minimum values
sapply(iris[, 1:4], min)
# Maximum values
sapply(iris[, 1:4], max)
# Performed By Qazi Ghulam Mustafa (BSDS-2025-009) 

# Example 4  Checking Missing Value

# Number of missing values in each column
colSums(is.na(iris))
# Total number of missing values
sum(is.na(iris))

# Performed By Qazi Ghulam Mustafa (BSDS-2025-009) 

# Example 5. Check for Duplicate Records

# Number of duplicated rows
sum(duplicated(iris))
# Display duplicated rows
iris[duplicated(iris), ]

 # Performed By Qazi Ghulam Mustafa (BSDS-2025-009) 

Example 6. Frequency Distribution of Species

# Count observations for each species
table(iris$Species)

# Percentage distribution
prop.table(table(iris$Species)) * 100
# Bar plot of species
barplot(
table(iris$Species),
main = "Distribution of Iris Species",
xlab = "Species",
ylab = "Frequency"
)
 # Performed By Qazi Ghulam Mustafa (BSDS-2025-009) 

# Example: 7. Histograms

# Set plotting area
par(mfrow = c(2, 2))
# Sepal Length

hist(
iris$Sepal.Length,
main = "Distribution of Sepal Length",
xlab = "Sepal Length",
col = "lightblue",
border = "black"
)
# Sepal Width
hist(
iris$Sepal.Width,
main = "Distribution of Sepal Width",
xlab = "Sepal Width",
col = "lightgreen",
border = "black"
)
# Petal Length
hist(
iris$Petal.Length,
main = "Distribution of Petal Length",
xlab = "Petal Length",
col = "lightyellow",
border = "black"
)
# Petal Width
hist(
iris$Petal.Width,
main = "Distribution of Petal Width",
xlab = "Petal Width",
col = "lightpink",
border = "black"
)
# Reset plotting area
par(mfrow = c(1, 1))
 # Performed By Qazi Ghulam Mustafa (BSDS-2025-009) 


# 8. Boxplots - Detect Outliers

par(mfrow = c(2, 2))
boxplot(
iris$Sepal.Length,
main = "Boxplot - Sepal Length",
ylab = "Sepal Length"
)
boxplot(
iris$Sepal.Width,
main = "Boxplot - Sepal Width",
ylab = "Sepal Width"
)
boxplot(
iris$Petal.Length,
main = "Boxplot - Petal Length",
ylab = "Petal Length"
)
boxplot(
iris$Petal.Width,
main = "Boxplot - Petal Width",
ylab = "Petal Width"
)
par(mfrow = c(1, 1))

 # Performed By Qazi Ghulam Mustafa (BSDS-2025-009) 

# Example 9
boxplot(
Sepal.Length ~ Species,
data = iris,
main = "Sepal Length by Species",
xlab = "Species",
ylab = "Sepal Length"
)

boxplot(
Sepal.Width ~ Species,
data = iris,
main = "Sepal Width by Species",
xlab = "Species",
ylab = "Sepal Width"
)

boxplot(
Petal.Length ~ Species,
data = iris,
main = "Petal Length by Species",
xlab = "Species",
ylab = "Petal Length"
)

boxplot(
Petal.Width ~ Species,
data = iris,
main = "Petal Width by Species",
xlab = "Species",
ylab = "Petal Width"
)

 # Performed By Qazi Ghulam Mustafa (BSDS-2025-009) 

# Example 10
# Correlation matrix
cor(iris[, 1:4])


# Visualize correlation matrix
cor_matrix <- cor(iris[, 1:4])


image(
1:4,
1:4,
cor_matrix,
main = "Correlation Matrix",
xlab = "",
ylab = "",
axes = FALSE
)

axis(1, at = 1:4, labels = names(iris)[1:4])
axis(2, at = 1:4, labels = names(iris)[1:4])

 # Performed By Qazi Ghulam Mustafa (BSDS-2025-009) 

# 11. Scatter Plots

# Sepal Length vs Sepal Width
plot(
iris$Sepal.Length,
iris$Sepal.Width,
main = "Sepal Length vs Sepal Width",
xlab = "Sepal Length",
ylab = "Sepal Width",
pch = 19
)


# Petal Length vs Petal Width
plot(
iris$Petal.Length,
iris$Petal.Width,
main = "Petal Length vs Petal Width",
xlab = "Petal Length",
ylab = "Petal Width",
pch = 19
)
# Performed By Qazi Ghulam Mustafa (BSDS-2025-009) 

# Example 12 Scatter plot Matrix

pairs(
iris[, 1:4],
main = "Scatter Plot Matrix of Iris Dataset",
pch = 19
)

  # Performed By Qazi Ghulam Mustafa (BSDS-2025-009) 


# Example 13 Scatter plot by Matrix Speices 
 pairs(
iris[, 1:4],
main = "Iris Dataset - Scatter Plot Matrix",
pch = 19,
col = as.numeric(iris$Species)
)

  # Performed By Qazi Ghulam Mustafa (BSDS-2025-009) 

# Example 14. Species-wise Mean

aggregate(
iris[, 1:4],
by = list(Species = iris$Species),
FUN = mean
)
# Performed By Qazi Ghulam Mustafa (BSDS-2025-009) 

# 15. Species-wise Standard Deviation

aggregate(
iris[, 1:4],
by = list(Species = iris$Species),
FUN = sd
)

# Performed By Qazi Ghulam Mustafa (BSDS-2025-009) 

# 17. Final Dataset Summary

cat("Number of observations:", nrow(iris), "\n")
cat("Number of variables:", ncol(iris), "\n")
cat("Missing values:", sum(is.na(iris)), "\n")
cat("Duplicate rows:", sum(duplicated(iris)), "\n")


cat("\nSpecies distribution:\n")
print(table(iris$Species))


cat("\nCorrelation matrix:\n")
print(cor(iris[, 1:4]))

  # Performed By Qazi Ghulam Mustafa (BSDS-2025-009) 

    # =======================  Task 2 ==================================

    # Load required libraries
    library(dplyr)
    library(tidyr)
    library(ggplot2)

    num_students <- 40

    # Generate Dataset
    df <- data.frame(
    Roll_Number = sprintf("BSDS2025E%02d", 1:num_students),
    Introduction_to_Data_Science = sample(30:100, num_students, replace = TRUE),
    Networking = sample(35:100, num_students, replace = TRUE),
    Operating_System = sample(30:100, num_students, replace = TRUE),
    English = sample(35:100, num_students, replace = TRUE)
    )

    # Exploratory Data Analysis (EDA)

    # Calculate Total Marks and Average Score per student
    df <- df %>%
    mutate(
        Total_Marks = Introduction_to_Data_Science + Networking +
        Operating_System + English,
        Average_Score = Total_Marks / 4
    )

    # Calculate Subject-wise Summary Statistics
    subject_cols <- c(
    "Introduction_to_Data_Science", "Networking",
    "Operating_System", "English"
    )

    subject_stats <- data.frame(
    Subject = subject_cols,
    Mean = sapply(df[subject_cols], mean),
    Median = sapply(df[subject_cols], median),
    Std_Dev = sapply(df[subject_cols], sd)
    )

    cat("=== Subject-Wise Statistical Summary ===\n")
    print(subject_stats)

    # Top 3 Students based on Total Marks
    top_3_students <- df %>%
    arrange(desc(Total_Marks)) %>%
    slice(1:3) %>%
    select(Roll_Number, Total_Marks, Average_Score)

    cat("\n=== Top 3 Performing Students ===\n")
    print(top_3_students)

    # Failing Students (Score < 40 in AT LEAST ONE subject)
    failing_students <- df %>%
    filter(
        Introduction_to_Data_Science < 40 |
        Networking < 40 |
        Operating_System < 40 |
        English < 40
    ) %>%
    select(
        Roll_Number, Introduction_to_Data_Science,
        Networking, Operating_System, English
    )

    cat("\n=== Students Failing (Score < 40 in Any Subject) ===\n")
    print(failing_students)

    # 4. Data Visualizations

    # Graph 1: Top 3 Students Comparison
    ggplot(top_3_students,
        aes(x = reorder(Roll_Number, -Total_Marks),
            y = Total_Marks, fill = Roll_Number)) +
    geom_col(width = 0.5) +
    geom_text(aes(label = Total_Marks),
                vjust = -0.5, fontface = "bold") +
    labs(
        title = "Top 3 Students by Total Marks",
        x = "Roll Number",
        y = "Total Marks (Out of 400)"
    ) +
    theme_minimal() +
    theme(legend.position = "none")

    # Graph 2: Subject-wise Score Distribution
    df_long <- df %>%
    pivot_longer(
        cols = all_of(subject_cols),
        names_to = "Subject",
        values_to = "Score"
    )

    ggplot(df_long, aes(x = Subject, y = Score, fill = Subject)) +
    geom_boxplot(alpha = 0.7) +
    geom_hline(
        yintercept = 40,
        color = "red",
        linetype = "dashed",
        linewidth = 1
    ) +
    annotate(
        "text", x = 1, y = 43,
        label = "Passing Cutoff (40)",
        color = "red",
        fontface = "bold"
    ) +
    labs(
        title = "Score Distribution across Subjects",
        subtitle = "Dashed line indicates failure threshold (< 40)",
        x = "Subject",
        y = "Marks"
    ) +
    theme_bw() +
    theme(
        axis.text.x = element_text(angle = 15, hjust = 1),
        legend.position = "none"
    )
# Performed By Qazi Ghulam Mustafa (BSDS-2025-009)

# Create student dataset

students <- data.frame(
  Student_ID = c(
    "S01", "S02", "S03", "S04", "S05",
    "S06", "S06", "S07", "S08", "S09",
    "S10", "S11", "S12", "S13", "S14"
  ),

  Study_Hours = c(
    2, 4, NA, 3, 5,
    6, 6, 2, 40, 3,
    7, 1, 5, 4, 2
  ),

  Attendance_Percent = c(
    65, 80, 75, 70, 90,
    95, 95, 60, 85, NA,
    98, 50, 88, 82, 72
  ),

  Exam_Marks = c(
    52, 68, 61, 58, 78,
    85, 85, 48, 70, NA,
    92, 38, 76, 72, 55
  )
)

# Understand the Dataset

# Inspect the raw data first
head(students)

# View all records
print(students)

# Check the structure
str(students)

# Check the number of rows and columns
dim(students)

# Check column names
names(students)

# Summary Statistics
summary(students)

# For numerical variables
summary(
  students[
    c(
      "Study_Hours",
      "Attendance_Percent",
      "Exam_Marks"
    )
  ]
)

# Check Missing Values
is.na(students)

# A more useful method
colSums(is.na(students))

# Find Duplicate Records

# Check duplicate rows
duplicated(students)

# Count duplicates
sum(duplicated(students))

# Performed By Qazi Ghulam Mustafa (BSDS-2025-009)