import content_calendar


class FakeMessage:
    def __init__(self, content):
        self.content = content


class FakeChoice:
    def __init__(self, content):
        self.message = FakeMessage(content)


class FakeResponse:
    def __init__(self, content):
        self.choices = [FakeChoice(content)]


class FakeCompletions:
    def __init__(self):
        self.calls = 0

    def create(self, **kwargs):
        self.calls += 1

        if self.calls == 1:
            print("Sending invalid JSON...")
            return FakeResponse('{"day": "Monday"')

        print("Sending valid JSON...")

        valid_json = """
        [
            {"day":"Monday","type":"Post","topic":"Robotics","text":"Explore robotics.","hashtags":["#Robotics"]},
            {"day":"Tuesday","type":"Post","topic":"AI","text":"Learn about AI.","hashtags":["#AI"]},
            {"day":"Wednesday","type":"Post","topic":"Python","text":"Practice Python.","hashtags":["#Python"]},
            {"day":"Thursday","type":"Post","topic":"Drones","text":"Discover drones.","hashtags":["#Drones"]},
            {"day":"Friday","type":"Post","topic":"Space","text":"Explore space.","hashtags":["#Space"]},
            {"day":"Saturday","type":"Post","topic":"Automation","text":"Understand automation.","hashtags":["#Automation"]},
            {"day":"Sunday","type":"Post","topic":"Innovation","text":"Think about innovation.","hashtags":["#Innovation"]}
        ]
        """

        return FakeResponse(valid_json)


class FakeChat:
    def __init__(self):
        self.completions = FakeCompletions()


class FakeClient:
    def __init__(self):
        self.chat = FakeChat()


client = FakeClient()

days = [
    "Monday", "Tuesday", "Wednesday", "Thursday",
    "Friday", "Saturday", "Sunday"
]

topics = [
    "Robotics", "AI", "Python", "Drones",
    "Space", "Automation", "Innovation"
]

calendar = content_calendar.generate_calendar(client, topics, days)

print("\nRetry test completed!")
print("Number of API attempts:", client.chat.completions.calls)
print("Number of posts generated:", len(calendar))