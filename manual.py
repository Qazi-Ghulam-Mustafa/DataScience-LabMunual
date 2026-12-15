# # Example 16 Complete EDA using ggplot2

# # Install ggplot2 if not already installed
# # install.packages("ggplot2")

# library(ggplot2)


# # Histogram of Sepal Length by Species
# ggplot(iris, aes(x = Sepal.Length, fill = Species)) +geom_histogram(bins = 20, alpha = 0.7) +labs(
# title = "Distribution of Sepal Length",
# x = "Sepal Length",
# y = "Frequency"
# )+theme_minimal()


# # Boxplot of all measurements by species
# ggplot(iris, aes(x = Species, y = Petal.Length, fill = Species)) +geom_boxplot() +labs(
# title = "Petal Length by Species",
# x = "Species",
# y = "Petal Length"
# )+theme_minimal()


# # Scatter plot: Petal Length vs Petal Width
# ggplot(
# iris,
# aes(x = Petal.Length, y = Petal.Width, color = Species)
# )+geom_point(size = 3) +labs(
# title = "Petal Length vs Petal Width",
# x = "Petal Length",
# y = "Petal Width"
# )+theme_minimal()

# # Performed By Qazi Ghulam Mustafa (BSDS-2025-009) 



