import os
import sys
import argparse
from random import randint, choice
import datetime

from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine, exc

from app.db.models import User, Task, Note

DB_URL = os.environ.get("DB_URL")


def create_db_session() -> sessionmaker:
    engine = create_engine(DB_URL)
    session_maker = sessionmaker(bind=engine)
    return session_maker


def get_user_id(session) -> int:
    try:
        tuple_user_id = session.query(User.user_id).first()
        user_id = tuple_user_id[0]
        return user_id
    except TypeError:
        print("DB tester: User ID not found.")
        sys.exit()


def add_test_notes(session, amount: int = 5) -> None:
    data = [
        Note(
            title=f"test_note_title{i}",
            description=f"test_note_description{i}",
            user_id=get_user_id(session)
        ) for i in range(1, amount + 1)
    ]
    session.add_all(data)
    session.commit()


def add_test_tasks(session, amount: int = 5) -> None:
    due_data_list = [
        datetime.timedelta(minutes=randint(1, 60)),
        datetime.timedelta(hours=randint(1, 24)),
        datetime.timedelta(days=randint(1, 31))
    ]
    data = [
        Task(
            title=f"test_task_title_{i}",
            description=f"test_task_description_{i}",
            is_done=False,
            user_id=get_user_id(session),
            due_date=datetime.datetime.now(datetime.UTC) + choice(due_data_list)
        ) for i in range(1, amount + 1)
    ]
    session.add_all(data)
    session.commit()


def clear_db(session) -> None:
    session.query(Note).delete()
    session.query(Task).delete()
    session.commit()


def main():
    parser = argparse.ArgumentParser(description="Script for adding test data to the database")
    parser.add_argument("-n", "--note", action="store_true", help="Add note test fields")
    parser.add_argument("-t", "--task", action="store_true", help="Add task test fields")
    parser.add_argument("-c", "--clear", action="store_true", help="Clears the database")

    if len(sys.argv) == 1:
        print("DB tester: Parameter flags not found, try using: -h, --help.")
        sys.exit()

    args = parser.parse_args()

    try:
        Session = create_db_session()
        with Session() as session:

            # checks
            if args.clear and (args.note or args.task):
                print("DB tester: There is no need to mix create and cleanup flags.")
                return
            # executing
            if args.note:
                add_test_notes(session)
                print("DB tester: Test notes is added.")
            if args.task:
                add_test_tasks(session)
                print("DB tester: Test tasks is added.")
            if args.clear:
                clear_db(session)
                print("DB tester: Database cleared.")
            return
    except exc.OperationalError:
        print("DB tester: Failed to connect to the database")


if __name__ == "__main__":
    main()
