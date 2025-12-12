from drawLib import drawSquare, drawCircle, saveSvg, Drawing

def main() -> None:
    Dwg = Drawing()
    print("Program starting.")
    while True:
        showOptions()
        choice = askChoice()
        match choice:
            case 1:
                print('Insert square')
                left = askValue1("Left edge position")
                top = askValue1("Top edge position")
                sideLength = askValue1("Side length")
                color = askValue1("Fill color")
                strokeColor = askValue1("Stroke color")
                drawSquare(Dwg, int(left), int(top), int(sideLength), color, strokeColor)
            case 2:
                print('Insert circle')
                centerX = askValue1("Center X coord")
                centerY = askValue1("Center Y coord")
                radius = askValue1("Radius")
                color = askValue1("Fill color")
                stroke = askValue1("Stroke color")
                drawCircle(Dwg, int(centerX), int(centerY), int(radius), color, stroke)
            case 3:
                filename = askValue2("Insert filename")
                print(f'Saving file to "{filename}"')
                proceed = askValue2("Proceed (y/n)?")
                if proceed.lower() == 'y':
                    saveSvg(Dwg, filename)
                    print("Vector saved successfully!")
            case 0:
                print("Exiting program.\n")
                break
        print()
    print("Program ending.")

def showOptions() -> None:
    print("Options:")
    print("1 - Draw square")
    print("2 - Draw circle")
    print("3 - Save svg")
    print("0 - Exit")

def askChoice() -> int:
    return int(input("Your choice: "))

def askValue1(PPrompt: str) -> str:
    return input(f"- {PPrompt}: ")

def askValue2(PPrompt: str) -> str:
    return input(f"{PPrompt}: ")

if __name__ == "__main__":
    main()