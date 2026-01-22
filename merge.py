#Tech Interview Prep: Merging Customer Data for Market Analysis.


# This line defines a function that merges customerData2 into customerData1 in-place.
def merge_customer_data(customerData1, m, customerData2, n):
    # This line sets i to the last real index in customerData1 (before the zeros).
    i = m - 1
    # This line sets j to the last index in customerData2.
    j = n - 1
    # This line sets k to the last index in customerData1 (full length).
    k = m + n - 1

    # This line runs a loop until all items from customerData2 are placed.
    while j >= 0:
        # This line checks if customerData1 has items left and its item is bigger than customerData2's item.
        if i >= 0 and customerData1[i] > customerData2[j]:
            # This line copies the bigger value from customerData1 into position k.
            customerData1[k] = customerData1[i]
            # This line moves i one step left.
            i -= 1
        # This line handles the case where customerData2's value should be placed.
        else:
            # This line copies the value from customerData2 into position k.
            customerData1[k] = customerData2[j]
            # This line moves j one step left.
            j -= 1

        # This line moves k one step left after placing a value.
        k -= 1

    # This line returns customerData1 (even though it is already changed in-place).
    return customerData1


# This line runs the code only when the file is executed directly.
if __name__ == "__main__":
    # This line creates Example 1 input for customerData1.
    customerData1 = [101, 104, 107, 0, 0, 0]
    # This line sets m to the number of real items in customerData1.
    m = 3
    # This line creates Example 1 input for customerData2.
    customerData2 = [102, 105, 108]
    # This line sets n to the number of items in customerData2.
    n = 3
    # This line prints the merged result for Example 1.
    print(merge_customer_data(customerData1, m, customerData2, n))

    # This line creates Example 2 input for customerData1.
    customerData1 = [103]
    # This line sets m for Example 2.
    m = 1
    # This line creates Example 2 input for customerData2.
    customerData2 = []
    # This line sets n for Example 2.
    n = 0
    # This line prints the merged result for Example 2.
    print(merge_customer_data(customerData1, m, customerData2, n))
