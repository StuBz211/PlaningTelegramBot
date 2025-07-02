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


def check_db_connection(session) -> bool:
    try:
        session.query(1).first()
        return True
    except exc.OperationalError:
        print("DB tester: Failed to connect to the database")
        return False


def get_user_id(session, desired_id: int = None) -> int | None:
    if desired_id:
        obj = session.get(User, desired_id)
    else:
        obj = session.query(User).first()
    user_id = obj.user_id if obj else None
    if not user_id:
        print("DB tester: ID not found in database")
    return user_id


def add_test_notes(session, user_id: int, amount: int = 5) -> None:
    data = [
        Note(
            title=f"test_note_title_{i}",
            description=f"test_note_description_{i}",
            user_id=user_id
        ) for i in range(1, amount + 1)
    ]
    session.add_all(data)
    session.commit()


def add_test_tasks(session, user_id: int, amount: int = 5) -> None:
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
            user_id=user_id,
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
    parser.add_argument("-id", "--user_id", type=int, help="Select user id")
    parser.add_argument("-T", "--Total", type=int, help="Number of records to integrate")

    # checks
    if len(sys.argv) == 1:
        print("DB tester: Parameter flags not found, try using: -h, --help.")
        return

    args = parser.parse_args()

    if args.clear and (args.note or args.task):
        print("DB tester: There is no need to mix create and cleanup flags.")
        return

    Session = create_db_session()
    with Session() as session:
        if not check_db_connection(session):
            return

        user_id = get_user_id(session, args.user_id)
        
        if not user_id:
            return

        # executing
        if args.note:
            add_test_notes(session, user_id, args.Total)
            print("DB tester: Test notes is added.")
        if args.task:
            add_test_tasks(session, user_id, args.Total)
            print("DB tester: Test tasks is added.")
        if args.clear:
            clear_db(session)
            print("DB tester: Database cleared.")
        return


if __name__ == "__main__":
    main()
