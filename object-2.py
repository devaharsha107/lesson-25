class vehicle:
    def __init__(self,max_speed,mileage):

     self.max_speed=max_speed
     self.mileage=mileage

modelX=vehicle(240,10)
print("Model Max speed:",modelX.max_speed)
print("Model Mileage:",modelX.mileage)

modelY=vehicle(200,18)
print("Model Max Speed:",modelY.max_speed)
print("Model Mileage:",modelY.mileage)