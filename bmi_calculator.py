def calculate_bmi(weight, height):
    """Calculates the Body Mass Index (BMI)."""
    return weight / (height ** 2)

def get_category(bmi):
    """Determines the weight category based on BMI value."""
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Normal weight"
    elif 25 <= bmi < 30:
        return "Overweight"
    else:
        return "Obese"

def main():
    print("--- Body Mass Index (BMI) Calculator ---")
    
    try:
        weight = float(input("Enter your weight in kg (e.g., 75): "))
        height = float(input("Enter your height in meters (e.g., 1.75): "))
        
        if weight <= 0 or height <= 0:
            print("Error: Weight and height must be positive numbers.")
            return

        bmi = calculate_bmi(weight, height)
        category = get_category(bmi)
        
        print(f"\nYour BMI is: {bmi:.2f}")
        print(f"Health category: {category}")
        
    except ValueError:
        print("Error: Please enter valid numeric values.")

if __name__ == "__main__":
    main()
    