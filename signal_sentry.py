
sensor_data = []

def add_sensor_reading():
    sensor_name = input("Enter sensor name: ")
    temperature = float(input("Enter temperature: "))
    pressure = float(input("Enter pressure: "))
    vibration = float(input("Enter vibration level: "))

    reading = {
        "sensor_name": sensor_name,
        "temperature": temperature,
        "pressure": pressure,
        "vibration": vibration
    }

    sensor_data.append(reading)
    print("Sensor reading added successfully!")


def display_readings():
    if len(sensor_data) == 0:
        print("No sensor data available")
        return

    for reading in sensor_data:
        print("\nSensor:", reading["sensor_name"])
        print("Temperature:", reading["temperature"])
        print("Pressure:", reading["pressure"])
        print("Vibration:", reading["vibration"])


def find_highest_temperature():
    if len(sensor_data) == 0:
        print("No sensor data available")
        return

    highest = sensor_data[0]

    for reading in sensor_data:
        if reading["temperature"] > highest["temperature"]:
            highest = reading

    print("Highest temperature sensor:", highest["sensor_name"])
    print("Temperature:", highest["temperature"])


def detect_abnormal_readings():
    if len(sensor_data) == 0:
        print("No sensor data available")
        return

    for reading in sensor_data:
        if reading["temperature"] > 80 or reading["pressure"] > 150 or reading["vibration"] > 10:
            print("WARNING: Abnormal reading detected!")
            print("Sensor:", reading["sensor_name"])
        else:
            print("Sensor", reading["sensor_name"], "is operating normally")


def main():
    while True:
        print("\n===== SIGNALSENTRY =====")
        print("1. Add sensor reading")
        print("2. Display all readings")
        print("3. Find highest temperature")
        print("4. Detect abnormal readings")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_sensor_reading()
        elif choice == 2:
            display_readings()
        elif choice == 3:
            find_highest_temperature()
        elif choice == 4:
            detect_abnormal_readings()
        elif choice == 5:
            print("Exiting SignalSentry...")
            break
        else:
            print("Invalid choice")


main()
