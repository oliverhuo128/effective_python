# Consider match for Destructuring in Flow Control; Avoid when if Statements Are Sufficient

def take_match_action(light):
    match light:
        case "red":
            print("Stop")
        case "yellow":
            print("Slow down")
        case "green":
            print("Go!")
        case _:
            raise RuntimeError

# added these contstants
RED = "red"
YELLOW = "yellow"
GREEN = "green"

def take_contant_action("light"):
    match light:
        case RED:
            print("Stop")
        case YELLOW:
            print("Slow down")
        case GREEN:
            print("Go!")
        case _:
            raise RuntimeError

