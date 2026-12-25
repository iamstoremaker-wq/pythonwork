total_chores = 4
original_count = total_chores
print(f"You have {original_count} chores to finish today!\n")

completed_count = 0
chore_num = 1

while chore_num <= total_chores:

    if chore_num == 1: next_chore = "Make your bed"
    elif chore_num == 2:next_chore = "feed the pet"
    elif chore_num == 3: next_chore ="Take out the trash"
    else: next_chore = "Wash the dishes"

    answer = input(f"Have you finished: {next_chore}?  (yes/no)")

    if answer == "yes":
        completed_count +=1
        chore_num +=1
        print("Great Job! Choe completed.")
    else:
        print("okay, finish it and check again!")
        print("chores remaining:, total_chores - complete_count")
        print()

        print("====All Chores Complete!====")
        print("Great work finishing your entire checklist today\n")
        print("Now Let's safely peek at an infinite loop........")
        test_value = 0
        safety_counter = 0
        while test_value <= 0:
            print("This condition never changes,so this would run forever!")
            safety_counter +=1 
            if safety_counter == 3:
                print("(Stopping here on purpose = a real infinite loop never stops on its owm!)")
                break
            print("\n===== Chore Checklist Summary =====")
            print("Chores Assigned today:", original_count)
            print("chores completed:", completed_count)
            print("chores remaining :",total_chores - completed_count)
