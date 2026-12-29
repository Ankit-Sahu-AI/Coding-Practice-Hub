"""
Title: Random Fake Headline Generator
Description: Generates humorous, randomized Indian-themed news headlines using lists of subjects, actions, and objects.
"""

import random
subjects = [
    "Sharma ji ka beta", "A confused auto driver", "The neighborhood aunty", "An angry chaiwala", "A sleepless JEE aspirant",
    "The local panipuri wala", "A dramatic Bollywood villain", "My over-enthusiastic mama ji", "A stray cow on the highway", "The society secretary",
    "An exhausted IT engineer", "A sleepy government clerk", "The wedding photographer", "A lost foreign tourist", "An overly strict PT teacher",
    "A mischievous bandar", "The colony security guard", "A self-proclaimed baba", "An impatient Zomato rider", "My tech-illiterate chacha",
    "A cricket-obsessed uncle", "The local halwai", "A runaway baraat horse", "An ambitious startup founder", "The tuition teacher"
]

actions = [
    "accidentally launches", "declares war on", "demands extra sukha puri for", "blames Mercury retrograde for", "creates a WhatsApp group about",
    "refuses to return", "breaks the internet with", "gets stuck inside", "challenges Virat Kohli to", "mistakenly eats",
    "starts a protest over", "hides inside", "writes a 10-page complaint about", "tries to bargain for", "accidentally forwards",
    "builds a startup around", "gets arrested for stealing", "performs black magic on", "loses control of", "wins a gold medal in",
    "bans everyone from using", "crashes a wedding for", "investigates the mystery of", "gives unsolicited advice on", "replaces fuel with"
]

objects = [
    "a plate of cold samosas", "the neighbor's Wi-Fi password", "a missing Parle-G biscuit", "an unskippable YouTube ad", "the society's broken lift",
    "a forwarded Good Morning message", "the last gulab jamun", "a suspiciously cheap iPhone", "the TV remote wrapped in plastic", "a traffic jam at Silk Board",
    "an expired metro card", "a giant bottle of Patanjali aloe vera", "the groom's stolen shoes", "a plate of momos with extra red chutney", "an engineering degree",
    "a rogue ceiling fan", "the lost Aadhar card", "a bucket of chilled lassi", "an overpriced airport chai", "the colony's stray dog gang",
    "a cracked tempered glass", "an empty Tupperware box", "a fake Rolex from Sarojini Nagar", "the final over of an IPL match", "a noisy pressure cooker"
]


print("Fake Headlines Generator")

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    object = random.choice(objects)
    
    choice = input("\nDo you want fake headline? (yes/no)").strip().lower()
    if choice == "no":
        print ("Thanks for coming")
        break
    elif choice == "yes":
        print ("\n\tHead Line")
        print ("=" * 40)
        print (subject, action, object)
        print ("=" * 40)