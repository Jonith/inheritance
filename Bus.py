class vechicle:
    def __init__(self,name,max_speed,mileage):
        self.name=name
        self.max_speed=max_speed    
        self.mileage=mileage

class bus(vechicle):
    pass

obj=bus("Volvo",180,12)
print("Vechicle Name:",obj.name,"Speed:",obj.max_speed,"Mileage:",obj.mileage)