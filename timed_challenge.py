# Timed Challenge Question:
# Remove Duplicates (Keep Order)
# Return the values in the order they first appeared, without duplicates.
# Input: ["apple", "banana", "apple", "kiwi", "banana"]
# Output: ["apple", "banana", "kiwi"]

def remove_duplicates_keep_order(items):
    seen = set()
    result = []

    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)

    return result


# -------- TESTS --------
print(remove_duplicates_keep_order(["apple", "banana", "apple", "kiwi", "banana"]))
print(remove_duplicates_keep_order([]))
print(remove_duplicates_keep_order(["a", "a", "a"]))




"""
For this timed challenge, I chose to use a set along with a list to remove duplicates while keeping the original order. 
The main reason I picked this approach is because sets are very good at tracking unique values, while lists are good 
for keeping things in order. By combining the two, I was able to solve the problem in a simple and efficient way.

The time limit definitely affected how I approached the problem. Instead of trying to come up with something complex, 
I focused on using data structures I already felt comfortable with. I knew that checking if an item exists in a set 
is fast, so it made sense to use it to track which values I had already seen. Then I used a list to store the final 
result in the correct order.

One trade-off with this solution is that it uses extra memory since it stores values in both a set and a list. 
However, under time pressure, this felt like the best choice because it made the code easier to write, read, 
and test. I also avoided using any advanced tricks so I could reduce the chance of bugs.

Overall, this problem showed me how important it is to choose the right data structure quickly during a timed task. 
Using the correct structure made the solution straightforward and helped me stay calm while working under a deadline.
"""
