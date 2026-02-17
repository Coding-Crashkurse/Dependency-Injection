from fastapi import Depends, FastAPI

app = FastAPI()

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


def get_config():
    return USERS


def get_db(config=Depends(get_config)):
    return InMemoryDB(config)


@app.get("/users/{user_id}")
def get_user(user_id: int, db=Depends(get_db)):
    return {"name": db.get_user(user_id)}
