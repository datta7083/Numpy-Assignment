# import numpy as np



# # 1. How do you create a NumPy array from the list [1, 2, 3, 4, 5]?
# q1 = np.array([1, 2, 3, 4, 5])
# print("Q1:", q1)
# # ******************************************

# # 2. What is the output of np.array([10, 20, 30, 40])[2]?
# q2 = np.array([10, 20, 30, 40])[2]
# print("Q2:", q2)
# # ******************************************

# # 3. Create a NumPy array containing integers from 1 to 10.
# q3 = np.arange(1, 11)
# print("Q3:", q3)
# # ******************************************

# # 4. Create a NumPy array containing five zeros.
# q4 = np.zeros(5)
# print("Q4:", q4)
# # ******************************************

# # 5. Create a 3 x 3 NumPy array containing only ones.
# q5 = np.ones((3, 3))
# print("Q5:\n", q5)
# # ******************************************

# # 6. What is the shape of np.array([[1, 2, 3], [4, 5, 6]])?
# q6 = np.array([[1, 2, 3], [4, 5, 6]]).shape
# print("Q6:", q6)
# # ******************************************

# # 7. What is the number of dimensions of np.array([[1, 2], [3, 4], [5, 6]])?
# q7 = np.array([[1, 2], [3, 4], [5, 6]]).ndim
# print("Q7:", q7)
# # ******************************************

# # 8. Given arr = np.array([10, 20, 30, 40, 50]), extract the elements from index 1 to index 3.
# arr8 = np.array([10, 20, 30, 40, 50])
# q8 = arr8[1:4]
# print("Q8:", q8)
# # ******************************************

# # 9. Given arr = np.array([1, 2, 3, 4, 5]), multiply every element by 10.
# arr9 = np.array([1, 2, 3, 4, 5])
# q9 = arr9 * 10
# print("Q9:", q9)
# # ******************************************

# # 10. Find the sum, mean, maximum, and minimum of np.array([12, 5, 8, 20, 15]).
# arr10 = np.array([12, 5, 8, 20, 15])
# print(
#     f"Q10: sum={np.sum(arr10)}, mean={np.mean(arr10)}, "
#     f"max={np.max(arr10)}, min={np.min(arr10)}"
# )
# # ******************************************

# # 11. Given arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]), extract only the even numbers.
# arr11 = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
# q11 = arr11[arr11 % 2 == 0]
# print("Q11:", q11)
# # ******************************************

# # 12. Sort np.array([5, 2, 8, 1, 9, 3]) in ascending order.
# arr12 = np.array([5, 2, 8, 1, 9, 3])
# q12 = np.sort(arr12)
# print("Q12:", q12)
# # ******************************************

# # 13. Find the indices of elements greater than 50 in np.array([10, 60, 30, 80, 45, 90]).
# arr13 = np.array([10, 60, 30, 80, 45, 90])
# q13 = np.where(arr13 > 50)[0]
# print("Q13:", q13)
# # ******************************************

# # 14. Reshape np.array([1, 2, 3, 4, 5, 6]) into a 2 x 3 array.
# arr14 = np.array([1, 2, 3, 4, 5, 6])
# q14 = arr14.reshape(2, 3)
# print("Q14:\n", q14)
# # ******************************************

# # 15. Given two arrays [1, 2, 3] and [4, 5, 6], perform element-wise addition, subtraction, multiplication, and division.
# a15 = np.array([1, 2, 3])
# b15 = np.array([4, 5, 6])
# print("Q15:")
# print("  Addition:", a15 + b15)
# print("  Subtraction:", a15 - b15)
# print("  Multiplication:", a15 * b15)
# print("  Division:", a15 / b15)
# # ******************************************

# # 16. Perform matrix multiplication on [[1, 2], [3, 4]] and [[5, 6], [7, 8]].
# a16 = np.array([[1, 2], [3, 4]])
# b16 = np.array([[5, 6], [7, 8]])
# q16 = a16 @ b16  # or np.matmul(a16, b16)
# print("Q16:\n", q16)
# # ******************************************

# # 17. Find the transpose of [[1, 2, 3], [4, 5, 6]].
# arr17 = np.array([[1, 2, 3], [4, 5, 6]])
# q17 = arr17.T
# print("Q17:\n", q17)
# # ******************************************

# # 18. Replace all values greater than 3 with 100 in np.array([1, 2, 3, 4, 5]).
# arr18 = np.array([1, 2, 3, 4, 5])
# arr18[arr18 > 3] = 100
# print("Q18:", arr18)
# # ******************************************

# # 19. Create a 5 x 5 array containing numbers from 1 to 25 and extract the second row and third column.
# arr19 = np.arange(1, 26).reshape(5, 5)
# second_row = arr19[1, :]
# third_col = arr19[:, 2]
# print("Q19:\n", arr19)
# print("  Second row:", second_row)
# print("  Third column:", third_col)
# # ******************************************

# # 20. Given [[10, 20, 30], [40, 50, 60], [70, 80, 90]], find the row sums, column sums, overall mean, and elements greater than 45.
# arr20 = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
# print("Q20:")
# print("  Row sums:", np.sum(arr20, axis=1))
# print("  Column sums:", np.sum(arr20, axis=0))
# print("  Overall mean:", np.mean(arr20))
# print("  Elements > 45:", arr20[arr20 > 45])
# # ******************************************

# # 21. Create a NumPy array containing all even numbers from 2 to 20.
# q21 = np.arange(2, 21, 2)
# print("Q21:", q21)
# # ******************************************

# # 22. Create a NumPy array containing 10 equally spaced values between 0 and 1.
# q22 = np.linspace(0, 1, 10)
# print("Q22:", q22)
# # ******************************************

# # 23. Given arr = np.array([3, 7, 2, 9, 4, 8]), find the index of the maximum value.
# arr23 = np.array([3, 7, 2, 9, 4, 8])
# q23 = np.argmax(arr23)
# print("Q23:", q23)
# # ******************************************

# # 24. Given arr = np.array([10, 20, 30, 40, 50]), reverse the array.
# arr24 = np.array([10, 20, 30, 40, 50])
# q24 = arr24[::-1]
# print("Q24:", q24)
# # ******************************************

# # 25. Find the unique values in np.array([1, 2, 2, 3, 4, 4, 5]).
# arr25 = np.array([1, 2, 2, 3, 4, 4, 5])
# q25 = np.unique(arr25)
# print("Q25:", q25)
# # ******************************************

# # 26. Count how many elements are greater than 25 in np.array([10, 30, 15, 40, 25, 50]).
# arr26 = np.array([10, 30, 15, 40, 25, 50])
# q26 = np.sum(arr26 > 25)
# print("Q26:", q26)
# # ******************************************

# # 27. Convert the following 1D array into a 3 x 3 array: np.array([1,2,3,4,5,6,7,8,9]).
# arr27 = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
# q27 = arr27.reshape(3, 3)
# print("Q27:\n", q27)
# # ******************************************

# # 28. Flatten the array [[1, 2], [3, 4], [5, 6]] into a 1D array.
# arr28 = np.array([[1, 2], [3, 4], [5, 6]])
# q28 = arr28.flatten()
# print("Q28:", q28)
# # ******************************************

# # 29. Concatenate np.array([1,2,3]) and np.array([4,5,6]).
# a29 = np.array([1, 2, 3])
# b29 = np.array([4, 5, 6])
# q29 = np.concatenate((a29, b29))
# print("Q29:", q29)
# # ******************************************

# # 30. Split np.array([1,2,3,4,5,6]) into three equal parts.
# arr30 = np.array([1, 2, 3, 4, 5, 6])
# q30 = np.split(arr30, 3)
# print("Q30:", q30)
# # ******************************************

# # 31. Find the standard deviation of np.array([10, 20, 30, 40, 50]).
# arr31 = np.array([10, 20, 30, 40, 50])
# q31 = np.std(arr31)
# print("Q31:", q31)
# # ******************************************

# # 32. Find the variance of np.array([2, 4, 6, 8, 10]).
# arr32 = np.array([2, 4, 6, 8, 10])
# q32 = np.var(arr32)
# print("Q32:", q32)
# # ******************************************

# # 33. Given arr = np.array([1, 2, 3, 4, 5]), calculate the cumulative sum.
# arr33 = np.array([1, 2, 3, 4, 5])
# q33 = np.cumsum(arr33)
# print("Q33:", q33)
# # ******************************************

# # 34. Given arr = np.array([1, 2, 3, 4, 5]), calculate the cumulative product.
# arr34 = np.array([1, 2, 3, 4, 5])
# q34 = np.cumprod(arr34)
# print("Q34:", q34)
# # ******************************************

# # 35. Replace all odd numbers with -1 in np.array([1,2,3,4,5,6,7]).
# arr35 = np.array([1, 2, 3, 4, 5, 6, 7])
# arr35[arr35 % 2 != 0] = -1
# print("Q35:", arr35)
# # ******************************************

# # 36. Find the maximum value in each row of [[1,5,3],[8,2,6],[4,9,7]].
# arr36 = np.array([[1, 5, 3], [8, 2, 6], [4, 9, 7]])
# q36 = np.max(arr36, axis=1)
# print("Q36:", q36)
# # ******************************************

# # 37. Find the minimum value in each column of [[5,2,8],[1,7,3],[6,4,9]].
# arr37 = np.array([[5, 2, 8], [1, 7, 3], [6, 4, 9]])
# q37 = np.min(arr37, axis=0)
# print("Q37:", q37)
# # ******************************************

# # 38. Create a 4 x 4 identity matrix using NumPy.
# q38 = np.eye(4)
# print("Q38:\n", q38)
# # ******************************************

# # 39. Generate a 3 x 3 matrix of random integers between 1 and 20.
# q39 = np.random.randint(1, 21, size=(3, 3))
# print("Q39:\n", q39)
# # ******************************************

# # 40. Given two NumPy arrays, find the elements that are common to both arrays.
# a40 = np.array([1, 2, 3, 4, 5])
# b40 = np.array([3, 4, 5, 6, 7])
# q40 = np.intersect1d(a40, b40)
# print("Q40:", q40)
# # ******************************************


# # ==============================================================================
# # Exercises (Student Matrix)
# # Note: Sample student matrix with columns [Age, Math, Science]
# # ==============================================================================
# print("\n--- Exercises ---")
# students = np.array([
#     [18, 85, 78],
#     [19, 92, 88],
#     [20, 76, 95],
#     [17, 88, 70],
#     [18, 95, 92],
# ])
# print("Sample students matrix [Age, Math, Science]:\n", students)
# # ******************************************

# # E1. Get the shape of the matrix.
# e1 = students.shape
# print("E1 (Shape):", e1)
# # ******************************************

# # E2. Find the average age of students.
# e2 = np.mean(students[:, 0])
# print("E2 (Average age):", e2)
# # ******************************************

# # E3. Extract the Math marks of all students.
# e3 = students[:, 1]
# print("E3 (Math marks):", e3)
# # ******************************************

# # E4. Find the highest Science mark.
# e4 = np.max(students[:, 2])
# print("E4 (Highest Science mark):", e4)
# # ******************************************

# # E5. Get the details of the student who scored more than 90 in Math.
# e5 = students[students[:, 1] > 90]
# print("E5 (Math > 90):\n", e5)
# # ******************************************

# # E6. Increase the Math marks of all students by 5.
# students_math_boosted = students.copy()
# students_math_boosted[:, 1] += 5
# print("E6 (Math marks + 5):\n", students_math_boosted)
# # ******************************************

# # E7. Find how many students are younger than 19.
# e7 = np.sum(students[:, 0] < 19)
# print("E7 (Students younger than 19):", e7)
# # ******************************************

# # E8. Calculate the average marks in each subject (column-wise mean).
# e8 = np.mean(students[:, 1:], axis=0)
# print("E8 (Average marks in [Math, Science]):", e8)
# # ******************************************

# # E9. Get the data of students who scored at least 80 in both subjects.
# e9 = students[(students[:, 1] >= 80) & (students[:, 2] >= 80)]
# print("E9 (Both subjects >= 80):\n", e9)
# # ******************************************

# # E10. Replace all Science marks below 75 with 0.
# students_science_updated = students.copy()
# students_science_updated[students_science_updated[:, 2] < 75, 2] = 0
# print("E10 (Science < 75 replaced with 0):\n", students_science_updated)
# # ******************************************
