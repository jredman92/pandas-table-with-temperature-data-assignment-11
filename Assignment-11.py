"""
Lab Assignment 11: Pandas Table with Temperature Data
Submitted by Jaymie Redman
Submitted: December 3, 2025

Assignment 11: Uses pandas to display a table of average temperatures by day
and hour. Converts units as needed, shows missing data as "---", and allows
sensor filtering.

Assignment 10: Adds the ability to load a temperature CSV file, choose units,
convert units, and display summary statistics for the dataset.

Assignment 9: This assignment adds the ability to load a temperature data file.
The program reads the CSV, filters out non-temperature entries, stores the
cleaned data in the TempDataset object, reports how many samples were loaded,
and lets the user name the dataset.

Assignment 8: This project defines a class to manage temperature data. It
includes placeholder methods for loading data, calculating statistics, and
tracking the number of TempDataset objects created. A unit test is provided to
verify the class and methods work as expected.

Assignment 7: This assignment introduces two methods (in detail).
print_filter() - prints a list of sensors that are active and inactive.
change_filter() - allows a user to activate a sensor or deactivate it.
The change_filter() is initiated through the menu prompt #3 choice.
The change_filter() method will print the filter list showing active or
inactive states, and it will allow the user to turn a sensor on or off.

Assignment 6: Bubble sort a sensor list but using recursion. Use a test case
as provided (similar to assignment 5, but with reference to the sensor list
information from assignment 4).

Assignment 5: A separate recursion assignment (as another project; see
assignment 5)

Assignment 4: Creating a Sensor List and Filter List using a dictionary and
list comprehensions.

Assignment 3: Adds a menu interface for the user, which prompts them to select
different options.

Assignment 2: This assignment adds code to prompt the user for a temperature
in Celsius and then converts that temperature to a specified different
temperature unit.

Assignment 1: This program demonstrates printing lines of text to the screen
"""
import pandas as pd
import math

UNITS = {
    0: ("Celsius", "C"),
    1: ("Fahrenheit", "F"),
    2: ("Kelvin", "K")
}

DAYS = {
    0 : "SUN",
    1 : "MON",
    2 : "TUE",
    3 : "WED",
    4 : "THU",
    5 : "FRI",
    6 : "SAT"
}

HOURS = {
    0 : "Mid-1AM  ",
    1 : "1AM-2AM  ",
    2 : "2AM-3AM  ",
    3 : "3AM-4AM  ",
    4 : "4AM-5AM  ",
    5 : "5AM-6AM  ",
    6 : "6AM-7AM  ",
    7 : "7AM-8AM  ",
    8 : "8AM-9AM  ",
    9 : "9AM-10AM ",
    10 : "10AM-11AM",
    11 : "11AM-NOON",
    12 : "NOON-1PM ",
    13 : "1PM-2PM  ",
    14 : "2PM-3PM  ",
    15 : "3PM-4PM  ",
    16 : "4PM-5PM  ",
    17 : "5PM-6PM  ",
    18 : "6PM-7PM  ",
    19 : "7PM-8PM  ",
    20 : "8PM-9PM  ",
    21 : "9PM-10PM ",
    22 : "10PM-11PM",
    23 : "11PM-MID ",
}

current_unit = 0

def print_header():
    """Print project title and name"""
    print()
    print("STEM Center Temperature Project")
    print("Jaymie Redman")


def convert_units(celsius_value, units):
    """Convert Celsius to specified units"""
    if units == 0:
        return celsius_value
    elif units == 1:
        return (celsius_value * 1.8) + 32
    elif units == 2:
        return celsius_value + 273.15
    else:
        return None


def print_menu():
    """Print the main menu"""
    print()
    print("Main Menu")
    print("---------")
    print("1 - Process a new data file")
    print("2 - Choose units")
    print("3 - Edit room filter")
    print("4 - Show summary statistics")
    print("5 - Show temperature by date and time")
    print("6 - Show histogram of temperatures")
    print("7 - Quit")
    print()


def recursive_sort(list_to_sort, key, n=None):
    """Recursively sort list_to_sort by the given key index"""
    if n is None:
        n = len(list_to_sort)
    if n == 1:
        return list_to_sort
    for i in range(n - 1):
        if list_to_sort[i][key] > list_to_sort[i + 1][key]:
            list_to_sort[i], list_to_sort[i + 1] = (list_to_sort[i + 1],
                                                    list_to_sort[i])
    return recursive_sort(list_to_sort, key, n - 1)


def print_filter(sensor_list, filter_list):
    """Print [ACTIVE] or toggle it off"""
    print()
    for room_number, room_name, sensor_num in recursive_sort(sensor_list,
                                                             0):
        status = "[ACTIVE]" if sensor_num in filter_list else ""
        print(f"{room_number}: {room_name} {status}")
    print()


def change_filter(sensor_list, filter_list):
    """Allow user to toggle sensors on or off"""
    while True:
        print_filter(sensor_list, filter_list)
        choice = input("Type the sensor to toggle (e.g. 4201) or x to end: ")
        if choice.lower() == 'x':
            break
        matched = [sensor_num for room, name, sensor_num in sensor_list if room
                   == choice]
        if matched:
            sensor_num = matched[0]
            if sensor_num in filter_list:
                filter_list.remove(sensor_num)
            else:
                filter_list.append(sensor_num)
        else:
            print("Invalid Sensor")


def new_file(dataset):
    """Prompt user to load a new dataset and set its name."""
    filename = input("Please enter the filename of the new dataset: ")
    if dataset.process_file(filename):
        print(f"Loaded {dataset.get_loaded_temps()} samples.")
        while True:
            try:
                name_input = input("\nPlease provide a 3 to 20 character "
                                   "name for the dataset: ")
                dataset.name = name_input
                break
            except ValueError:
                print("Bad name! Must enter good name!")
    else:
        print("Unable to load.")


def choose_unit():
    """Prompt the user to select a temperature unit and update current_unit."""
    global current_unit
    
    print(f"\nCurrent unit in {UNITS[current_unit][0]}")
    print("\nChoose new unit:")
    for key in UNITS:
        print(f"{key} - {UNITS[key][0]}")
    print()
    user_input = input("Which unit? ")
    try:
        users_choice = int(user_input)
    except ValueError:
        print("*** Please enter a number only ***\n")
        choose_unit()
    else:
        if users_choice in UNITS:
            current_unit = users_choice
            return users_choice
        else:
            print("*** Please choose unit from the list ***\n")
            choose_unit()


def print_summary_statistics(dataset, filter_list):
    """Print summary statistics for the dataset"""
    stats = dataset.get_summary_statistics(filter_list)
    if stats is None:
        print(
            "Please load data file and make sure at least one sensor is "
            "active")
    else:
        min_temp, max_temp, avg_temp = stats
        print(f"\nSummary statistics for {dataset.name}")
        print(f"Minimum Temperature: {min_temp:.2f} {UNITS[current_unit][1]}")
        print(f"Maximum Temperature: {max_temp:.2f} {UNITS[current_unit][1]}")
        print(f"Average Temperature: {avg_temp:.2f} {UNITS[current_unit][1]}")


def print_temp_by_day_time(dataset, filter_list):
    """Print average temperatures by day and hour while displaying missing
    data as '---'."""
    if not dataset.get_loaded_temps():
        print("No data loaded.")
        return

    print("\nAverage Temperatures for", dataset.name)
    print("Units are in", UNITS[current_unit][0])

    table = {}
    for day_num, day_name in DAYS.items():
        temps = []
        for hour in range(24):
            avg = dataset.get_avg_temperature_day_time(filter_list, day_num,
                                                       hour)
            if avg is None:
                temps.append("---")
            else:
                temps.append(round(convert_units(avg, current_unit), 1))
        table[day_name] = temps
    
    df = pd.DataFrame(table, index=list(HOURS.values()))
    print(df)
        

class TempDataset:
    temp_dataset_value = 0
    
    def __init__(self):
        """Initialize a new TempDataset object."""
        self._data_set = []
        self._name = "Unnamed"
        TempDataset.temp_dataset_value += 1
    
    @property
    def name(self):
        """Return the current name."""
        return self._name
    
    @name.setter
    def name(self, new_name):
        """Set a name if it meets length requirements."""
        if 3 <= len(new_name) <= 20:
            self._name = new_name
        else:
            raise ValueError
        
    def process_file(self, filename):
        """Load csv file."""
        try:
            with open(filename, "r") as file:
                self._data_set = []
                for line in file:
                    try:
                        lines = line.strip().split(",")
                        lines[0] = int(lines[0])
                        lines[1] = math.floor(float(lines[1]) * 24)
                        lines[2] = int(lines[2])
                        if lines[3] != "TEMP":
                            continue
                        lines[4] = float(lines[4])
                        temp_tuple = lines[0], lines[1], lines[2], lines[4]
                        self._data_set.append(temp_tuple)
                    except ValueError:
                        continue
            return True
        except FileNotFoundError:
            return False
    
    def get_summary_statistics(self, filter_list):
        """Show Summary statistics"""
        temps = [convert_units(temp[3], current_unit) for temp in self._data_set
                 if temp[2] in filter_list]
        if not temps:
            return None
        return min(temps), max(temps), sum(temps) / len(temps)
    
    def get_avg_temperature_day_time(self, filter_list, day, time):
        """Return average temperature of day/time."""
        if not self._data_set or not filter_list or all(
            temp[2] not in filter_list for temp in self._data_set):
            return None
        
        temps = [
            temp[3] for temp in self._data_set
            if temp[2] in filter_list and temp[0] == day and temp[1] == time
        ]
        
        if not temps:
            return None
        
        return sum(temps) / len(temps)
    
    def get_num_temps(self, filter_list, lower_bound, upper_bound):
        """Return a count of temperatures."""
        return None
    
    def get_loaded_temps(self):
        """Return loaded temperatures."""
        if self._data_set:
            return len(self._data_set)
        else:
            return None
    
    @classmethod
    def get_num_objects(cls):
        """Return total number of TempDataset objects created."""
        return cls.temp_dataset_value


def main():
    """Run the STEM Center Temperature Project.

    Initializes sensors and filter list, prints the header, and displays
    the main menu. Handles user choices to load data, change units,
    edit filters, and display statistics.
    """
    sensors = {
        "4213": ("STEM Center", 0),
        "4201": ("Foundations Lab", 1),
        "4204": ("CS Lab", 2),
        "4218": ("Workshop Room", 3),
        "4205": ("Tiled Room", 4),
        "Out": ("Outside", 5),
    }
    
    sensor_list = [(key, sensors[key][0], sensors[key][1]) for key in sensors]
    filter_list = [sensor[2] for sensor in sensor_list]
    print_header()
    
    while True:
        print_menu()
        try:
            choice = int(input("What is your choice? "))
            if choice == 1:
                new_file(current_set)
                print(f"Loaded temperatures: {current_set.get_loaded_temps()}")
            elif choice == 2:
                choose_unit()
            elif choice == 3:
                change_filter(sensor_list, filter_list)
            elif choice == 4:
                print_summary_statistics(current_set, filter_list)
            elif choice == 5:
                print_temp_by_day_time(current_set, filter_list)
            elif choice == 6:
                print("Print Histogram Function Called")
            elif choice == 7:
                print("Thank you for using the STEM Center Temperature Project")
                break
            else:
                print(
                    "Invalid Choice, please enter an integer between 1 and 7.")
        except ValueError:
            print("*** Please enter a number only ***")
        
        if current_set.get_loaded_temps():
            print("Data is loaded.")
        else:
            print("Data is not loaded.")


if __name__ == "__main__":
    current_set = TempDataset()
    main()

r"""
C:\Users\jredm\PycharmProjects\PythonProject\.venv\Scripts\python.exe C:\Users\jredm\PycharmProjects\PythonProject\Assignments\Assignment-11.py

STEM Center Temperature Project
Jaymie Redman

Main Menu
---------
1 - Process a new data file
2 - Choose units
3 - Edit room filter
4 - Show summary statistics
5 - Show temperature by date and time
6 - Show histogram of temperatures
7 - Quit

What is your choice? 1
Please enter the filename of the new dataset: Temperatures_2025-11-07.csv
Loaded 11724 samples.

Please provide a 3 to 20 character name for the dataset: Test Week
Loaded temperatures: 11724
Data is loaded.

Main Menu
---------
1 - Process a new data file
2 - Choose units
3 - Edit room filter
4 - Show summary statistics
5 - Show temperature by date and time
6 - Show histogram of temperatures
7 - Quit

What is your choice? 5

Average Temperatures for Test Week
Units are in Celsius
            SUN   MON   TUE   WED   THU   FRI   SAT
Mid-1AM    21.1  20.6  21.7  21.5  21.0  21.1  19.8
1AM-2AM    21.1  20.5  21.6  21.5  20.9  21.1  19.9
2AM-3AM    21.1  20.4  21.5  21.4  20.9  21.1  19.8
3AM-4AM    21.1  20.4  21.4  21.3  20.8  21.0  19.8
4AM-5AM    21.1  20.4  21.4  21.2  20.8  21.0  19.9
5AM-6AM    21.0  20.2  21.4  21.2  20.7  20.8  19.8
6AM-7AM    20.9  19.9  21.3  21.0  20.6  20.6  19.8
7AM-8AM    20.7  20.0  21.1  20.9  20.6  20.5  19.9
8AM-9AM    20.6  20.2  21.2  20.8  20.7  20.3  19.9
9AM-10AM   20.9  21.1  22.0  20.9  21.2  20.2  20.2
10AM-11AM  21.2  21.9  22.8  21.5  22.1  20.4  20.6
11AM-NOON  21.5  22.6  23.4  22.2  22.7  20.7  20.8
NOON-1PM   21.6  23.0  23.9  22.6  23.0  21.0  21.0
1PM-2PM    21.7  23.3  24.0  23.1  23.2  21.0  21.0
2PM-3PM    21.9  23.6  24.2  23.5  23.3  21.1  21.0
3PM-4PM    21.9  24.0  24.4  23.6  23.5  21.1  20.8
4PM-5PM    21.7  24.2  24.5  23.8  23.6  21.0  20.9
5PM-6PM    21.6  24.1  24.4  23.7  23.7  20.8  20.9
6PM-7PM    21.5  23.4  23.9  23.4  23.2  20.7  20.7
7PM-8PM    21.4  23.0  23.2  22.8  22.3  20.3  20.5
8PM-9PM    21.2  22.6  22.3  22.1  21.6  19.8  20.2
9PM-10PM   21.0  22.3  21.8  21.7  21.2  19.7  19.9
10PM-11PM  20.8  22.0  21.7  21.5  21.2  19.8  19.8
11PM-MID   20.8  21.9  21.6  21.2  21.1  19.8  19.7
Data is loaded.

Main Menu
---------
1 - Process a new data file
2 - Choose units
3 - Edit room filter
4 - Show summary statistics
5 - Show temperature by date and time
6 - Show histogram of temperatures
7 - Quit

What is your choice? 3

4201: Foundations Lab [ACTIVE]
4204: CS Lab [ACTIVE]
4205: Tiled Room [ACTIVE]
4213: STEM Center [ACTIVE]
4218: Workshop Room [ACTIVE]
Out: Outside [ACTIVE]

Type the sensor to toggle (e.g. 4201) or x to end: 4201

4201: Foundations Lab
4204: CS Lab [ACTIVE]
4205: Tiled Room [ACTIVE]
4213: STEM Center [ACTIVE]
4218: Workshop Room [ACTIVE]
Out: Outside [ACTIVE]

Type the sensor to toggle (e.g. 4201) or x to end: 4204

4201: Foundations Lab
4204: CS Lab
4205: Tiled Room [ACTIVE]
4213: STEM Center [ACTIVE]
4218: Workshop Room [ACTIVE]
Out: Outside [ACTIVE]

Type the sensor to toggle (e.g. 4201) or x to end: 4205

4201: Foundations Lab
4204: CS Lab
4205: Tiled Room
4213: STEM Center [ACTIVE]
4218: Workshop Room [ACTIVE]
Out: Outside [ACTIVE]

Type the sensor to toggle (e.g. 4201) or x to end: Out

4201: Foundations Lab
4204: CS Lab
4205: Tiled Room
4213: STEM Center [ACTIVE]
4218: Workshop Room [ACTIVE]
Out: Outside

Type the sensor to toggle (e.g. 4201) or x to end: x
Data is loaded.

Main Menu
---------
1 - Process a new data file
2 - Choose units
3 - Edit room filter
4 - Show summary statistics
5 - Show temperature by date and time
6 - Show histogram of temperatures
7 - Quit

What is your choice? 2

Current unit in Celsius

Choose new unit:
0 - Celsius
1 - Fahrenheit
2 - Kelvin

Which unit? 1
Data is loaded.

Main Menu
---------
1 - Process a new data file
2 - Choose units
3 - Edit room filter
4 - Show summary statistics
5 - Show temperature by date and time
6 - Show histogram of temperatures
7 - Quit

What is your choice? 5

Average Temperatures for Test Week
Units are in Fahrenheit
            SUN   MON   TUE   WED   THU   FRI   SAT
Mid-1AM    68.8  68.4  72.7  71.3  70.6  70.7  66.8
1AM-2AM    69.0  68.3  72.5  71.1  70.3  70.5  66.9
2AM-3AM    69.1  68.3  72.3  70.9  70.0  70.4  67.0
3AM-4AM    69.2  68.1  72.2  70.8  69.8  70.3  67.0
4AM-5AM    69.2  68.1  72.1  70.6  69.7  70.1  67.1
5AM-6AM    69.2  68.0  72.1  70.5  69.6  70.0  67.1
6AM-7AM    68.8  67.9  72.1  70.1  69.4  69.6  67.1
7AM-8AM    68.1  68.1  71.8  70.0  69.5  69.2  67.1
8AM-9AM    67.4  68.1  71.1  69.5  69.7  68.3  67.1
9AM-10AM   67.3  69.1  71.5  69.4  70.6  67.1  67.2
10AM-11AM  67.1  70.4  72.3  69.9  71.5  66.6  67.2
11AM-NOON  66.9  70.9  73.2  70.4  72.2  66.6  66.6
NOON-1PM   66.8  71.2  73.1  71.3  72.1  66.3  65.9
1PM-2PM    66.7  71.9  73.6  72.3  71.9  66.1  65.5
2PM-3PM    66.9  72.8  74.3  73.1  72.3  66.1  65.2
3PM-4PM    66.7  73.3  74.7  74.0  72.7  66.1  65.0
4PM-5PM    66.7  73.8  75.1  74.4  73.4  66.0  64.9
5PM-6PM    66.7  74.2  75.7  74.9  74.0  66.0  64.9
6PM-7PM    66.7  73.5  75.1  74.6  73.5  65.8  64.8
7PM-8PM    67.2  73.4  74.0  73.4  72.5  65.7  64.8
8PM-9PM    67.8  73.4  73.0  72.6  71.7  65.4  64.7
9PM-10PM   68.1  73.3  72.2  71.7  71.1  65.5  64.9
10PM-11PM  68.3  73.2  71.8  71.3  70.9  66.3  65.5
11PM-MID   68.6  73.0  71.5  70.9  70.8  66.6  65.7
Data is loaded.

Main Menu
---------
1 - Process a new data file
2 - Choose units
3 - Edit room filter
4 - Show summary statistics
5 - Show temperature by date and time
6 - Show histogram of temperatures
7 - Quit

What is your choice? 3

4201: Foundations Lab
4204: CS Lab
4205: Tiled Room
4213: STEM Center [ACTIVE]
4218: Workshop Room [ACTIVE]
Out: Outside

Type the sensor to toggle (e.g. 4201) or x to end: 4213

4201: Foundations Lab
4204: CS Lab
4205: Tiled Room
4213: STEM Center
4218: Workshop Room [ACTIVE]
Out: Outside

Type the sensor to toggle (e.g. 4201) or x to end: 4218

4201: Foundations Lab
4204: CS Lab
4205: Tiled Room
4213: STEM Center
4218: Workshop Room
Out: Outside

Type the sensor to toggle (e.g. 4201) or x to end: x
Data is loaded.

Main Menu
---------
1 - Process a new data file
2 - Choose units
3 - Edit room filter
4 - Show summary statistics
5 - Show temperature by date and time
6 - Show histogram of temperatures
7 - Quit

What is your choice? 5

Average Temperatures for Test Week
Units are in Fahrenheit
           SUN  MON  TUE  WED  THU  FRI  SAT
Mid-1AM    ---  ---  ---  ---  ---  ---  ---
1AM-2AM    ---  ---  ---  ---  ---  ---  ---
2AM-3AM    ---  ---  ---  ---  ---  ---  ---
3AM-4AM    ---  ---  ---  ---  ---  ---  ---
4AM-5AM    ---  ---  ---  ---  ---  ---  ---
5AM-6AM    ---  ---  ---  ---  ---  ---  ---
6AM-7AM    ---  ---  ---  ---  ---  ---  ---
7AM-8AM    ---  ---  ---  ---  ---  ---  ---
8AM-9AM    ---  ---  ---  ---  ---  ---  ---
9AM-10AM   ---  ---  ---  ---  ---  ---  ---
10AM-11AM  ---  ---  ---  ---  ---  ---  ---
11AM-NOON  ---  ---  ---  ---  ---  ---  ---
NOON-1PM   ---  ---  ---  ---  ---  ---  ---
1PM-2PM    ---  ---  ---  ---  ---  ---  ---
2PM-3PM    ---  ---  ---  ---  ---  ---  ---
3PM-4PM    ---  ---  ---  ---  ---  ---  ---
4PM-5PM    ---  ---  ---  ---  ---  ---  ---
5PM-6PM    ---  ---  ---  ---  ---  ---  ---
6PM-7PM    ---  ---  ---  ---  ---  ---  ---
7PM-8PM    ---  ---  ---  ---  ---  ---  ---
8PM-9PM    ---  ---  ---  ---  ---  ---  ---
9PM-10PM   ---  ---  ---  ---  ---  ---  ---
10PM-11PM  ---  ---  ---  ---  ---  ---  ---
11PM-MID   ---  ---  ---  ---  ---  ---  ---
Data is loaded.

Main Menu
---------
1 - Process a new data file
2 - Choose units
3 - Edit room filter
4 - Show summary statistics
5 - Show temperature by date and time
6 - Show histogram of temperatures
7 - Quit

What is your choice? 7
Thank you for using the STEM Center Temperature Project

Process finished with exit code 0
"""
