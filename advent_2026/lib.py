from dataclasses import dataclass, asdict
from typing import Literal, NamedTuple, Any, Protocol, runtime_checkable
from stopwatch import Stopwatch
from aocd.models import Puzzle
from sqlite_utils import Database
from datetime import datetime, timezone
from pprint import pprint, pformat
import aocd, migrations, git, os, dotenv

dotenv.load_dotenv()

year = 2026
custom_example_invocations = {}

db = Database(os.path.join(str(git.Repo(".", search_parent_directories=True).working_tree_dir), "advent.db"))
migrations.migrations.apply(db)

def save(attempt: Attempt):
    row = asdict(attempt)
    if row["id"] is None:
        row.pop("id")  # for AUTOINCREMENT
    db["attempt"].insert(row)
    pprint(attempt)

def check_and_submit(day: int, a_or_b: Literal["a", "b"], solve, submit: bool=True):
    puzzle = Puzzle(year=year, day=day)
    attempt = Attempt(puzzle.user.id, year, day, a_or_b, begin_at=datetime.now(timezone.utc))

    # run checks against the part's examples
    check_failed = False
    for example in puzzle.examples:
        ci = custom_example_invocations.get((day, a_or_b))
        try:
            check_answer = ci(solve, example.input_data) if ci else solve(example.input_data)
        except Exception as e:
            print("Exception during check execution. Will abort and save the attempt info.")
            print(e)
            save(attempt)
            return
        expected_answer = example.answer_a if a_or_b == "a" else example.answer_b
        if expected_answer is not None and str(check_answer) != expected_answer:
            check_failed = True
            print(f"Check failed. Expected: {expected_answer} Actual: {check_answer}")
            print(f"Example used: {pformat(example)}")
    attempt.check_failed = check_failed

    # run our code + get timestamps
    sw = None
    try:
        # we put time sensitive pieces inside the try block even if it means repetition and lint warnings
        # in order to avoid perf sensitivities that may exist
        sw = Stopwatch()
        answer = solve(puzzle.input_data)
        attempt.answer = str(answer) if answer is not None else None
        sw.stop()
        attempt.completed_at = datetime.now(timezone.utc)
    except Exception as e:
        sw.stop()
        attempt.completed_at = datetime.now(timezone.utc)
        print(e)
    attempt.runtime_ms = sw.elapsed * 1000.0
    print(f"\nDay{day}Part{a_or_b.upper()} in {sw}\nAnswer: {attempt.answer}")

    # check for correctness
    if attempt.answer is not None:
        if puzzle.answered(a_or_b):
            print(f"You have already submitted a correct answer to this part.")
            expected_answer = puzzle.answer_a if a_or_b == "a" else puzzle.answer_b
            attempt.is_correct = attempt.answer == expected_answer
            if not attempt.is_correct:
                print(f"Your current solution is incorrect! Expected: {expected_answer} Actual: {attempt.answer}")
        elif submit:
            # This assumes there are no concurrent submissions to the aoc part.
            aocd.submit(attempt.answer, day=day, year=year, part=a_or_b)
            attempt.is_correct = puzzle.answered(a_or_b)

    # save and output
    save(attempt)
    print()

@dataclass
class Attempt:
    aoc_user_id: str
    year: int
    day: int
    part: Literal["a", "b"]
    id: int | None = None
    completed_at: datetime | None = None
    runtime_ms: float | None = None
    answer: str | None = None
    check_failed: bool | None = None
    is_correct: bool | None = None
    begin_at: datetime | None = None

class Point(NamedTuple):
    x: int = 0
    y: int = 0
    z: int = 0

    @staticmethod
    def from_str(s: str) -> Point:
        return Point(*[int(x) for x in s.split(",")])