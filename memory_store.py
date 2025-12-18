class MemoryStore:
    def __init__(self):
        self.data = {}

    def add_user_input(self, text):
        if "उम्र" in text:
            self.data["age"] = int(''.join(filter(str.isdigit, text)))
        if "आय" in text or "income" in text:
            self.data["income"] = int(''.join(filter(str.isdigit, text)))

    def get(self, key):
        return self.data.get(key)
