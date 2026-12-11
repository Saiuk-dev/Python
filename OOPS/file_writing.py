#python writing files
employees = ["Eugene", "Squidward", "Spongebob", "Patrick"]
#txt_data = "Khabib"

file_path = "Output.txt"

with open(file_path,"a") as file:
    for i in employees:
        file.write(i+"\n")
    print(f"txt file '{file_path}' Was created")