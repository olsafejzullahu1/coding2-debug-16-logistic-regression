"""Display your Homework 4 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "02a8d837086b48a8fa852bf4cae75c6b"
GRADE_HASH = "fe858b83156cdfd8d507be2ef563f1eeb2b26a5f026d5dc0db0310d67106694b"

# Match the stored hash against possible whole- and half-point marks.
for half_points in range(201):
    mark = f"{half_points / 2:g}"
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 4: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
