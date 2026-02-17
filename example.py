from depends import Depends, resolve

USERS = {
    1: "Max",
    2: "Anna",
    42: "Bob",
}


class InMemoryDB:
    def __init__(self, data):
        self.data = data

    def get_user(self, user_id: int) -> str:
        return self.data[user_id]

    def __repr__(self):
        return "InMemoryDB()"


def get_config():
    return USERS


def get_db(config=Depends(get_config)):
    return InMemoryDB(config)


def handle_request(user_id, db=Depends(get_db)):
    return db.get_user(user_id)


print(resolve(handle_request, user_id=1))
print()
print(resolve(handle_request, user_id=42))
