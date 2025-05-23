import os
import sys
import argparse
from random import randint, choice
import datetime

from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine, exc

from app.db.models import User, Task, Note

DB_URL = os.environ.get("DB_URL")
USER_ID = os.environ.get("USER_ID")


def create_db_session() -> sessionmaker:
    engine = create_engine(DB_URL)
    session_maker = sessionmaker(bind=engine)
    return session_maker


def add_test_notes(amount: int = 5) -> None:
    data = [
        Note(
            title=f"test_note_title{i}",
            description=f"test_note_description{i}",
            user_id=USER_ID
        ) for i in range(1, amount + 1)
    ]

    Session = create_db_session()
    with Session() as session:
        session.add_all(data)
        session.commit()


def add_test_tasks(amount: int = 5) -> None:
    Session = create_db_session()
    with Session() as session:
        time_zone = datetime.timedelta(hours=5)
        user_id = session.query(User.user_id).one()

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
                user_id=user_id[0],
                due_date=datetime.datetime.now(datetime.UTC) + time_zone + choice(due_data_list)
            ) for i in range(1, amount + 1)
        ]
        session.add_all(data)
        session.commit()


def clear_db() -> None:
    Session = create_db_session()
    with Session() as session:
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

    # checks
    if args.clear and (args.note or args.task):
        print("DB tester: There is no need to mix create and cleanup flags.")
        return
    # executing
    if args.note:
        add_test_notes()
        print("DB tester: Test notes is added.")
    if args.task:
        add_test_tasks()
        print("DB tester: Test tasks is added.")
    if args.clear:
        clear_db()
        print("DB tester: Database cleared.")
    return


if __name__ == "__main__":
    try:
        main()
    except (exc.NoResultFound, exc.IntegrityError) as ex:
        print("DB tester: Database is not active or 'user_id' not found.")
        sys.exit()
