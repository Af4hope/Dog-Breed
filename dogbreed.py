# create class
class Dog:

    # create init method
    def __init__(self, breed, color, age, origin):
        self.breed = breed
        self.color = color
        self.age = age
        self.origin = origin

# Create multiple Dog objects
dog1 = Dog("German Shepherd", "Brown & Black", 5, "Germany")
dog2 = Dog("Golden Retriever", "Golden", 3, "Scotland")
dog3 = Dog("Siberian Husky", "White & Grey", 4, "Siberia")

# Print details for each dog together
print("Dog 1 - Breed:", dog1.breed, "| Color:", dog1.color, "| Age:", dog1.age, "years", "| Origin:", dog1.origin)
print("Dog 2 - Breed:", dog2.breed, "| Color:", dog2.color, "| Age:", dog2.age, "years", "| Origin:", dog2.origin)
print("Dog 3 - Breed:", dog3.breed, "| Color:", dog3.color, "| Age:", dog3.age, "years", "| Origin:", dog3.origin)
