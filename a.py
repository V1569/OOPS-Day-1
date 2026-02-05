#1st day
# Class and object
class Instagram:
    def __init__(self,title, description):  
        self.title = title
        self.description = description
        self.likes = 0
    def display_title(self):
        print("The title of the reel is ",self.title)
    def display_description(self):
        print("The description of the reel is ",self.description)
    def display_likes(self):
        print("The likes of the reel is ",self.likes)
    def liked(self):
        self.likes += 1
    def disliked(self):
        if self.likes > 0:
            self.likes-=1
reel1=Instagram("dancing","dancing with friends")
# 0
reel1.disliked() #0
reel1.liked() #1

reel2=Instagram("finance minister conference","finance minister conference with friends")
reel1.liked() #2
# 0
reel2.liked() #1
reel1.disliked() #1
reel1.display_likes()
reel2.display_likes()

print(id(reel1))
print(id(reel2))

#1st day assignment
class Instagram:
    def __init__(self, title, description, creator_name, location):
        self.title = title
        self.description = description
        self.likes = 0
        self.creator_name = creator_name
        self.location = location
        self.comments = []

    def display_title(self):
        print("The title of the reel is ", self.title)

    def display_description(self):
        print("The description of the reel is ", self.description)

    def display_likes(self):
        print("The likes of the reel is ", self.likes)

    def liked(self):
        self.likes += 1

    def disliked(self):
        if self.likes > 0:
            self.likes -= 1
            
    def display_creator_name(self):
        print("The creator's name is ", self.creator_name)
        
    def display_location(self):
        print("The location is ", self.location)
        
    def display_comments(self):
        print("Comments: ", self.comments)
reel1 = Instagram(
    "Trip to Goa",
    "Beach fun with friends",
    "Varshini",
    "Goa"
)

reel1.display_title()
reel1.display_description()
reel1.display_creator_name()
reel1.display_location()

reel1.disliked()
reel1.liked()

reel1.display_likes()

reel1.display_comments()
print(id(reel1))











































