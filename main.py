
import random

# AI HISTORY SHORTS GENERATOR

TOPICS = [
    {
        "title": "The Mystery of the Egyptian Pyramids",
        "scenes": [
            "Ancient Egypt, massive pyramids rising above the desert.",
            "Ancient Egyptian workers building the great pyramids.",
            "The Great Pyramid of Giza glowing under the sunset."
        ],
        "story": [
            "Thousands of years ago, an incredible mystery began in Egypt.",
            "Workers built enormous pyramids using the technology of their time.",
            "Even today, these ancient monuments amaze people around the world."
        ]
    },
    {
        "title": "The Fall of the Roman Empire",
        "scenes": [
            "Ancient Rome at the height of its power.",
            "Roman soldiers marching through the city.",
            "Ancient Roman ruins at sunset."
        ],
        "story": [
            "Rome was once one of the most powerful empires in history.",
            "But political struggles and invasions weakened the empire.",
            "In 476 AD, the Western Roman Empire came to an end."
        ]
    },
    {
        "title": "The Legendary Samurai",
        "scenes": [
            "Ancient Japan, a samurai standing near a castle.",
            "Samurai warriors walking through a traditional Japanese village.",
            "A samurai looking at the rising sun."
        ],
        "story": [
            "In ancient Japan, a special class of warriors emerged.",
            "They were known as the Samurai.",
            "Their history remains an important part of Japanese culture."
        ]
    }
]

def generate():
    topic = random.choice(TOPICS)

    output = []
    output.append("AI HISTORY SHORTS")
    output.append("=" * 35)
    output.append("TITLE: " + topic["title"])
    output.append("")

    for i in range(3):
        output.append(f"SCENE {i+1}")
        output.append("VIDEO PROMPT: " + topic["scenes"][i])
        output.append("VOICE: " + topic["story"][i])
        output.append("")

    output.append("YOUTUBE DESCRIPTION")
    output.append(topic["title"])
    output.append("#History #Shorts #AncientHistory")

    with open("short.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(output))

    print("\nVIDEO SCRIPT CREATED!")
    print("Saved as short.txt")
    print("\n" + topic["title"])

if __name__ == "__main__":
    generate()

