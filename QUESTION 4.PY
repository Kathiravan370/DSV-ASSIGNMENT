print("Kathiravan-24BAD057")
import numpy as np
print("Q4 Sparse Interaction Analysis")
interactions = np.array([[0, 0, 5, 0],
                         [1, 0, 0, 0],
                         [0, 0, 0, 3],
                         [4, 0, 0, 0]])
zero_count = np.sum(interactions == 0)
total_elements = interactions.size
sparsity_percentage = (zero_count / total_elements) * 100
row_sum = interactions.sum(axis=1, keepdims=True)
normalized_matrix = np.divide(interactions, row_sum, where=row_sum!=0)
top_interaction = interactions.argmax(axis=1)
print("Sparsity Percentage:", sparsity_percentage)
print("Normalized Matrix:\n", normalized_matrix)
print("Top Interaction Index:", top_interaction)