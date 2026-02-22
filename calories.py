def bmi(weight, height):
    new_height = height / 100
    total = weight / (new_height ** 2)
    return total

def bmr(sex, weight, height, age):
    if sex =="male":
        total = (10 * weight) + (6.25 * height) - (5 * age) + 5
    elif sex == "female":
        total = (10 * weight) + (6.25 * height) - (5 * age) - 161
    else:
        raise ValueError("sex must be 'male' or 'female'")
    return total

def effort(activity):
    multiplier = {
        "sedentary": 1.2, 
        "light": 1.375, 
        "moderate": 1.55, 
        "heavy": 1.725, 
        "athlete":1.9
        }

    if activity in multiplier:
        value = multiplier[activity]
        return value
    else:
        raise ValueError("Invalid Activity")

def tdee(bmr_value, multiplier_value):
    calories = bmr_value * multiplier_value
    return calories


def main():
    #creating a dictionary to store key and values that
    #the user will input, ex. 'age: 32' etc
    info = {}
    #dict that stores the values of the TotalDailyEnergyExpenditure
    
  

    print("welcome to the daily calories intake calcoulator\n"
     "please insert the following informations:\n")
    #getting the input and storing it in the dict info
    
    valid_sex = ["male", "female"]
    while True:
        sex = input("Sex: ").lower().strip()
        if sex in valid_sex:
            break
        else:
            print("invalid input.")
    info["sex"] = sex

    
    while True:
        try:
            age = int(input("Age: "))
            if 1 <= age <= 120:
                break
            else:
                print("input a valid age.")
        except ValueError:
                print("invalid: only numbers are allowed.")
                pass
    info["age"] = age

    while True:
        try:
            height = int(input("Height: "))
            if 100 <= height <= 250:
                break
            else:
                print("Input a valid height.")
        except ValueError:
            print("Invalid: only numbers are alowed.")
    info["height"] = height
    
    
    while True:
        try:
            weight = float(input ("Weight: ").replace(",", "."))
            if 30 <= weight <= 400:
                break
            else:
                print("Input a valid weight.")
        except ValueError:
            print("Invalid: only numbers are alowed.")
    info["weight"] = weight


    
    #printing the info to give the user a view of his infos
    #print(info) in the future ill implement a review so the users can choose if the info
    #are correct or not, if not a loop is needed to restart the program

    ui_value = {
        "1": "sedentary",
        "2": "light",
        "3": "moderate",
        "4": "heavy",
        "5": "athlete\n"
        }
    while True:
            activity = input(
            "Whats your level of activity?\n"
            "1 for sedentary\n"
            "2 for light\n"
            "3 for moderate\n"
            "4 for heavy\n"
            "5 for athlete.\n"
            ).strip()

            if activity in ui_value:
                multiplier_value = effort(ui_value[activity])
                break
            else:
                print("Invalid: only choose the given selections")
            
          
    usr_bmi = bmi(weight, height)
    usr_bmr = bmr(sex, weight, height, age)
    usr_tdee = tdee(usr_bmr, multiplier_value)

    categories = [
        (18.5, "underweight"),
        (25, "healthy weight"),
        (30, "overweight"),
        (35, "class 1 obesity"),
        (40, "class 2 obesity"),
        (float("inf"), "class 3 obesity")
    ]

    for limit, label in categories:
        if usr_bmi < limit:
            bmi_category = label
            break

    print(f"BMI: {bmi_category}")
    print(f"BMR: {usr_bmr:.0f} kcal/day")
    print(f"TDEE: {usr_tdee:.0f} kcal/day")


if __name__ == "__main__":
    main()