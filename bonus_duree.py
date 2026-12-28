import time

seconds = int(input("Time in seconds: "))
hour = seconds / 3600
seconds2 = seconds % 3600
minutes = seconds2 / 60
rest = seconds2 % 60
while hour != 0 and minutes != 0 and rest != 0:
    if rest > 0:
        while rest > 0:
            rest -= 1
            time.sleep(1)
            print(f'{int(hour):02d} h {int(minutes):02d} min {int(rest):02d} s')

    if minutes == 0 and rest == 0:
        hour -= 1
    if rest == 0:
        rest = 60
        minutes -= 1