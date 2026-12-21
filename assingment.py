# #number 2

# numbers = [10,20,30,40,50]

# #change the second item to 25
# numbers[1] = 25
# print(numbers)

# #Add 60 to the end of the list
# numbers.append(60)
# print(numbers)

# #insert 5 at the beginning of the list
# numbers.insert(0, 5)
# print(numbers)
# scores=[88,92,75,88,90,88]
# print(len(scores)) #check the length of the list
# #number of times 88 appears in the list
# print(scores.count(88))

# print(scores.index(75)) #find the index of 75 in the list
# scores.sort(reverse=True) #sort the list in descending order
# print(scores)

# num = [1,2,3,4,5,6,7,8,9,10]
# even_numbers = [2,4,6,8,10]
# print(even_numbers)
# #print(even_numbers*even_numbers) #print the list of even numbers multiplied by itself

# even_num = num[1:10:4] #get every second number in the list
# print(even_num) #print the list of even numbers

# for num in even_numbers:
#     print(num*num) #print the square of each even number in the list

# # names = []
# # name=input("enter a name: ")
# # name=input("enter a name: ")
# # name=input("enter a name: ")
# # name=input("enter a name: ")
# # name=input("enter a name: ")
# # print(names)

# names = []
# for i in range(5):
#     name = input("Enter a name: ")
#     names.append(name)
# print(names) #print the list of names    
# print(names[::-1]) #print the list of names in reverse order


# SECTION B: PRACTICAL QUESTIONS
# Create a list called students containing the names of five students. Print the list.
# Given the list below:
# fruits = ["Apple", "Banana", "Orange", "Mango", "Pineapple"]
# Write Python statements to:
# Print the first fruit.
# Print the third fruit.
# Print the last fruit.
# Print the second-to-last fruit.
# Create a list called numbers containing the following values: 10, 20, 30, 40, 50. Change the second item to 25 and print the updated list.
# Given:
# colors = ["Red", "Blue", "Green"]
# Use append() to add "Yellow" to the list.
# Given:
# subjects = ["English", "Mathematics", "Biology"]
# Use insert() to add "Physics" at index 1.
# Given:
# animals = ["Dog", "Cat", "Bird", "Fish"]
# Use remove() to remove "Cat" from the list.
# Create a list of six numbers and use pop() to remove the last item. Print the removed
#  item and the updated list.
# Given:
# 

# Write Python statements to:
# Find the length of the list.
# Count how many times 78 appears.
# Find the index of 90.
# Given:
# numbers = [45, 12, 89, 34, 7, 56]
# Use sort() to arrange the numbers in ascending order and then descending order.
# Given:
# names = ["David", "John", "Peter", "David", "James"]
# Use the count() method to find how many times "David" appears.
# SECTION C: APPLICATION AND CHALLENGE QUESTIONS
# Create a list containing the numbers from 1 to 10. Use list slicing to display only the first five numbers.
# Given:
# letters = ["A", "B", "C", "D", "E", "F"]
# Write Python statements to:
# Display the first three letters.
# Display the last three letters.
# Display the list in reverse order using slicing.


students = ["Alice", "Bob", "Charlie", "David", "Eva","henry"]
print(students) #print the list of students
fruits = ["Apple", "Banana", "Orange", "Mango", "Pineapple"]
print(fruits[0])  # Print the first fruit
print(fruits[2])  # Print the third fruit
print(fruits[-1])  # Print the last fruit
print(fruits[-2])  # Print the second-to-last fruit
numbers=[10,20,30,40,50]
# Change the second item to 25 and print the updated list
numbers[1] = 25
print(numbers)  # Print the updated list
colors = ["Red", "Blue", "Green"]
colors.append("Yellow")
print(colors)  # Print the updated list of colors
subjects = ["English", "Mathematics", "Biology"]
subjects.insert(1, "Physics")
print(subjects)  # Print the updated list of subjects
animals = ["Dog", "Cat", "Bird", "Fish"]
animals.remove("Cat")
print(animals)  # Print the updated list of animals 
numbers=[20,30,40,50,60,70]
removed_item = numbers.pop()  # Remove the last item
print("Removed item:", removed_item)  # Print the removed item
print("Updated list:", numbers)  # Print the updated 
scores = [45, 78, 90, 65, 88, 78]
#find the length of  list
print(len(scores))  # Find the length of the list
print(scores.count(78))  # Count how many times 78 appears
print(scores.index(90))  # Find the index of 90
numbers = [45, 12, 89, 34, 7, 56]
numbers.sort()  # Sort in ascending order
print("Ascending order:", numbers)  # Print the sorted list
numbers.sort(reverse=True)  # Sort in descending order
print("Descending order:", numbers)  # Print the sorted list
names = ["David", "John", "Peter", "David", "James"]
print(names.count("David"))  # Count how many times "David" appears
numbers=[1,2,3,4,5,6,7,8,9,10]
print(numbers[0:5])  # Display only the first five numbers 
letters = ["A", "B", "C", "D", "E", "F"]
print(letters[0:3])  # Display the first three letters
print(letters[-3:])  # Display the last three letters
print(letters[::-1])  # Display the list in reverse order using slicing

