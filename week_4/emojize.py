# importing emoji
import emoji 
# taking input as string
text = input("Input : ")
# emojize and store in a variable
output = emoji.emojize(text, language = "alias")
# printing
print("Output : ",output)