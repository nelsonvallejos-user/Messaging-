filename = "message.txt"

try:
    with open(filename, "x") as file:
        print("File created successfully!")
except FileExistsError:
        print("Error: File already exists.")
        
while True:
        print("\n*** MENU ***")
        print("1. Send a message")
        print("2. View all messages")
        print("3. Exit")
        
        choice = input("Enter your choice (1-3): ")
        
        if choice == "1":
            message = input("Enter your message: ")
            try:
                with open(filename, "a") as file:
                    file.write(message + "\n")
                print("Message saved!")
            except Exception as e:
                print("Errror writing to file:", e)
                
        elif choice == "2":
            try:
                with open(filename, "r") as file:
                    messages = file.readlines()
                    if messages:
                        print("\n=== Messages ===")
                        for msg in messages:
                            print(msg.strip())
                            
                    else:
                        print("No messages found. ")
            except Exception as e:
                print("Error reading file:", e)
                
        elif choice == "3":
            print("Existing program...")
            break
        else:
            print("Invalid choice. Please try again!")
        