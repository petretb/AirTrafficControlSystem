#pointer to start of linked list to search, to workout when the next on is; iterate through array until
# node with current node + 1 is found.
#have a seperate array of just the nodes; append to the end when a value is added

class AirCraft:
    def __init__(self, f, a, s, d):
        self.__flightnum = f
        self.__altitude = a
        self.__speed = s
        self.__destination = d
class AirSpace:
    def __init__(self):
        self.airspace = []
    #setters
    def AddAircraft(self, aircraft):
        self.airspace.append(aircraft)
    def RemoveAircraft(self, aircraft):
        index = self.airspace.where(aircraft)
        self.airspace.remove(index)
    def transverse(self):
        for i in range(len(self.airspace)):
            print(self.airspace[i].Display())
aircrafts = ()
def Menu():
    option = 1
    while option != 0:
        option = int(input("Enter the number of the action you would like to complete: \n 1. Add an AirCraft \n 2. Remove an AirCraft \n 3. Update an Aircraft \n 4. Display aircrafts \n 5. Add an aircraft to an airspace \n 6. Print an aircraft details \n 0. End \n"))
        if option == 0:
            break
        elif (option == 1): #Add an aircraft
            f = input("Enter the flight number:")
            a = int(input("Enter the flight altitude:"))
            s = int(input("Enter the flight speed:"))
            d = input("Enter the destination:")
            name = input("enter the name of the aircraft:")
            aircraft = AirCraft(f, a, s, d)
            aircrafts = aircrafts + aircraft
        elif option == 2: #Remove an AirCraft
            aircraft = input("Aircraft identifier: ")
            AirSpace.RemoveAircraft(aircraft)
        elif option == 3: #Update an AirCraft
            aircraft = input("Which aircraft would you like to update?")
            attribute = input("Which attribute would you like to update?")
            new = input("Enter the new value:")
            setattr(aircraft, attribute, new)
            print("Attribute Changed")
        elif option == 4: #Display an aircraft
            aircraft = input("Enter the name of the aircraft to be displayed:")
            AirCraft.Display(aircraft)
            def Search():
                for i in range (len(aircrafts)):
                    if aircrafts(i) == aircraft:
                            return AirCraft()
            Search()
        elif option == 5:
            aircraft = input("Enter the name of the aircraft to be added to an airspace:")
            airspace = input("Enter the name of the airspace to be added to:")
            AirSpace.AddAircraft(airspace, aircraft)
        elif option == 6:
            aircraft = input("Enter the name of the aircraft to be displayed:")


Menu()
