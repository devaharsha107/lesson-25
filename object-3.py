class flamingo:
    species="bird"
    def __init__(self,name,age):
        self.name=name
        self.age=age
blue=flamingo("blue",5)
woom=flamingo("woom",3)

print("blue is a {}".format(blue.species))
print("woom is also a {}".format(woom.species))

print("{}is{}years old".format(blue.name,blue.age))
print("{}is{}years old".format(woom.name,woom.age))