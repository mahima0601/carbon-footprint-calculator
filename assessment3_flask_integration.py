# main.py
# 🌟 Carbon Footprint Calculator 🌟
# Author: Maulik Miyani
# Group Members:
#   🔹 Maulik Miyani
#   🔹 Andre Lenon
#   🔹 Mahima Prajapati

from assessment3_backend import calculate_footprint, save_progress, get_last_results
from assessment3_visualization import create_chart


# ============================
# Function to validate numeric input
# ============================
def get_float_input(prompt):
    """
    Function: get_float_input
    Purpose: Prompt the user for a positive numeric value
    Parameters:
        prompt (str): The message to show the user
    Returns:
        float: A validated positive number entered by the user
    Authors:
        🔹 Maulik Miyani
        🔹 Andre Lenon
        🔹 Mahima Prajapati
    """
    while True:
        try:
            value = float(input(prompt))  # Try to convert user input to float
            if value < 0:  # Check for negative numbers
                print("❌ Please enter a positive number.")  # Prompt again
                continue
            return value  # Return valid positive number
        except ValueError:
            # If input is not a number, show error and repeat
            print("❌ Invalid input. Please enter a numeric value.")


# ============================
# Main program
# ============================
def main():
    """
    Function: main
    Purpose: Main function to run the Carbon Footprint Calculator
    Authors:
        🔹 Maulik Miyani
        🔹 Andre Lenon
        🔹 Mahima Prajapati
    """

    # ----------------------------
    # Welcome message
    # ----------------------------
    print("""
🌿🌍 Welcome to the Carbon Footprint Calculator! 🌍🌿

This project is proudly developed by:
   🔹 Maulik Miyani
   🔹 Andre Lenon
   🔹 Mahima Prajapati

Here you can:
  ✅ Calculate your personal carbon emissions
  ✅ Get recommendations to reduce your footprint
  ✅ Track your past results

Let's start making our planet greener! 💚
""")

    # ----------------------------
    # Get user input with validation
    # ----------------------------
    transport = get_float_input("Enter transport distance (km): ")  # Input for transport
    electricity = get_float_input("Enter electricity usage (kWh): ")  # Input for electricity
    flights = get_float_input("Enter flight hours: ")  # Input for flights

    # ----------------------------
    # Calculate carbon footprint
    # ----------------------------
    emissions, total = calculate_footprint(transport, electricity, flights)  # Calculate emissions
    save_progress(emissions, total)  # Save the results for history

    # ----------------------------
    # Display individual results
    # ----------------------------
    print("\n--- Results ---")
    for k, v in emissions.items():
        print(f"{k.capitalize()}: {v:.2f} kg CO2")  # Show each emission category
    print(f"Total: {total:.2f} kg CO2")  # Show total emissions

    # ----------------------------
    # Provide recommendations based on thresholds
    # ----------------------------
    print("\n--- Recommendations ---")
    if emissions.get("transport", 0) > 100:  # Transport threshold
        print("→ Consider using public transport or carpooling.")
    if emissions.get("electricity", 0) > 200:  # Electricity threshold
        print("→ Reduce electricity usage or switch to renewable energy.")
    if emissions.get("flights", 0) > 300:  # Flight threshold
        print("→ Limit flights or buy carbon offsets.")
    if all(emissions.get(k, 0) <= limit for k, limit in zip(
            ["transport", "electricity", "flights"], [100, 200, 300])):
        print("→ Great job! Your footprint is under control.")

    # ----------------------------
    # Visualize emissions
    # ----------------------------
    if emissions:  # Check if emissions dictionary is not empty
        create_chart(emissions)  # Call chart creation function

    # ----------------------------
    # Show last saved records
    # ----------------------------
    history = get_last_results()  # Get previous results from storage
    if not history.empty:  # Check if history exists
        print("\n--- Last Records ---")
        print(history)  # Display last records


# ============================
# Run the program
# ============================
if __name__ == "__main__":
    main()  # Call main function to start program
