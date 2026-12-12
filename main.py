
def make_short(topic):
    scenes = [
        "Scene 1: Create a strong hook that grabs attention.",
        "Scene 2: Build the story with an interesting moment.",
        "Scene 3: End with a surprising or satisfying result."
    ]

    narration = [
        f"Did you know something amazing about {topic}?",
        f"Here is the most interesting part about {topic}.",
        "And that is why you should never miss this story!"
    ]

    print("\n===== YOUR YOUTUBE SHORT =====\n")

    for i in range(3):
        print(f"\n--- SCENE {i + 1} ---")
        print(scenes[i])
        print("English voice:", narration[i])
        print("Video length: 10 seconds")

    title = f"The Amazing Story of {topic} #Shorts #AI"
    print("\nTITLE:", title)
    print("\nDESCRIPTION:")
    print(f"Watch this amazing short about {topic}!")
    print("\nHASHTAGS: #Shorts #AI #YouTube")

    with open("short.txt", "w", encoding="utf-8") as file:
        file.write(f"Topic: {topic}\n")
        file.write(title + "\n")
        for i in range(3):
            file.write("\n" + scenes[i] + "\n")
            file.write(narration[i] + "\n")

    print("\nSaved as short.txt")


print("UMIDJON AI SHORTS GENERATOR")
topic = input("Enter your video topic: ")

if topic.strip():
    make_short(topic)
else:
    print("Please enter a topic!")
